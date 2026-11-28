import { Component, computed, input } from '@angular/core';
import { ClusterHistory } from './cluster';
import { Sparkline } from './sparkline';

/** The cluster's remaining work as the design's RemainingWork (D14): the number, its history as the design's chart
 * with the ready pods on their own scale, and a legend. Each active run counts max(expected − step, 1) (D2, P3.8).
 * The chart came back in P5.4b (the user, 2026-11-27), after card 47 left it out for a quieter panel (2026-11-04);
 * the design's scale line stays out, since neither demo runs an autoscaler. With no history read, the number shows
 * alone. How it is counted is on the number's hover, not a caption line (P6.3). */
@Component({
  selector: 'app-remaining-work',
  imports: [Sparkline],
  template: `
    <section class="ag-psec">
      <h3 class="ag-psec-title">
        Remaining work
        @if (history(); as history) {
          <small>last {{ minutes() }} min</small>
        }
      </h3>
      <div class="ag-rw">
        <div class="ag-metric" [title]="counted()">{{ steps() }}<small>steps</small></div>
        @if (history(); as history) {
          <app-sparkline [values]="history.remaining" [pods]="history.pods" [podsMax]="history.pods_max" />
        }
        @if (history(); as history) {
          <div class="ag-rw-legend">
            <span><i></i>Remaining work</span><span><i class="reps"></i>Pods, 0 to {{ history.pods_max }}</span>
          </div>
        }
      </div>
    </section>
  `,
  styles: ':host { display: contents; }',
})
export class RemainingWork {
  readonly steps = input.required<number>();
  readonly runs = input.required<number>();
  readonly history = input.required<ClusterHistory | null>();
  protected readonly counted = computed(() => `Σ max(expected − step, 1) over ${this.runs()} active runs`);

  // The window the history spans, from its steps: app.history_seconds over the scrape interval.
  protected readonly minutes = computed(() => {
    const history = this.history();
    return history === null ? 0 : Math.round(((history.remaining.length - 1) * history.step_seconds) / 60);
  });
}
