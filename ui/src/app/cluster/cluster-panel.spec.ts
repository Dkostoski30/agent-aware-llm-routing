import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { Component, computed, input, output } from '@angular/core';
import { ComponentFixture, TestBed } from '@angular/core/testing';
import { By } from '@angular/platform-browser';
import { Auth } from '../auth/auth';
import historySchema from '../../../../schemas/cluster-history.v1.json';
import clusterSchema from '../../../../schemas/cluster.v1.json';
import { CLUSTER_API, CLUSTER_HISTORY_API, ClusterHistory, ClusterPod, ClusterView } from './cluster';
import { ClusterPanel } from './cluster-panel';
import { DemoControls } from './demo-controls';

/** DemoControls reads GET /demo on its own (P4.6a) and has its own spec; in its place here, a stand-in that shows
 * only the pods the panel hands it, so these tests see the panel's requests alone. */
@Component({ selector: 'app-demo-controls', template: '<i class="demo-stub">{{ names() }}</i>' })
class DemoControlsStub {
  readonly pods = input.required<ClusterPod[]>();
  readonly pressed = output();
  protected readonly names = computed(() => this.pods().map((pod) => pod.name).join(','));
}

const READY: ClusterPod = { name: 'vllm-568fc4b669-c9kb2', state: 'ready', queue: 3, running: 2 };
const STARTING: ClusterPod = {
  name: 'vllm-568fc4b669-fgdgm',
  state: 'starting',
  queue: null,
  running: null,
};
const VIEW: ClusterView = {
  remaining_work: 7,
  active_runs: 4,
  cache_pressure: 1.5,
  pressure_warn: 1,
  poll_seconds: 5,
  pods: [READY, STARTING],
};
const HISTORY: ClusterHistory = { step_seconds: 5, pods_max: 2, remaining: [0, 3, 7], pods: [2, 1, 2] };
const ANA = { id: 1, email: 'ana@example.com' };

describe('ClusterPanel', () => {
  let http: HttpTestingController;
  let auth: Auth;
  let fixture: ComponentFixture<ClusterPanel>;
  let page: HTMLElement;

  const text = () => page.textContent?.replace(/\s+/g, ' ').trim() ?? '';
  const metrics = () =>
    Array.from(page.querySelectorAll('.ag-metric')).map((metric) => metric.firstChild?.textContent?.trim());
  const steps = () => metrics()[0];
  const pods = () =>
    Array.from(page.querySelectorAll('.ag-pod')).map((pod) =>
      ['.ag-pod-name', '.ag-status', '.ag-pod-counts'].map((part) =>
        pod.querySelector(part)?.textContent?.trim(),
      ),
    );

  function logIn() {
    auth.login(ANA.email, 'a long enough password').subscribe();
    http.expectOne('/api/auth/login').flush(ANA);
    fixture.detectChanges();
  }

  // The cluster's answer, and the history read that follows it (card 81).
  function answer(view: ClusterView = VIEW, history: ClusterHistory = HISTORY) {
    http.expectOne(CLUSTER_API).flush(view);
    http.expectOne(CLUSTER_HISTORY_API).flush(history);
    fixture.detectChanges();
  }

  beforeEach(() => {
    vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout'] });
    TestBed.configureTestingModule({
      providers: [provideHttpClient(), provideHttpClientTesting()],
    });
    TestBed.overrideComponent(ClusterPanel, {
      remove: { imports: [DemoControls] },
      add: { imports: [DemoControlsStub] },
    });
    http = TestBed.inject(HttpTestingController);
    auth = TestBed.inject(Auth);
    fixture = TestBed.createComponent(ClusterPanel);
    page = fixture.nativeElement as HTMLElement;
    fixture.detectChanges();
  });

  afterEach(() => {
    http.verify();
    vi.useRealTimers();
  });

  it('asks nothing while nobody is logged in', () => {
    vi.advanceTimersByTime(60_000);
    http.expectNone(CLUSTER_API);
  });

  it('shows the remaining work and each pod with its state, running and waiting', () => {
    logIn();
    answer();
    expect(steps()).toBe('7');
    expect(page.querySelector('.ag-metric')?.getAttribute('title')).toContain('over 4 active runs');
    expect(pods()).toEqual([
      [READY.name, 'Ready', 'Running 2 · Waiting 3'],
      [STARTING.name, 'Starting', 'Running – · Waiting –'],
    ]);
  });

  it('shows the cache pressure beside the remaining work, against the warning value it carries', () => {
    logIn();
    answer({ ...VIEW, cache_pressure: 0.8, pressure_warn: 0.75 });
    expect(metrics()).toEqual(['7', '0.80']);
    expect(page.querySelectorAll('.ag-metric.high').length).toBe(1);
    expect(page.querySelector('.ag-metric.high')?.getAttribute('title')).toContain('high from 0.75');
  });

  it('puts the demo controls below the numbers with the pods of the latest read, and hides them while lost', () => {
    const demo = () => page.querySelector('.demo-stub');
    logIn();
    expect(demo()).toBeNull();
    answer();
    expect(demo()?.textContent).toBe(`${READY.name},${STARTING.name}`);
    expect(page.querySelector('.ag-panel-scroll .demo-stub')).toBeNull();
    vi.advanceTimersByTime(5_000);
    http
      .expectOne(CLUSTER_API)
      .flush(
        { detail: 'Prometheus did not answer', poll_seconds: 5 },
        { status: 503, statusText: 'Service Unavailable' },
      );
    fixture.detectChanges();
    expect(demo()).toBeNull();
    vi.advanceTimersByTime(5_000);
    answer({ ...VIEW, pods: [READY] });
    expect(demo()?.textContent).toBe(READY.name);
  });

  it('asks again after the poll interval the answer carries, not sooner', () => {
    logIn();
    answer({ ...VIEW, poll_seconds: 3 });
    vi.advanceTimersByTime(2_999);
    http.expectNone(CLUSTER_API);
    vi.advanceTimersByTime(1);
    answer({ ...VIEW, remaining_work: 2 });
    expect(steps()).toBe('2');
  });

  const pressDemo = () => {
    fixture.debugElement.query(By.directive(DemoControlsStub)).componentInstance.pressed.emit();
    fixture.detectChanges();
  };

  it('reads again at once when a demo press is answered, then keeps its interval (card 80)', () => {
    logIn();
    answer();
    vi.advanceTimersByTime(1_000);
    pressDemo();
    answer({ ...VIEW, pods: [STARTING] });
    expect(pods().map((pod) => pod[0])).toEqual([STARTING.name]);
    vi.advanceTimersByTime(4_999);
    http.expectNone(CLUSTER_API);
    vi.advanceTimersByTime(1);
    answer();
  });

  it('drops a read in flight when a press is answered: it may have left before the kill', () => {
    logIn();
    answer();
    vi.advanceTimersByTime(5_000);
    const stale = http.expectOne(CLUSTER_API);
    pressDemo();
    expect(stale.cancelled).toBe(true);
    answer({ ...VIEW, pods: [STARTING] });
    expect(pods().map((pod) => pod[0])).toEqual([STARTING.name]);
  });

  it('says the numbers are missing on a 503 instead of showing zeros, and asks again', () => {
    logIn();
    answer();
    vi.advanceTimersByTime(5_000);
    http
      .expectOne(CLUSTER_API)
      .flush(
        { detail: 'Prometheus did not answer', poll_seconds: 5 },
        { status: 503, statusText: 'Service Unavailable' },
      );
    fixture.detectChanges();
    expect(text()).toContain('The cluster numbers could not be read.');
    expect(pods()).toEqual([]);
    expect(steps()).toBeUndefined();
    vi.advanceTimersByTime(5_000);
    answer();
    expect(text()).not.toContain('could not be read');
    expect(pods().length).toBe(2);
  });

  it('takes the poll interval from the 503 when no answer came before', () => {
    logIn();
    http
      .expectOne(CLUSTER_API)
      .flush(
        { detail: 'Prometheus did not answer', poll_seconds: 4 },
        { status: 503, statusText: 'Service Unavailable' },
      );
    vi.advanceTimersByTime(4_000);
    answer();
    expect(pods().length).toBe(2);
  });

  it('keeps the last interval when the app backend itself does not answer', () => {
    logIn();
    answer({ ...VIEW, poll_seconds: 3 });
    vi.advanceTimersByTime(3_000);
    http.expectOne(CLUSTER_API).error(new ProgressEvent('error'));
    fixture.detectChanges();
    expect(text()).toContain('The cluster numbers could not be read.');
    expect(text()).not.toContain('Reload');
    vi.advanceTimersByTime(3_000);
    answer();
    expect(pods().length).toBe(2);
  });

  it('stops asking when the app backend never said how often', () => {
    logIn();
    http.expectOne(CLUSTER_API).error(new ProgressEvent('error'));
    fixture.detectChanges();
    expect(text()).toContain('The cluster numbers could not be read. Reload the page to try again.');
    vi.advanceTimersByTime(60_000);
    http.expectNone(CLUSTER_API);
  });

  it('stops asking and forgets the numbers on logout', () => {
    logIn();
    answer();
    auth.forget();
    fixture.detectChanges();
    expect(pods()).toEqual([]);
    vi.advanceTimersByTime(60_000);
    http.expectNone(CLUSTER_API);
  });

  it('stops asking once removed', () => {
    logIn();
    answer();
    fixture.destroy();
    vi.advanceTimersByTime(60_000);
    http.expectNone(CLUSTER_API);
  });

  const chart = () => page.querySelector('.ag-spark');

  it('reads the history after each read of the cluster and draws it under the remaining work (card 81)', () => {
    logIn();
    answer();
    expect(chart()).not.toBeNull();
    expect(page.querySelector('.ag-rw-legend')?.textContent).toContain('Pods, 0 to 2');
    vi.advanceTimersByTime(5_000);
    answer(VIEW, { ...HISTORY, pods_max: 4 });
    expect(page.querySelector('.ag-rw-legend')?.textContent).toContain('Pods, 0 to 4');
  });

  it('hides only the chart when the history cannot be read, and keeps the pods and numbers', () => {
    logIn();
    answer();
    expect(chart()).not.toBeNull();
    vi.advanceTimersByTime(5_000);
    http.expectOne(CLUSTER_API).flush(VIEW);
    http
      .expectOne(CLUSTER_HISTORY_API)
      .flush({ detail: 'Prometheus did not answer', poll_seconds: 5 }, { status: 503, statusText: 'Service Unavailable' });
    fixture.detectChanges();
    expect(chart()).toBeNull();
    expect(steps()).toBe('7');
    expect(pods().length).toBe(2);
    expect(text()).not.toContain('could not be read');
  });

  it('asks for no history when the cluster itself could not be read', () => {
    logIn();
    http
      .expectOne(CLUSTER_API)
      .flush({ detail: 'Prometheus did not answer', poll_seconds: 5 }, { status: 503, statusText: 'Service Unavailable' });
    fixture.detectChanges();
    http.expectNone(CLUSTER_HISTORY_API);
  });

  it('drops a history read in flight when a press is answered, and reads both again', () => {
    logIn();
    http.expectOne(CLUSTER_API).flush(VIEW);
    fixture.detectChanges();
    const stale = http.expectOne(CLUSTER_HISTORY_API);
    pressDemo();
    expect(stale.cancelled).toBe(true);
    answer();
    expect(chart()).not.toBeNull();
  });

  it('forgets the history on logout, so the next user never sees the last one', () => {
    logIn();
    answer();
    auth.forget();
    fixture.detectChanges();
    expect(chart()).toBeNull();
    logIn();
    http.expectOne(CLUSTER_API).flush(VIEW);
    fixture.detectChanges();
    expect(chart()).toBeNull();
    http.expectOne(CLUSTER_HISTORY_API).flush(HISTORY);
    fixture.detectChanges();
    expect(chart()).not.toBeNull();
  });

  // Contract test (D12): the UI's history type has exactly the fields schemas/cluster-history.v1.json defines.
  it('reads the fields that schemas/cluster-history.v1.json defines', () => {
    expect(Object.keys(HISTORY).sort()).toEqual(Object.keys(historySchema.properties).sort());
    expect([...historySchema.required].sort()).toEqual(Object.keys(HISTORY).sort());
  });

  // Contract test (D12): the UI's types have exactly the fields schemas/cluster.v1.json defines, all required.
  it('reads the fields that schemas/cluster.v1.json defines', () => {
    expect(Object.keys(VIEW).sort()).toEqual(Object.keys(clusterSchema.properties).sort());
    expect([...clusterSchema.required].sort()).toEqual(Object.keys(VIEW).sort());
    const pod = clusterSchema.properties.pods.items;
    expect(Object.keys(READY).sort()).toEqual(Object.keys(pod.properties).sort());
    expect([...pod.required].sort()).toEqual(Object.keys(READY).sort());
    expect([...pod.properties.state.enum].sort()).toEqual(['draining', 'failed', 'ready', 'starting']);
  });
});
