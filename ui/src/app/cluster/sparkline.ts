import { Component, computed, input } from '@angular/core';

// The design's spark() (docs/design-system/components/bundle.js): a 240 x 56 box stretched to the panel's width, the
// line 2 px above the bottom at 0 and 6 px below the top at its highest.
const WIDTH = 240;
const HEIGHT = 56;
const BOTTOM_GAP = 2;
const TOP_GAP = 6;

/** RemainingWork's chart (D14, P5.4b): the values as a teal line over a filled area, the pods as a dashed step line
 * on their own scale from 0 to podsMax, as the design's spark() draws them. Values scale to their own highest, at
 * least 1, so a history of zeros lies flat at the bottom. */
@Component({
  selector: 'app-sparkline',
  template: `
    <svg class="ag-spark" viewBox="0 0 240 56" preserveAspectRatio="none" aria-hidden="true">
      <polygon class="area" [attr.points]="area()" />
      <polyline class="line" vector-effect="non-scaling-stroke" [attr.points]="line()" />
      <polyline class="reps" vector-effect="non-scaling-stroke" [attr.points]="steps()" />
    </svg>
  `,
  styles: ':host { display: contents; }',
})
export class Sparkline {
  readonly values = input.required<number[]>();
  readonly pods = input.required<number[]>();
  readonly podsMax = input.required<number>();

  private x(i: number, count: number): string {
    return ((i * WIDTH) / Math.max(count - 1, 1)).toFixed(1);
  }

  private y(value: number, top: number): string {
    return (HEIGHT - BOTTOM_GAP - (value * (HEIGHT - BOTTOM_GAP - TOP_GAP)) / top).toFixed(1);
  }

  protected readonly line = computed(() => {
    const values = this.values();
    const top = Math.max(1, ...values);
    return values.map((value, i) => `${this.x(i, values.length)},${this.y(value, top)}`).join(' ');
  });

  protected readonly area = computed(() => `0,${HEIGHT} ${this.line()} ${WIDTH},${HEIGHT}`);

  // Each value held until the next one: a step down or up at each point, as the design draws the pod count.
  protected readonly steps = computed(() => {
    const pods = this.pods();
    const top = this.podsMax();
    return pods
      .map((value, i) => {
        const x = this.x(i, pods.length);
        const held = i > 0 ? `${x},${this.y(pods[i - 1], top)} ` : '';
        return `${held}${x},${this.y(value, top)}`;
      })
      .join(' ');
  });
}
