import { ComponentFixture, TestBed } from '@angular/core/testing';
import { ClusterHistory } from './cluster';
import { RemainingWork } from './remaining-work';

// 300 s at 5 s steps, as the profiles' app.history_seconds and scrape interval give it.
const HISTORY: ClusterHistory = {
  step_seconds: 5,
  pods_max: 2,
  remaining: Array.from({ length: 61 }, (_, i) => (i < 30 ? 0 : 7)),
  pods: Array.from({ length: 61 }, (_, i) => (i === 40 ? 1 : 2)),
};

describe('RemainingWork', () => {
  let fixture: ComponentFixture<RemainingWork>;
  let page: HTMLElement;

  const text = (selector: string) => page.querySelector(selector)?.textContent?.replace(/\s+/g, ' ').trim();

  function show(history: ClusterHistory | null) {
    fixture.componentRef.setInput('steps', 7);
    fixture.componentRef.setInput('runs', 3);
    fixture.componentRef.setInput('history', history);
    fixture.detectChanges();
  }

  beforeEach(() => {
    fixture = TestBed.createComponent(RemainingWork);
    page = fixture.nativeElement as HTMLElement;
  });

  it('shows the number, with how it is counted on hover instead of a caption (P6.3)', () => {
    show(HISTORY);
    expect(page.querySelector('.ag-metric')?.firstChild?.textContent?.trim()).toBe('7');
    expect(page.querySelector('.ag-metric')?.getAttribute('title')).toBe(
      'Σ max(expected − step, 1) over 3 active runs',
    );
    expect(page.querySelector('.ag-rw-cap')).toBeNull();
  });

  it("draws the design's chart of the history under the number, with its window in the title", () => {
    show(HISTORY);
    expect(page.querySelector('.ag-rw svg.ag-spark')).not.toBeNull();
    expect(text('.ag-psec-title small')).toBe('last 5 min');
  });

  it('names both lines in the legend, the pods with their scale', () => {
    show(HISTORY);
    expect(Array.from(page.querySelectorAll('.ag-rw-legend span')).map((span) => span.textContent?.trim())).toEqual([
      'Remaining work',
      'Pods, 0 to 2',
    ]);
    expect(page.querySelector('.ag-rw-legend i.reps')).not.toBeNull();
  });

  it('shows the number alone while no history could be read', () => {
    show(null);
    expect(page.querySelector('.ag-metric')).not.toBeNull();
    expect(page.querySelector('.ag-spark')).toBeNull();
    expect(page.querySelector('.ag-rw-legend')).toBeNull();
    expect(page.querySelector('.ag-psec-title small')).toBeNull();
  });

  it('names the window from the history it was given: the time between its first and last value', () => {
    show({ ...HISTORY, step_seconds: 30, remaining: [0, 1, 2, 3, 4], pods: [1, 1, 1, 1, 1] });
    expect(text('.ag-psec-title small')).toBe('last 2 min');
  });

  it('has no scale line: neither demo runs an autoscaler (decided 2026-11-27, card 81)', () => {
    show(HISTORY);
    expect(page.querySelector('.ag-scale')).toBeNull();
  });
});
