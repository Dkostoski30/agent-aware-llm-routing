import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Sparkline } from './sparkline';

describe('Sparkline', () => {
  let fixture: ComponentFixture<Sparkline>;
  let page: HTMLElement;

  const points = (selector: string) => page.querySelector(selector)?.getAttribute('points');

  function show(values: number[], pods: number[], podsMax: number) {
    fixture.componentRef.setInput('values', values);
    fixture.componentRef.setInput('pods', pods);
    fixture.componentRef.setInput('podsMax', podsMax);
    fixture.detectChanges();
  }

  beforeEach(() => {
    fixture = TestBed.createComponent(Sparkline);
    page = fixture.nativeElement as HTMLElement;
  });

  it("draws the design's spark(): the values as a line over a filled area, scaled to their highest", () => {
    show([0, 4, 2], [2, 1, 2], 2);
    expect(points('.line')).toBe('0.0,54.0 120.0,6.0 240.0,30.0');
    expect(points('.area')).toBe('0,56 0.0,54.0 120.0,6.0 240.0,30.0 240,56');
  });

  it('draws the pods as a dashed step line on their own scale, 0 to podsMax', () => {
    show([0, 4, 2], [2, 1, 2], 2);
    expect(points('.reps')).toBe('0.0,6.0 120.0,6.0 120.0,30.0 240.0,30.0 240.0,6.0');
  });

  it('puts the pods top at podsMax, not at their own highest', () => {
    show([0, 4, 2], [1, 1, 1], 4);
    expect(points('.reps')).toBe('0.0,42.0 120.0,42.0 120.0,42.0 240.0,42.0 240.0,42.0');
  });

  it('draws an all-zero history flat at the bottom rather than dividing by zero', () => {
    show([0, 0, 0], [0, 0, 0], 1);
    expect(points('.line')).toBe('0.0,54.0 120.0,54.0 240.0,54.0');
    expect(points('.reps')).toBe('0.0,54.0 120.0,54.0 120.0,54.0 240.0,54.0 240.0,54.0');
  });

  it('draws a single value across the whole width', () => {
    show([3], [1], 1);
    expect(points('.line')).toBe('0.0,6.0');
  });

  it("keeps the design's box: 240 x 56, stretched to the panel, hidden from screen readers", () => {
    show([0, 1], [1, 1], 1);
    const svg = page.querySelector('svg.ag-spark')!;
    expect(svg.getAttribute('viewBox')).toBe('0 0 240 56');
    expect(svg.getAttribute('preserveAspectRatio')).toBe('none');
    expect(svg.getAttribute('aria-hidden')).toBe('true');
  });
});
