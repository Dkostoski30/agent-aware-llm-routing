# Gate 5: every thesis CSV and graph rebuilds from the committed results

Planned 2026-11-28, on branch `feature/phase-5`, after P5.4 and P5.4c (card 82).

Goal:
`make figures` rebuilds every derived CSV and graph the thesis uses from the results committed in the repo, with no
cluster, and shows each comes out byte for byte the same as the committed copy (PLAN.md Gate 5: "every CSV and graph in
the thesis regenerates from `make experiment`").

Depends on:
P5.1b, P5.1c, P5.2, P5.3, P5.3b (E1-E3), P2.9 and P4.13b (the simulator's validation).

Decided (the user, 2026-11-28):
1. **Regenerating is from the committed raw files**, no reruns: what a run measured live (the replay `.jsonl`, the
   per-file CSV, its `-waiting`, `-gpu`, `-autoscale` and `-cpu-hpa` CSVs, the `.meta.json`) is the record, and every
   file computed from it must come back the same. The runs stay reproducible through the command, commit and system
   hash in each `.meta.json`. Offered: rerunning E1-E3 (days, before 30.11 impossible); one rerun as a spot check.
2. **The thesis's results are E1-E3 and the simulator's validation**: P5.1b and P5.1c (E1), P5.2's real and simulated
   squares and its two scale-down replays (E2), P5.3 and P5.3b (E3), P2.9's table (Gate 2) and P4.13b's (the remapped
   simulator the E2 sim runs use). Offered: E1-E3 only; everything in `experiments/results/`.
3. **P5.3's summary stays as P5.3 wrote it, a stated limit** (after Claude's first rebuild, 27 of 28 the same):
   `p5-3-failover-4be74dd7b3f5-summary.csv` was written on 2026-11-27 by the tool at c907627, before card 79 (f44dadd)
   added the `cut_calls` column; rebuilt today it gains that column, empty for P5.3, and every other value is the same.
   `make figures` reports it `DIFFERS` and exits 1. Offered: rebuild and commit it in today's format; leave P5.3 out
   of the inventory.

Claude's choices:
- **`experiments/figures.yaml` names the inputs; the tools' own rules name the outputs.** A series gives each file's
  graph (`file_outputs(...).graph`, as make experiment draws it) and its square CSV, or with an autoscale section its
  autoscale and square CSVs (`make autoscale-square`); a single experiment file gives its graph; a failover file gives
  its seeds' summary (`write_summary` over the seeds' `.meta.json`, as `make failover-check` writes it); a validation
  entry gives `sim/validation-<hash>.csv` from the experiment's CSV. 28 files: 18 graphs and 10 CSVs.
- **P2.9's table comes from the experiment file it was made with**, read from git at `ba8ebf5`
  (`experiments/validate-sim.yaml` hashed 5593507542a4 then; today it hashes f27264e942ba, P4.13b's).
- **Built into a temporary folder and compared with the copy in `HEAD`**, not in place: `validation` refuses to write
  over its table, and in place a difference would show only in `git status`. A file is `same` when its bytes are
  HEAD's, or when the blob `git hash-object --path` gives for it is HEAD's (the csv module writes `\r\n`, which
  `core.autocrlf=input` commits as `\n`; P2.9's table was committed with `\r\n` before that rule and stays so).
  Otherwise `DIFFERS`, or `MISSING` when HEAD has no such file; `make figures` exits 1 unless all are `same`.
- **No change to `loadgen/`**: the script calls the tools' functions (`graph.render`, `square_compare.compare`,
  `autoscale_square.compare`, `failover.write_summary`, `validation.table`). Two naming rules that live only in a
  tool's `main` are restated with a comment: the autoscale CSV beside the square's, and the failover summary's name.
- **A file that differs is reported, not fixed**: the user decides between a fix (its own commit) and a stated limit.

Files allowed:
- `experiments/figures.py`, `experiments/figures.yaml`, `experiments/tests/test_figures.py` (new).
- `Makefile`: `figures`.
- `PLAN.md`: Gate 5's line; this card; `experiments/log.md`: the Gate 5 entry.

Interfaces / outputs:
- `make figures`: one line per file, then `figures: N of 28 the same`; exit 0 only when all 28 are.

Claude's first rebuild (2026-11-28, before the user's run): 27 of 28 the same in 10 s, every graph included; the 28th
P5.3's summary (decision 3). Tests: `experiments/tests/test_figures.py` 18; 9 of 9 rule-line changes caught.

Done when (the user runs these):
- `make test` and `make lint` pass.
- `make figures`, with no cluster: `figures: 27 of 28 the same`, the one `DIFFERS` line P5.3's summary (decision 3),
  exit 1; Gate 5 green with that stated limit.
- Then the Gate 5 entry and PLAN line; the user merges `feature/phase-5` into master and tags `gate-5`.

Record in:
`experiments/log.md` (Gate 5), PLAN.md.
