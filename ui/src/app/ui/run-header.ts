import { Component, input } from '@angular/core';
import { Status } from './status';

/** Where the run is (RunHeader card), without the design's task heading: the chat shows the task just above as the
 * user's message (P6.1). Running reads "Step 3 · 5 expected": expected
 * is x-expected-steps, an estimate, so the wording never promises it. The task type comes with the scenario step
 * (P4.8). The Answer/Steps tabs have no task, at most Phase 6 polish (card 29). No horse here: the answer below
 * trots while the run works, and a page shows one horse (P6.1). */
@Component({
  selector: 'app-run-header',
  imports: [Status],
  template: `
    <div class="ag-run-head">
      <div class="ag-run-meta">
        <span class="ag-now">
          @switch (state()) {
            @case ('running') {
              Step {{ step() }} · {{ expected() }} expected
            }
            @case ('done') {
              Finished in {{ elapsed() }}
            }
            @case ('failed') {
              <app-status state="failed" label="Failed" /> after {{ elapsed() }}
            }
          }
        </span>
        <code>{{ runId() }}</code>
      </div>
      <div class="ag-progress" aria-hidden="true">
        @for (segment of segments(); track $index) {
          <i [class]="segment"></i>
        }
      </div>
    </div>
  `,
  styles: ':host { display: contents; }',
})
export class RunHeader {
  readonly runId = input.required<string>();
  readonly state = input.required<'running' | 'done' | 'failed'>();
  // The x-step of the call in flight and x-expected-steps; shown while running.
  readonly step = input(0);
  readonly expected = input(0);
  // Shown once the run is over.
  readonly elapsed = input('');
  readonly segments = input.required<string[]>();
}
