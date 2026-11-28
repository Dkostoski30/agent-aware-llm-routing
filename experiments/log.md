# Experiment and verification log

Newest entry first. Every task's done-when output goes here, plus anything surprising.

## Template

```
### YYYY-MM-DD · <task ID> · <green | red>
Command: <what you ran>
Result: <key lines of output, numbers>
Notes: <surprises, decisions, what changed>
```

---

### 2026-11-28 · P6.1-P6.3 · practical part green (the UI cohesion night; the second rehearsal's infrastructure part and Gate 6 still open)
Command: Claude, unattended (the user, 2026-11-28): cards 84 and 85 committed by the user (4212d86, bb6f629, d4a1842); card 86 uncommitted · Claude's dry run, 22:28: `make test`, `make lint` · `make demo-rehearsal PART=practical` on demo, browser and UI on laptop 1 (one pod), LightingService stopped by the user
Result:
- **Practical green on the first try**, 2 of 2 rounds, 21:29:43-21:30:20 UTC (`experiments/results/demo-rehearsal-14dc6df46659-practical-20261128T212943/`): every pick and answer right and shown, no raw error, failure caption or stuck spinner on the new UI. Turns round 1 / round 2 (s): group-total 4.1 / 3.1, south-total-follow-up 3.1 / 3.1, termination-diff 3.1 / 2.1, status-1043 5.1 / 4.1, poem 1.0 / 1.0.
- **Source:** d4a1842 with 15 files uncommitted, card 86's (the user chose to commit in the morning); `summary.json` lists them.
- WSL's memory, start → end: round 1 3,056 → 3,026 MiB available, round 2 3,033 → 3,043; swap 1,071 → 1,090 MiB, from the evening's earlier real sitting, steady here.
- Unseen, each round: the UI's `GET /auth/me` 401 before the user registers, as designed.
- **Dry run:** `make lint` passed; `make test` passed 3,715 Python, 22 training and 290 of 291 UI specs. The one failure compared the cache and latency chips' full class strings, which card 86 gives `ag-num`; the spec now expects it (card 86), and all 291 UI specs pass.
Notes:
- The night's UI: one horse per page (the answer's), the run header without the question and with a 3 px steady bar, scenario cards of a title and a working question, a shorter New task paragraph, monospace for names only, the panel's explanations and replay command on hover, pods "Running n · Waiting n". D14's new sentence awaits the user's wording.
- **Left for Gate 6:** the infrastructure part on real through laptop 2 (its checkout needs the night's commits), then the Gate 6 entry.

### 2026-11-28 · Gate 5 · green with a stated limit (every thesis CSV and graph rebuilds from the committed results, but one)
Command: Claude: card 83, tests first (`experiments/tests/test_figures.py` 18; 9 of 9 rule-line changes caught), committed 91d0a35 · the user: `make test`, `make lint`, `make figures` (no cluster needed, ~10 s)
Result:
- **27 of 28 the same** as HEAD's copies: all 18 graphs (P5.1b and P5.1c files a-d, P5.2 real a-d and sim a-d, both scale-down replays), the four square CSVs, both autoscale CSVs, P5.3b's failover summary, and both validation tables: P2.9's (`sim/validation-5593507542a4.csv`, rebuilt from `experiments/validate-sim.yaml` as it was at ba8ebf5) and P4.13b's (`sim/validation-f27264e942ba.csv`).
- **The limit:** P5.3's `p5-3-failover-4be74dd7b3f5-summary.csv` DIFFERS. It was written on 2026-11-27 by the tool at c907627; card 79 (f44dadd) then added a `cut_calls` column, which a rebuild today adds, empty for P5.3. Every other value is the same. Kept as P5.3 wrote it (the user, 2026-11-28), so `make figures` exits 1.
Notes:
- "Regenerates" means from the committed raw files, no reruns (the user, 2026-11-28): the replays, per-file CSVs, live `-waiting`, `-gpu`, `-autoscale` CSVs and `.meta.json` are the record; the runs stay reproducible through the command, commit and system hash in each `.meta.json`.
- A file counts the same when its bytes are HEAD's or its `git hash-object --path` blob is: the csv module writes `\r\n`, which `core.autocrlf=input` commits as `\n`, while P2.9's table was committed with `\r\n` before that rule.
- The inventory is E1-E3 and the simulator's validation (`experiments/figures.yaml`). Phase 5 is closed; tag `gate-5`.

### 2026-11-28 · P5.4 · green (the demo rehearsal: both parts twice in a row, the UI and the browser on laptop 2)
Command: the practical part as in P5.4c's entry below · the user, on real: `make up`, `make grafana-off`, `make app-forward-lan`, `make demo-runner`, `windows/expose-app-backend.ps1 -Laptop2 192.168.1.144` (laptop 1, admin), `windows/ui-laptop2.ps1 -ProfileName real` and `windows/browser-server.ps1` (laptop 2), LightingService stopped, `make demo-rehearsal PART=infrastructure BROWSER_HOST=192.168.1.144`
Result:
- Practical green (2 of 2, 18:13:30-18:14:48 UTC): every pick and answer right and shown (P5.4c's entry).
- Infrastructure green (2 of 2, 18:32:44-18:51:58 UTC, `experiments/results/demo-rehearsal-14dc6df46659-infrastructure-20261128T183244/`, source c647330, clean): in each round Start `steady`, Kill at 60.9 / 60.2 s, the killed pod gone from the panel 1.2 / 1.1 s after the press (card 80's bound 5 s), its replacement Ready after 118.1 / 122.3 s, the replay done with 20 of 20 runs and 0 calls lost, the kill taken (`last_kill` the pod pressed). Replays `experiments/results/replays/demo-steady-20261128T183252.jsonl`, `...T184228.jsonl`.
- No raw error, failure caption or stuck spinner in any of the four rounds. Unseen, each round: the UI's `GET /auth/me` 401 before the user registers, as designed.
- WSL's memory on real, start → end: round 1 1,396 → 1,404 MiB available, swap 455 → 688 MiB; round 2 1,412 → 1,484, swap 688 → 778.
Notes:
- **The margin on real is thin but held.** Available stayed at ~1.4 GB (card 81 had 92 MB free and 2.2 GB in swap with the UI and its browser in WSL), but swap grew by 233 and then 90 MiB across the rounds, so the two pods still push pages out. No read timed out. If a later sitting shows a "could not be read" caption, the fallback stays `.wslconfig` from 10 to 12 GB.
- The demo as given: the cluster on laptop 1, the UI and the presenter's browser on laptop 2, `make grafana-off` (`docs/demo-runbook.md`, "Two laptops").

### 2026-11-28 · P5.4c · green (the UI and the rehearsal's browser on the second laptop; P5.4's practical part green)
Command: tests first (Claude: rehearsal 87, from 70; 11 of 11 rule-line changes caught; the three PowerShell scripts parsed by Windows PowerShell 5.1) · the user: `make test`, `make lint`, commit 9c6b65f; `make up PROFILE=demo`, `make grafana-off`, `make app-forward-lan`, `windows/expose-app-backend.ps1 -Laptop2 192.168.1.144` (laptop 1, admin), `windows/ui-laptop2.ps1 -ProfileName demo` and `windows/browser-server.ps1` (laptop 2), `make demo-rehearsal PART=practical BROWSER_HOST=192.168.1.144`
Result:
- Practical green: round 1 passed, round 2 passed, 18:13:30-18:14:48 UTC, every turn's pick right and its answer right and shown (`experiments/results/demo-rehearsal-14dc6df46659-practical-20261128T181330/`, source e2602ee, clean).
- Turns, round 1 / round 2 (s): group-total 5.6 / 3.4, south-total-follow-up 2.2 / 2.2, termination-diff 2.2 / 2.2, status-1043 5.4 / 5.4, poem (out of scope, 1 step) 1.1 / 1.2.
- WSL's memory, start → end: round 1 4,226 → 4,103 MiB available, round 2 4,114 → 4,129; swap 323 MiB throughout, not growing.
- Unseen, each round: one console 401, the UI's `GET /auth/me` on the first page before the user registers (`ui/src/app/auth/auth.ts`), as designed.
Notes:
- The first `expose-app-backend.ps1` stopped at its own check, "nothing answers on 172.24.174.217:8081 in WSL", because `make app-forward-lan` was not running yet; it went through once it was.
- **Demo profile only:** one 1.7B pod leaves ~4 GB available. The tight case is real with two pods (1,153 MB available and 1.1 GB in swap on 2026-11-28 with no UI in WSL); the infrastructure part on real is still to run, with `make grafana-off` and the UI on laptop 2. If a round there drops under ~500 MiB available or its swap grows, the fallback is `.wslconfig` from 10 to 12 GB.
- e2602ee holds `make grafana-off` and its card, PLAN and runbook lines, plus three demo replays from `experiments/results/replays/` (one `.partial`), under P5.1b/P5.1c's commit message; it is pushed, so it stays as it is.

### 2026-11-28 · P5.4b · green (the design's RemainingWork chart in the panel, from GET /cluster/history; closed by the user)
Command: tests first (Claude: app 210, schemas 297, UI cluster specs 67; 10 of 10 app and 13 of 13 UI rule-line changes caught; `make lint`) · the user, on real after a restart: `make up`, `make app-forward`, `make ui PROFILE=real`, `make demo-runner`, the panel watched while it ran. Then Claude, read only: the app's log, `free -m`, the pods
Result:
- The user closed it green (2026-11-28). The app's log over 15 min: 53 of 53 `GET /cluster/history` answered 200, and 53 of 54 `GET /cluster`.
- The one 503 (18:00:33 local) was `Kubernetes did not answer`: the pod list's read ran past its 5 s timeout (`ReadTimeout`), so the panel showed "The cluster numbers could not be read." for one read and the next one worked. kubectl's port-forward logged a `broken pipe` the same second, the browser side hanging up on that request.
Notes:
- **Cause: memory.** WSL is capped at 10 GB (`.wslconfig`); with both vLLM pods loaded it had 92 MB free, 1.2 GB available and 2.2 GB in swap, so k3s's API server answered late. Before the restart, IntelliJ held 1.4 GB on Windows and LightingService (P4.13d's blocker) was running.
- **For P5.4's run:** its rehearsal counts "could not be read" as a failure caption, so one such slow read fails a round. The user chose to move the UI and its browser to the second laptop (Windows, no WSL), not yet planned.

### 2026-11-28 · P5.4a · green (the panel follows Start and Kill: pods from the Kubernetes API, a read at once after a press; closed by the user)
Command: tests first (Claude: app 192, UI cluster specs 49, rehearsal 72; 10 of 10 app and 4 of 4 UI changes caught; `make lint`) · the user: `make test`, `make lint`, the live check on real (Start, Kill) and the commit 0b7582c
Result:
- Closed green by the user (2026-11-28) after the live check; what the panel showed was not written down.
Notes:
- 0b7582c also holds `experiments/results/replays/demo-steady-20261127T115721.jsonl`, the replay from the user's first Start press.

### 2026-11-27 · P5.3b · green (with the pod's containers stopped at once, the kill cut 4 to 13 calls per replay; retry-on sent every cut call again and completed 200 of 200 runs, retry-off 178 of 200)
Command: Claude: card 79, tests first (`loadgen/tests/test_failover.py` +20, mutation-checked on the rule lines; `experiments/tests/test_p5_3b.py` 2; 2,129 Python tests in loadgen, experiments and schemas passed, ruff and mypy on the changed files; the user skipped `make test` and `make lint` for the night) · the user, one block: commits 32c1d2e (P5.3's results) and f44dadd (this card's code), `sudo -v` and its keep-alive, `make down`, `make up PROFILE=sim`, `make failover-check EXPERIMENT=experiments/p5-3b-failover.yaml` (2026-11-27 02:58 to 05:31 local, 12 replays in one go). File hash 2e206d51b141, system hash 0be0c2c5a784 and commit f44dadd at all four seeds, only result files uncommitted. Then Claude, read only: the four `.meta.json`, `p5-3b-failover-2e206d51b141-summary.csv`, the replay lines and logs, P5.3's no-kill replays.
Result:
- **Clean apart from the kill:** 12 replays of 50 runs; 0 runs failed on their deadline, no kill or replacement error, the picker restarted 0 times; every no-kill reference 50 of 50 with 0 retries.
- **The stop cut what the delete had not:** the killed pod answered calls at most 0.41 s after the kill was asked for (the crictl lookups run before the stop), against 3.0 s in P5.3. Most failed attempts were gateway 503s: with the retry on, 25 of the 33 attempts sent again, the other 8 streams cut mid-reply; with it off, 3 of the failed calls were cut streams.
- **Per seed** (sim, `burst-fan-out-heavy`, 2 pods, affinity on; at 245 s the pod with the most live pins stopped with SIGKILL, then force-deleted):

  | seed | variant | live pins at the kill | calls on the killed pod at the kill | cut by the kill | retries | runs failed by the kill | completion | verdict |
  |---|---|---|---|---|---|---|---|---|
  | 6 | retry-off | 7 against 2 | 11 | 11 | 0 | 7 | 43 of 50 | control |
  | 6 | retry-on | 8 against 1 | 13 | 13 | 13 | 0 | 50 of 50 | **passed** |
  | 9 | retry-off | 4 against 1 | 5 | 5 | 0 | 4 | 46 of 50 | control |
  | 9 | retry-on | 3 against 2 | 4 | 4 | 4 | 0 | 50 of 50 | **passed** |
  | 10 | retry-on | 6 against 2 | 8 | 10 | 10 | 0 | 50 of 50 | **passed** |
  | 10 | retry-off | 6 against 2 | 9 | 10 | 0 | 6 | 44 of 50 | control |
  | 13 | retry-on | 5 against 4 | 7 | 7 | 6 | 0 | 50 of 50 | **passed** |
  | 13 | retry-off | 5 against 4 | 6 | 7 | 0 | 5 | 45 of 50 | control |

  Over the seeds: retry-on 100% at every seed; retry-off mean 89.0% (86-92%). Cut calls beyond those running at the kill were sent to the killed pod during the settle, before the picker learnt of it. Many cut calls needed both retries: the first, 5 s after, got another 503, and the second was answered on the pod left.
- **The recovery cost** (each run's time less its no-kill time, runs finished in both; seconds, median and max):

  | seed | variant | runs with a call on the killed pod | median, max | the rest | median, max | not finished on one side | steps sent again, time lost |
  |---|---|---|---|---|---|---|---|
  | 6 | retry-on | 8 | 10.3, 28.4 | 42 | 0.7, 12.9 | 0 | 8, 50.4 s |
  | 9 | retry-on | 3 | 11.6, 13.8 | 47 | 0.0, 15.6 | 0 | 3, 18.3 s |
  | 10 | retry-on | 6 | 9.6, 14.4 | 44 | 0.0, 23.0 | 0 | 6, 35.7 s |
  | 13 | retry-on | 5 | 8.4, 10.6 | 45 | 0.0, 18.0 | 0 | 5, 31.3 s |

  In retry-off every run hit by the kill failed, so none is paired (7, 4, 6, 5 not finished); its other runs' median 0.0 s, max 13.1-22.8 s. A run whose call the kill cut finished 8.4-11.6 s later at the median: the 5 s backoff once or twice and the call again on a pod left with the load. Simulated times, optimistic (Gate 2, P2.9).
- **The noise between two replays** (each seed's no-kill here against P5.3's, the same seed and variant a night apart): per run, median 0.0 s, max 2.3, 6.4, 16.4 and 27.6 s at seeds 13, 10, 6, 9; total run time -1.7 to +2.2%. So one run's extra time is read against a noise of tens of seconds; the medians are not.
Notes:
- The verdict is the one fixed before the run (card 79): retry-on passes a seed when the kill cut at least one call, the retry sent it again and no run failed by the kill. P5.3 stays red as run.
- At seed 13 one of `hotpotqa-195-23` step 2's two fanned-out calls was answered by the killed pod and counted cut, as its twin was retried: a fanned-out step's calls share a key in the report (P4.4's rule). The run's verdict does not change with it.
- The ~3 s window in P5.3 and this stop's ~0.4 s fit the kubelet's grace and the crictl calls' time; neither is checked further.

### 2026-11-27 · P5.3 · red (the kill hit 4 to 11 calls at every seed, retry-on completed 200 of 200 runs and retry-off 197, but the retry never fired: every call on the killed pod with the retry on was answered by that pod after the kill)
Command: Claude: card 77, tests first (`loadgen/tests/test_failover.py` +24, `experiments/tests/test_p5_3.py` 5), committed c907627 · the user, laptop idle, Windows' AC standby off: `make test`, `make lint`, `make down`, `make up PROFILE=sim`, `make failover-check EXPERIMENT=experiments/p5-3-failover.yaml` (2026-11-26 23:46 to 2026-11-27 02:18 local, 12 replays in one go). File hash 4be74dd7b3f5, system hash 4191516da9e7 at all four seeds, commit c907627. Then Claude, read only: the four `.meta.json`, `p5-3-failover-4be74dd7b3f5-summary.csv`, the replay lines and logs.
Result:
- **Clean apart from the kill:** 12 replays of 50 runs; 0 runs failed on their deadline, no kill or replacement error, the picker restarted 0 times; every no-kill reference 50 of 50 with 0 retries.
- **Per seed** (sim, `burst-fan-out-heavy`, 2 pods, affinity on; at 245 s the pod with the most live pins force-deleted with no grace):

  | seed | variant | live pins at the kill | calls on the killed pod at the kill | answered by it | retried | runs failed by the kill | completion | the rule's verdict |
  |---|---|---|---|---|---|---|---|---|
  | 6 | retry-off | 5 against 4 | 7 | 7 | 0 | 0 | 50 of 50 | control |
  | 6 | retry-on | 5 against 4 | 6 | 6 | 0 | 0 | 50 of 50 | passed |
  | 9 | retry-off | 4 against 1 | 5 | 5 | 0 | 0 | 50 of 50 | control |
  | 9 | retry-on | 4 against 3 | 4 | 4 | 0 | 0 | 50 of 50 | passed |
  | 10 | retry-on | 5 against 4 | 7 | 7 | 0 | 0 | 50 of 50 | passed |
  | 10 | retry-off | 7 against 2 | 11 | 8 | 0 | 2 | 48 of 50 | control |
  | 13 | retry-on | 6 against 3 | 9 | 9 | 0 | 0 | 50 of 50 | passed |
  | 13 | retry-off | 5 against 4 | 7 | 7 | 0 | 1 | 49 of 50 | control |

  Over the seeds: retry-on 100% at every seed; retry-off mean 98.5% (96-100%).
- **The retry never fired.** retry-on sent 0 calls again at every seed. Each call running on the killed pod at the kill, and each sent to it just after, was answered by it 10 ms to 3.0 s after the delete was asked for (26 calls at the kill with the retry on, all answered). P4.4 saw the same window: the old pod keeps serving ~3 s after a force delete. Calls here take a median of 1.0-1.9 s (p90 2.8-4.1 s), so most end inside it. The retry-off losses were the calls that did not: at seed 10, two fanned-out calls of `hotpotqa-22-19` step 2 cut mid-reply and `tau2_retail-861-23` step 2 a gateway 503; at seed 13, `hotpotqa-85-29` step 3, sent to the killed pod 194 ms after the kill (its pin not yet moved, so it is not among the calls running at the kill), one fanned-out call answered and its twin cut mid-reply. With the retry on, no call was cut, so the four "passed" verdicts by the rule fixed before the runs do not show the retry recovering anything.
- **The recovery cost** (each run's time less its no-kill time, runs finished in both; seconds, median and max):

  | seed | variant | runs with a call on the killed pod | median, max | the rest | median, max | not finished on one side |
  |---|---|---|---|---|---|---|
  | 6 | retry-off | 5 | 1.9, 5.6 | 45 | 0.4, 19.0 | 0 |
  | 6 | retry-on | 5 | 2.4, 19.2 | 45 | 0.4, 18.0 | 0 |
  | 9 | retry-off | 4 | 3.1, 8.7 | 46 | 0.0, 32.9 | 0 |
  | 9 | retry-on | 4 | 2.1, 7.9 | 46 | 0.0, 33.7 | 0 |
  | 10 | retry-on | 5 | 7.7, 10.5 | 45 | 0.0, 19.1 | 0 |
  | 10 | retry-off | 5 | 1.4, 1.8 | 43 | 1.5, 17.5 | 2 |
  | 13 | retry-on | 6 | 0.5, 9.1 | 44 | 0.0, 18.6 | 0 |
  | 13 | retry-off | 4 | 2.1, 8.1 | 45 | 0.0, 16.5 | 1 |

  Every run pinned to the killed pod had a call on it at the kill, so the "pinned, not running" group is empty at every seed; 0 steps were sent again, 0 s lost to retries. The runs hit by the kill took 0.5-7.7 s longer at the median; the rest's max of 16.5-33.7 s is the gap between two replays of the same seed plus one pod carrying the third burst, as large as the kill's own cost. Simulated times, optimistic (Gate 2, P2.9).
Notes:
- Decided after the run (the user, 2026-11-27): P5.3 is **not green**, though the rule fixed before the runs passes retry-on at all four seeds, as the retry was not exercised; a follow-up card, P5.3b, is to make the kill cut calls with the retry on. Offered: green with the limit stated, or inconclusive on the retry. P4.4's aa3c44493359 (3 cut calls retried and answered, 30 of 30) stays the evidence that the retry recovers a cut call.
- What the rule missed: it counted the calls running on the killed pod, not the calls the kill cut, so a seed whose calls all finished in the pod's last seconds passes. The report's on_killed lists both, as "answered by" or "failed".
- At seed 13's retry-off the variant's `set-routing` got a curl 500 on its first try and passed on its second, before the replay started.
- The ~3 s window's cause (the kubelet's SIGTERM, then SIGKILL after its minimum grace, with the simulator finishing its streams in between) fits the times and is not checked.

### 2026-11-26 · P5.2 · green (E2: no autoscaler finishes faster than the queue; on the simulator remaining work costs 41% fewer idle pod-minutes; every autoscaler scaled down mid-replay with no run interrupted)
Command: Claude: card 76, tests first (`loadgen/tests/test_autoscale_square.py`, `experiments/tests/test_p5_2.py`; `uv run --locked pytest` 3,510 passed), committed 4d7f463 on the guard's 6a08ed9 · the user, laptop idle, `LightingService` stopped: sitting 1, `make experiment NAME=p5-2-real-a` (2026-11-25 23:40 to 00:30, before the commits, the same files on disk); then one block from 08:40 on 2026-11-26, `make experiment-series NAME=p5-2-real` (b, c, d), `make experiment NAME=p5-2-scale-down-real`, `make up PROFILE=sim` (failed, below), and a second block from 16:50, `make up PROFILE=sim`, `make experiment-series NAME=p5-2-sim`, `make experiment NAME=p5-2-scale-down-sim`, `make autoscale-square` for both series. Files real a 1ec495dfcf6b (seed 6), b f7339381e7c6 (9), c 3d2050027e6d (10), d 27e6bebda8f3 (13), scale-down ad0ec6e190d2; sim a c051ad6022cb, b 6bedc4a76651, c b633aa84e4cf, d 063a680471fd, scale-down d35e313af6e9; system hash 9b0fc7aaa42c in all ten. Then Claude, read only: the logs, both reports, the `.meta.json` and autoscale CSVs.
Result:
- **Clean:** 34 replays, 0 failed calls, 0 failed and 0 interrupted kept runs, no stall; the KEDA operator restarted once, during the real scale-down's cpu variant, and never in a square.
- **Sitting 1's rule held:** in real file a every second pod was Ready 125-130 s after the rise (limit 300 s), so the rest ran. Over the real square, 120-160 s.
- **Real 1<->2 square, against queue** (`p5-2-real-autoscale.csv`, `p5-2-real-square.csv`; a positive gap is better than queue):

  | | total run time per file | mean, spread | verdict | spec rose | verdict |
  |---|---|---|---|---|---|
  | cpu | -9.5, -1.2, +2.8, -6.2% | -3.5%, 12.4% | no difference shown | 35 s in every file, against 85-145 s | **earlier** (+71.4%, spread 17.0%) |
  | pressure | +2.8, -2.8, +5.1, -5.6% | -0.1%, 10.7% | no difference shown | 140-145 s; queue 85 s in b | no difference shown |
  | remaining | -3.2, +3.4, +1.2, -4.3% | -0.7%, 7.7% | no difference shown | 145 s; queue 85 s in b | no difference shown |

  Idle pod-minutes, reported (decision 5): cpu 8.58-12.42, pressure 7.25-11.50, remaining 7.08-10.92, queue 7.33-11.08. By position, each total over its file's mean: 1st 1.030, 2nd 0.995, 3rd 0.987, 4th 0.988.
- **Sim square at scale, against queue** (`p5-2-sim-autoscale.csv`):

  | | per file | mean, spread | verdict |
  |---|---|---|---|
  | total run time | -3.8, -2.2, -6.0, -2.0% | -3.5%, 4.0% | no difference shown |
  | spec rose | 0, -3.6, 0, +3.3% | -0.1%, 6.9% | no difference shown |
  | idle pod-minutes | 15.75 against 26.17, 15.42 against 21.58, 17.75 against 36.50, 13.50 against 25.00 | +41.4%, 22.8% | **fewer** |

  The most pods asked for: remaining 3-4, queue 6-8 (the ceiling in three files). By position: 1st 1.007, 2nd 0.993.
- **The scale-down replays** (`burst-gap`, seed 6; seconds from the replay's start, bursts at 720 and 1,440 s):

  | | rose | Ready | first scale-down | rose again | interrupted kept runs | idle pod-min |
  |---|---|---|---|---|---|---|
  | real cpu | 20 s | 145 s | 365 s | 765 s | 0 of 21 | 36.50 |
  | real pressure | 760 s | 885 s | 1,090 s | 1,490 s | 0 of 21 | 27.17 |
  | real remaining | 765 s | 885 s | 1,070 s | 1,505 s | 0 of 21 | 27.00 |
  | real queue | 760 s | 885 s | 1,090 s | 1,510 s | 0 of 21 | 27.33 |
  | sim remaining | 765 s | 925 s | 1,085 s | - | 0 of 21 | 32.42 |
  | sim queue | 770 s | 925 s | 1,085 s | - | 0 of 21 | 35.08 |

  On sim, remaining asked for at most 4 pods and queue 5.
- **Simulated against real, the simulated numbers optimistic (Gate 2, P2.9):** run time p50 on sim 5.2-8.2 s against 12.2-26.3 s on real, and on sim remaining is slower than queue in every file (by 2-6%) where on real the sign changes from file to file; idle time is judged on sim only, where the ceiling lets an autoscaler ask for fewer pods.
Notes:
- **What it shows.** At real 1<->2 on compiled pods the four autoscalers finish alike: CPU gets its second pod ~110 s earlier in every file and still does not finish faster, because a burst on compiled pods is mostly done before any second pod is Ready (120-160 s after the rise). On simulated pods up to 8, remaining work and the queue finish alike within the verdict (remaining slower by 2-6% in all four files, short of "slower" since the mean 3.5% is under the spread 4.0%), and remaining asks for half the pods at 41% fewer idle pod-minutes: P3.10's lead (31-56% on one seed per pattern) holds over four seeds. The thesis claim it supports is cost, not speed.
- **CPU scales down while runs are active.** In the real scale-down file cpu went 1 -> 2 at 20 s and back to 1 at 365 s, then 2 again at 765 s and 1 at 1,435 s. P3.10's and P4.5's reading, that CPU "cannot scale down while anything runs", held on eager pods, where one busy pod read ~100% throughout; compiled pods idle between calls, so CPU falls under its target. That sentence comes out of the thesis text.
- **Every autoscaler scaled down mid-replay with 0 interrupted runs**, the first replays to do so (P4.3's drain under an autoscaler's own scale-down). The second rise came too late: the second burst's runs had finished by ~1,495 s, before a new pod could be Ready, so on this load the window turns a pod back into a cold start.
- **Real a and b have no Windows GPU memory log.** At each file's start WSL's `UtilAcceptVsock: accept4 failed 110` killed the typeperf that the log starts (its process defunct, the CSV empty; `windows_gpu_log_ended_early_with: 1`), with 4.8 GB available, so not memory pressure. c, d and the scale-down files have theirs, with no spill. Two in a row after 1 in 8 in the squares; the guard's two Windows calls just before may be the cause, not shown. A retry for the log's start is a change to `loadgen/` and waits until after P5's series.
- **The first block's `make up PROFILE=sim` failed on the network:** `tls: first record does not look like a TLS handshake` from `prometheus-community.github.io` while installing monitoring. The sim tries then found no cluster and stopped at once, with no results. The second block wrapped `make up` in the same retries and got through on its first try. As P3.10's DNS failures.
- **Clock jumps** 14-19 per square replay and 45-46 per scale-down replay, about 1.6 a minute in both: the scale-down replays are ~28 min long, not a strained host.
- **Real file a ran before the commits,** on c4aed75 with cards 76 and the guard uncommitted. Committing changed no file on disk, so its system hash equals the others' and the comparison took it.
- The guard refused file b's first try at 08:35, `LightingService is RUNNING` after a restart; stopped as admin, the next try ran.

### 2026-11-25 · P4.13d follow-up · green (`make experiment` refuses to start beside the GPU blockers; the live check passed on a working host)
Command: Claude, tests first: 14 new tests in `loadgen/tests/test_experiment.py`, which failed before the code; then the whole Python suite (`uv run --locked pytest`: 3,452 passed, 1 warning, FastAPI's TestClient deprecation, there before); pre-commit on the changed files; 8 changes to rule lines in the check, each caught by a test, one only after a case was added (`sc.exe` failing after it printed a state). Then the live check on this host, read only.
Result:
- **What it does:** on a GPU profile (real, real-plain, demo), right after the readiness check and before the GPU checks or any restart, `make experiment` asks `sc.exe query <service>` and `tasklist.exe` about every entry of the profile's new `host.gpu_blockers`, today `LightingService` and its `LM_Support.exe`. A service that is not stopped, or the process running, stops the run with the command that ends it. A service that is not installed passes (`FAILED 1060`). A Windows that cannot be asked is an error, not a pass. Sim skips it.
- **The live check at 23:08 refused:** `sc.exe exited with 1 and printed '', so the GPU blockers could not be checked`. Every WSL call to Windows was failing then, from the shell too (`UtilAcceptVsock:281: accept4 failed 110`), with the VM at 1.1 GB available and 0.9 GB in swap after 3.5 h up and the squares. That is the error branch working. A pass needs WSL interop working again.
- **The user's live check, later the same night,** `LiveCluster.check_gpu_blockers()` on real with `LightingService` stopped: `blocker check passed`.
Notes:
- `host.gpu_blockers` is in the GPU profiles, so their `profile_sha256` moves. Every file run before this commit has the old hash, and every Phase 5 file after it the new one: P5.2's series all run after it.
- The run blocks' shell check for P4.13d is no longer needed.

### 2026-11-25 · P5.1c · green (the ablation square: no rule shows a difference by the verdict; without priority, 16-19% slower in 3 of 4 files)
Command: Claude: card 75, tests first (`experiments/tests/test_p5_squares.py`, 19 tests over both squares), files p5-1c-a to p5-1c-d and `experiments/series/p5-1c.yaml` (reference `plugin`) · the user, in P5.1b's block, laptop idle, `LightingService` stopped as admin (P4.13d): `make experiment-series NAME=p5-1c`, from 14:20 local; the user restarted the PC at 17:30 during file c for a break, and resumed at 19:35 (the Unknown pods from before the restart deleted, the pods restarted one at a time, the block's tidy-up, then the same series); square at 21:47. Files a c13c5c1f9d7f (seed 6), b 4c3fa25d1e58 (9), c b0a17c864c5b (10), d 80b098e07859 (13), all on commit 33eb174 with cards 74-75 uncommitted, system hash b7f1e50f0307 in all 8 files of both squares. Then Claude, read only: the report, the picker logs, the `.meta.json` files.
Result:
- **Clean:** 16 replays, 0 failed calls, every kept run finished, no stall, 15-19 clock jumps per replay.
- **Each variant ran the rules it names:** in plugin, no-overload-guard and no-parallel-spill every pick carries the priority rule's value (474-574 of 474-574 per replay, set-routing's probe included); in no-priority none; no "Priority not written" in any picker log. no-overload-guard has no `spill` or `remap` picks and no-parallel-spill no `parallel-*` picks.
- **Total run time (s), file by file in run order:**

  | file | 1st | 2nd | 3rd | 4th |
  |---|---|---|---|---|
  | a | plugin 1,042.0 | no-overload-guard 948.4 | no-priority 1,043.7 | no-parallel-spill 942.2 |
  | b | no-overload-guard 850.1 | no-parallel-spill 867.8 | plugin 831.7 | no-priority 961.9 |
  | c | no-parallel-spill 995.2 | no-priority 1,130.8 | no-overload-guard 948.3 | plugin 954.4 |
  | d | no-priority 869.8 | plugin 738.7 | no-parallel-spill 743.1 | no-overload-guard 787.6 |

- **The verdict (`make square-compare SERIES=p5-1c`, `p5-1c-square.csv`; a positive gap is faster than the plugin):**
  - no-overload-guard: +9.0%, -2.2%, +0.6%, -6.6%; mean +0.2%, spread 15.6%: no difference shown.
  - no-priority: -0.2%, -15.7%, -18.5%, -17.7%; mean -13.0%, spread 18.3%: no difference shown.
  - no-parallel-spill: +9.6%, -4.3%, -4.3%, -0.6%; mean +0.1%, spread 13.9%: no difference shown.
  - By position, each total over its file's mean: 1st 1.028, 2nd 1.002, 3rd 0.971, 4th 0.999.
- **Where no-priority loses, it is first tokens:** its first-token total against the plugin's +2.2% in a, +30.7% in b, +41.0% in c, +32.6% in d; generation -7% to +8%. Hit rate 0.577-0.606 against the plugin's 0.626-0.655.
- **The plugin in both sittings (decision 5, reported, not judged):** P5.1b against P5.1c, same seeds, same variant: a 1,049.7 against 1,042.0 s (-0.7%), b 825.8 against 831.7 (+0.7%), c 932.2 against 954.4 (+2.4%), d 824.3 against 738.7 (-10.4%). Between sittings the host moved one file by 10%.
- **Waiting after the bursts, the plugin's replay:** more than 1 call waiting on a pod after every burst but d's at 480 s (1 and 0) and c's at 600 s (0 and 0, the one run seed 10 starts there): those two are their files' limit.
- **Per variant** (total run time; late starts; most waiting per pod within 60 s after the bursts at 120/240/360/480/600 s; picks by reason):
  - a plugin: 1,042.0 s; 0 late; 4/3, 5/4, 3/2, 2/2; first 46, pinned 149, spill 85, remap 3, parallel-stay 225, parallel-spill 21.
  - a no-overload-guard: 948.4 s; 3 late, 0.2 s; 5/2, 5/5, 2/4, 2/3; first 46, pinned 167, parallel-stay 245, parallel-spill 71.
  - a no-priority: 1,043.7 s; 5 late, 2.2 s; 5/3, 5/5, 3/3, 1/2; first 46, pinned 136, spill 93, remap 1, parallel-stay 227, parallel-spill 26.
  - a no-parallel-spill: 942.2 s; 5 late, 0.6 s; 3/5, 3/5, 4/6, 3/2; first 46, pinned 378, spill 101, remap 4.
  - b no-overload-guard: 850.1 s; 0 late; 5/5, 3/0, 4/4, 0/0; first 45, pinned 136, parallel-stay 198, parallel-spill 62.
  - b no-parallel-spill: 867.8 s; 19 late, 13.0 s, at most 3,041 ms; 4/4, 2/2, 5/3, 1/0; first 45, pinned 341, spill 53, remap 2.
  - b plugin: 831.7 s; 11 late, 2.1 s; 5/4, 1/2, 5/4, 2/0; first 45, pinned 118, spill 54, remap 2, parallel-stay 196, parallel-spill 26.
  - b no-priority: 961.9 s; 10 late, 2.4 s; 5/6, 0/3, 5/5, 2/0; first 45, pinned 122, spill 27, remap 4, parallel-stay 216, parallel-spill 27.
  - c no-parallel-spill: 995.2 s; 12 late, 1.1 s; 4/5, 1/2, 7/5, 4/4, 0/0; first 47, pinned 279, spill 129, remap 3.
  - c no-priority: 1,130.8 s; 1 late, 0.1 s; 3/8, 3/6, 6/4, 4/4, 0/0; first 47, pinned 100, spill 79, remap 1, parallel-stay 201, parallel-spill 30.
  - c no-overload-guard: 948.3 s; 4 late, 0.5 s; 4/5, 2/2, 5/3, 4/5, 0/0; first 47, pinned 125, parallel-stay 208, parallel-spill 78.
  - c plugin: 954.4 s; 0 late; 5/5, 4/1, 5/3, 3/3, 0/0; first 47, pinned 83, spill 108, remap 2, parallel-stay 186, parallel-spill 32.
  - d no-priority: 869.8 s; 0 late; 3/5, 3/5, 4/4, 0/0; first 46, pinned 91, spill 53, remap 3, parallel-stay 216, parallel-spill 27.
  - d plugin: 738.7 s; 0 late; 4/3, 2/3, 4/5, 1/0; first 46, pinned 86, spill 96, parallel-stay 185, parallel-spill 23.
  - d no-parallel-spill: 743.1 s; 4 late, 0.4 s; 6/2, 2/4, 4/4, 2/0; first 46, pinned 326, spill 64.
  - d no-overload-guard: 787.6 s; 3 late, 0.6 s; 3/3, 4/4, 6/4, 0/3; first 46, pinned 110, parallel-stay 203, parallel-spill 77.
Notes:
- **What it shows:** by the verdict fixed before the runs, no rule shows that it helps. Priority comes closest: without it the runs were 16-19% slower in files b, c and d, through first tokens, and equal in file a (-0.2%), where the plugin ran first in both squares. The overload guard and parallel spill change the picks (the guard off: 76-88 of 390-483 later steps moved, against 100-155) and not the total run time: their gaps change sign from file to file around a mean of 0.1-0.2%.
- **File b's first try stopped at its start at 15:25**, with no message but make's `Error 1` right after "series: running p5-1c-b.yaml". The tidy-up found nothing to move, and the second try ran b clean. The journal shows a pod created at 15:23:38 and removed 36 s later, and no error; cause not found, as for file a's first start in P5.1b.
- **The break:** at the restart file c had no-parallel-spill, no-priority and no-overload-guard finished and the plugin at run 24 of 50. The tidy-up moved them to `experiments/results/p5-1c-failed-1935/`, kept, and file c ran again whole after the restart. After the restart the cluster had started both vLLM pods at once, beside the two dead ones from before, now Unknown. The block deleted the dead pods and restarted the pods one at a time before the series.
- **File d's Windows GPU memory log is empty:** typeperf ended early with exit 1 (its `.meta.json` has `windows_gpu_log_ended_early_with: 1`), after WSL's `UtilAcceptVsock: accept4 failed 110` during file c. The NVIDIA GPU log is whole. In the other 7 files of both squares Windows' shared GPU memory stayed at 107-167 MiB, so no spill.

### 2026-11-25 · P5.1b · green (the headline square: session-affinity faster than default, round-robin slower, the plugin no difference shown)
Command: Claude: card 74, tests first (`experiments/tests/test_p5_squares.py`), files p5-1b-a to p5-1b-d and `experiments/series/p5-1b.yaml` (reference `default`) · the user, laptop idle, Windows' AC standby off, `LightingService` stopped as admin (P4.13d). Sitting 1, file a, pods started together: a stall on the first try (P4.13d), then clean (2026-11-24, hash d40484c4d1af). File b's first try, 2026-11-25: the plugin's pods froze. The user then decided that every variant of both squares starts one pod at a time (`start: one_at_a_time`, `replicas: 2`) and that files a-d run again. File a's first try under it stopped in its start at 09:00 (`p5-1b-a-failed-start-1/`, 2 GPU logs). Claude ran the start's steps by hand and all of them passed (check_ready 21.6 s, scale to 1 24.7 s, restart 137 s, scale to 2 151.8 s). Then one block for both squares, with a tidy-up and up to 3 tries per series: `make experiment-series NAME=p5-1b` from about 10:00 local, file a done 11:05, b 12:07, c 13:17, d 14:20. Files a 512039c434a9 (seed 6), b 7a8cf978ba57 (9), c 450d56b98774 (10), d c5b5b63e187d (13), on commit 33eb174 with cards 74-75 uncommitted, system hash b7f1e50f0307. Then Claude, read only: the report, the picker logs, the `.meta.json` files.
Result:
- **Clean:** 16 replays, 0 failed calls, every kept run finished, no stall, no failed try, 15-19 clock jumps per replay.
- **Sitting 1's rule held in every file:** every pick of the plugin carries the priority rule's value (574, 475, 495 and 474 of as many), and no "Priority not written".
- **Total run time (s), file by file in run order:**

  | file | 1st | 2nd | 3rd | 4th |
  |---|---|---|---|---|
  | a | plugin 1,049.7 | default 1,026.0 | session-affinity 871.0 | round-robin 1,278.4 |
  | b | default 998.2 | round-robin 1,226.4 | plugin 825.8 | session-affinity 864.4 |
  | c | round-robin 1,249.5 | session-affinity 934.9 | default 1,117.5 | plugin 932.2 |
  | d | session-affinity 757.7 | plugin 824.3 | round-robin 1,018.0 | default 837.0 |

- **The verdict (`make square-compare SERIES=p5-1b`, `p5-1b-square.csv`; a positive gap is faster than default):**
  - plugin: -2.3%, +17.3%, +16.6%, +1.5%; mean +8.3%, spread 19.6%: no difference shown.
  - session-affinity: +15.1%, +13.4%, +16.3%, +9.5%; mean +13.6%, spread 6.9%: **faster**.
  - round-robin: -24.6%, -22.9%, -11.8%, -21.6%; mean -20.2%, spread 12.8%: **slower**.
  - By position, each total over its file's mean: 1st 1.019, 2nd 1.017, 3rd 0.977, 4th 0.987.
- **Hit rate and moved later steps:** session-affinity 0.632-0.706, 0 moved in every file; plugin 0.633-0.646, 114-155 moved; default 0.586-0.617, 165-174; round-robin 0.438-0.510, 159-195.
- **First tokens:** the plugin's first-token total against default's -2.0% in a, -28.3% in b, -27.9% in c, -10.3% in d, lower in all four. Generation +4.6% in a, +2.8% in b, +1.8% in c, +2.3% in d (higher in all four).
- **The plugin against session-affinity (not a verdict of the card, reported):** session-affinity faster by 17.0% in a and 8.1% in d, the plugin by 4.5% in b, equal in c (0.3%).
- **Waiting after the bursts, default's replay (decision 3):** more than 1 call waiting on a pod after every burst but d's at 480 s (0 and 0) and c's at 600 s (0 and 0, the one run seed 10 starts there): those two are their files' limit.
- **Per variant** (total run time; late starts; most waiting per pod within 60 s after the bursts at 120/240/360/480/600 s; the plugin's picks by reason):
  - a plugin: 1,049.7 s; 3 late, 0.4 s; 6/6, 5/6, 2/4, 2/1; first 46, pinned 126, spill 91, remap 2, parallel-stay 230, parallel-spill 34.
  - a default: 1,026.0 s; 4 late, 0.7 s; 4/6, 6/5, 4/2, 4/2.
  - a session-affinity: 871.0 s; 4 late, 0.4 s; 0/5, 1/8, 6/2, 4/0.
  - a round-robin: 1,278.4 s; 5 late, 1.0 s; 6/6, 5/6, 5/5, 4/3.
  - b default: 998.2 s; 3 late, 0.2 s; 6/6, 2/1, 6/7, 2/0.
  - b round-robin: 1,226.4 s; 14 late, 3.3 s; 5/6, 2/1, 7/7, 0/2.
  - b plugin: 825.8 s; 1 late, 0.1 s; 4/4, 0/1, 4/5, 0/0; first 45, pinned 111, spill 58, remap 1, parallel-stay 190, parallel-spill 36.
  - b session-affinity: 864.4 s; 18 late, 14.0 s, at most 1,452 ms; 5/4, 2/0, 11/2, 2/0.
  - c round-robin: 1,249.5 s; 2 late, 0.1 s; 5/6, 5/4, 6/6, 5/5, 0/0.
  - c session-affinity: 934.9 s; 2 late, 0.1 s; 8/5, 2/4, 7/3, 3/3, 0/0.
  - c default: 1,117.5 s; 9 late, 1.4 s; 6/5, 2/4, 5/6, 8/3, 0/0.
  - c plugin: 932.2 s; 1 late, 0.1 s; 8/2, 3/4, 4/7, 3/4, 0/0; first 47, pinned 93, spill 76, parallel-stay 223, parallel-spill 19.
  - d session-affinity: 757.7 s; 18 late, 7.2 s, at most 2,338 ms; 0/10, 0/7, 7/0, 0/0.
  - d plugin: 824.3 s; 21 late, 2.2 s; 5/4, 3/6, 5/5, 1/2; first 46, pinned 90, spill 64, remap 2, parallel-stay 217, parallel-spill 17.
  - d round-robin: 1,018.0 s; 4 late, 0.3 s; 6/7, 4/3, 3/6, 0/1.
  - d default: 837.0 s; 6 late, 0.8 s; 5/5, 5/5, 3/6, 0/0.
Notes:
- **What it shows:** keeping a run on one pod beats the default picker on these real pods, in every file and by more than the files' spread. Upstream's filter, which never moves a run, did it. The plugin, which keeps runs too but moves 114-155 later steps on the guard and the spills, was faster than default in b and c by 17% and not in a and d, so its gap does not clear the spread. Its first tokens were lower than default's in all four files, and its generation was higher in all four. Round-robin, which spreads every call, is slower in every file.
- **File a's plugin results also hold two pod logs from 2026-11-24 20:29** (`-plugin-vllm-vllm-757cc948b8-*`): pods from before a restart, still listed when the variant saved its logs. They are not this replay's pods; the replay's are `6c68654877-*`.
- **The tries before the square are kept:** `p5-1b-a-stalled-1/` and `p5-1b-a-together/` (P4.13d), `p5-1b-b-stalled-1/` (hash 5e045b7ac386: file b's first try, default and round-robin clean, then the plugin's two pods, started together, froze after JIT warm-up in CUDA graph capture and turned Ready only after the 15 min the experiment waits), `p5-1b-a-failed-start-1/`. The together run of file a (hash d40484c4d1af: plugin 1,100.6 s, default 1,148.4, session-affinity 1,084.5, round-robin 1,289.6; hit rate 0.628, 0.613, 0.648, 0.455) is a different start and hash, so not in the square.
- Windows' shared GPU memory stayed at 107-120 MiB in all four files.
- **Reported, not fixed:** `make test`'s UI part fails in a new shell with `ng: node: not found`. `~/.bashrc` line 121 runs `source <(ng completion script)` before nvm is loaded in `~/.profile`. This is outside the repo.

### 2026-11-24 · P4.13d · green (ASUS's lighting add-on leaked memory on the NVIDIA GPU until the 4 GB card spilled; stopped before every sitting)
Command: during P5.1b's sitting 1, the user (laptop idle throughout) and Claude: Windows `typeperf "\GPU Process Memory(*)\Dedicated Usage"` per process and `tasklist`, against the pods' GPU log; then `LightingService` stopped as admin and the GPU watched with the cluster up; then file a of P5.1b again. The per-process logs are in `~` (`p5-1b-a-gpu-process.txt`, `p5-1b-a-tasklist-*.csv`, `p4-13d-check.txt`), outside the repo.
Result:
- **The stall it caused:** file a's first try (hash d40484c4d1af, 2026-11-24 17:26-18:28): plugin, default and session-affinity clean, the priority rule's value on 573 of 573 picks. Round-robin stalled from its first minute of load at 100% GPU and ~35 W: 19 of 69 started calls finished, and the run stopped on the stall check. Kept in `experiments/results/p5-1b-a-stalled-1/`.
- **The cause:** ASUS's AURA lighting add-on, `LM_Support.exe`, run by the `LightingService` service, holds memory on the NVIDIA GPU. Its memory grew 51 -> 145 MiB in 15 min, through pod restarts, until the 4 GB card spilled into shared memory.
- **With the service stopped:** the GPU held 3,585 MiB flat for 13 min, and file a ran clean, pods started together: all four variants 573 of 573 calls, no stall. Kept in `experiments/results/p5-1b-a-together/`.
Notes:
- The service starts with Windows. P5.1b's and P5.1c's run blocks check, through `sc.exe query LightingService` and `tasklist.exe`, that it is stopped and that `LM_Support.exe` is gone, and run nothing otherwise. That check lives in the run blocks, not in `make experiment`. A guard there would change the system hash, so it waits until after the squares and is its own commit.
- Two earlier tries of sitting 1 stopped at the start on WSL's `UtilAcceptVsock: accept4 failed 110` in the Windows GPU check, which comes with the VM under memory pressure. A restart cleared it.

### 2026-11-24 · P5.0 · green (the squares' tooling: a series from one command, the square's comparison and verdict, each file's source, late starts and waiting)
Command: Claude: card 73, tests first; `make test` (3,409 Python, Go, 22 training, 258 UI specs; 1 warning, FastAPI's TestClient deprecation in the app tests, there before) and `make lint` (every hook) · the user, one block on `feature/phase-5`, the cluster up on sim since 12:28 from a first try that came before the code: `make experiment-series NAME=p5-0-sim-check` twice. Files p5-0-sim-a (hash aa4b71ff5d10: sim, converted trace, `burst-fan-out-heavy`, seed 6, `default` then `plugin`) and p5-0-sim-b (e7f3aaddbe75: seed 9, `plugin` then `default`), replays 13:26-14:12 local. Then Claude, read only: the square CSV and both `.meta.json` files.
Result:
- **The series:** the first command ran a, then b, then printed the square's report; the second printed "finished before, skipped" for both and the same report. 4 replays, 573 calls in a's and 474 in b's, 0 failed.
- **The source:** both files ran on commit ea25ffd with card 73's code uncommitted, system hash 304772fd0be1 in both, so the comparison took them.
- **Late starts:** 0 in all four replays (P5.1a-2 on real: 40).
- **Waiting per pod within 60 s after the bursts at 120/240/360/480 s:** a default 5/8, 5/5, 3/2, 2/2; a plugin 5/4, 4/6, 0/1, 3/0; b plugin 3/3, 2/4, 8/5, 0/0; b default 4/3, 3/0, 5/6, 0/0. On sim, with 8,192 KV tokens per pod, the last bursts barely queue.
- **The plugin's picks:** a 46 first, 147 pinned, 58 spill, 263 parallel-stay, 15 parallel-spill; b 45 first, 120 pinned, 46 spill, 1 remap, 208 parallel-stay, 21 parallel-spill. The guard and the spill do act on this load.
- **The square (`p5-0-sim-check-square.csv`):** total run time a default 355.6 s, plugin 346.7 s (+2.5%); b plugin 338.6 s, default 320.9 s (-5.5%); mean -1.5%, spread 8.0%: no difference shown. By position, each total over its file's mean: 1st 1.020, 2nd 0.980.
Notes:
- **What it shows:** the tooling, not the plugin. The simulator does not model KV admission (P3.7b), and its plugin has no priority (P4.1). In both files the variant run second was the faster one, which is the drift a square balances out.
- **Clock jumps in file b:** 5 in its plugin replay and 6 in its default, 0 in file a's. The journal's "Clock change detected" lines, which P2.3 flagged as a slowed host. Not looked into; on the real squares they are in each variant's meta.
- **Each file's uncommitted list** also names the results of the files before it in the series (b's names a's 8 result files), so on a 4-file square the last file's list runs to ~30 paths. The hash leaves out experiments/, so the check is unaffected; only the report is long. Fixed after the run (the user, 2026-11-24): the report counts the files under experiments/results/ and experiments/graphs/ and names the rest; the .meta.json keeps every path. `make square-compare SERIES=p5-0-sim-check` on the committed results: b's line ends "and 8 files of results", the square CSV byte for byte the same.
- **Reported, not changed:** set-routing's probe got a 500 on its first try before both of b's replays and passed on try 2, as before.
- Seed 6 misses the seed rule by one run (9 gaia_dev of 50) and stays as the squares' first seed: it is the load P5.1a-2 checked for overload. Seeds 9, 10 and 13 have not been checked for overload on real pods. The squares' waiting lines will show it per file.

### 2026-11-24 · P5.1a-2 · green (the heavier burst overloads the compiled pods after every burst, and nothing timed out)
Command: the user, one block ending in a shutdown, on `feature/phase-5` after a reboot: `make up`, `make experiment NAME=p5-1a-heavy` (hash c80f9d4fdf07: real, converted trace, `burst-fan-out-heavy`, seed 6, one `default` variant, replay from 10:45 local), then Prometheus's `vllm:num_requests_waiting` saved before the shutdown (`~/p5-1a-heavy-waiting.json`, outside the repo; read by Claude). Card 72, P5.1a-2.
Result:
- **The rule (more than 1 call waiting on a pod within 60 s after every one of the 4 bursts): met at all 4.** The most waiting per pod after the bursts at 120/240/360/480 s: 6 and 7, 7 and 5, 5 and 7, 5 and 6; at most 7 on either pod over the replay (`burst-fan-out`: 3).
- **Clean:** 573 calls, 0 failed, 0 retried, 46 of 46 kept runs, no pod stall, 0 clock jumps, GPU logs whole, Windows' shared GPU memory 13-176 MiB. No call came near the 120 s deadline: the longest took 14.2 s, the slowest first token 10.8 s.
- **The load:** 446 of 529 kept calls over the KV limit (P5.1a: 193 of 313); first token p50 2.27 s over it against 0.28 s under; run time p50 26.42 s, p95 67.57 s, total 1,243.0 s; hit rate 0.585, 176 of 483 later steps moved; 8.8 min of replay.
- **The replayer started some calls late:** 40 of 573 calls began more than 50 ms after their planned gap (`replay.gap_tolerance_ms`), 30 of them in a fanned-out step, median 172 ms, at most 1,698 ms, 11.4 s in all, 0.9% of the total run time. P5.1a's replays had none. With no retries, a call starts right after its gap's sleep, so the replayer's event loop woke late, likely busy with the burst's streams; not measured.
Notes:
- **Decided before the run (card 72):** the rule passing means P5.1's squares run `burst-fan-out-heavy`.
- **For P5.0 (Claude's proposal, decided with card 73):** the comparison reports each variant's late-start count and sum beside its run times, so that no variant is credited with the replayer's lag.
- What it does not show: one seed, one variant; whether the plugin's rules act more on it, which the squares' picker logs will count.

### 2026-11-24 · P5.1a · green (measuring only; the overload rule met by its letter, at 2 of 4 bursts; the squares get a heavier load)
Command: the user, one block ending in a shutdown, on `feature/phase-5`: `make test` (3,327 Python, Go, 22 training, 258 UI specs, 0 failed), `make lint` (every hook passed), `make down`, `make up`, `make experiment NAME=p5-1a-spike` (hash e9337329fa9e: real, converted trace, `burst-fan-out`, seed 6; `default` 04:15, `default-again` 04:27, `session-affinity` 04:39 local), then Prometheus's `vllm:num_requests_waiting` for the whole run saved before the shutdown (`~/p5-1a-spike-waiting.json`, outside the repo; read by Claude). Card 72.
Result:
- **Every replay clean:** 357 calls, 0 failed, 26 of 26 kept runs, no pod stall, 0 clock jumps; GPU logs whole; Windows' shared GPU memory 2-165 MiB.
- **1, overload (P3.7's rule: more than 1 call waiting on a pod within 60 s after at least 2 of the 4 bursts): met in both default runs, at 2 of 4.** The most waiting per pod after the bursts at 120/240/360/480 s:
  | variant | 120 s | 240 s | 360 s | 480 s |
  |---|---|---|---|---|
  | default | 3, 1 | 1, 1 | 2, 1 | 0, 0 |
  | default-again | 3, 2 | 1, 1 | 2, 2 | 0, 0 |
  | session-affinity | 0, 2 | 0, 2 | 2, 0 | 0, 0 |
  On eager pods the same load reached 5, 10, 12 and 11 (P3.7's spike). The last burst holds 3 runs, the trace's 28th to 30th. Readings are 5 s scrapes, so a shorter wait between two is not seen.
- **2, noise:** total run time `default` 308.3 s, `default-again` 272.5 s, **-11.6%** on the same picker and load; the second faster in 19 of 26 paired runs (median -0.91 s). Run time p50 11.69 against 7.74 s, p95 25.61 against 22.42 s.
- **3, upstream's filter:** it loaded (the picker started with the Alpha flag and the config) and held every run: 0 of 287 later steps moved (default 89 and 130), hit rate 0.851 (default 0.788 and 0.766), 54 of 287 stayed steps short of their previous prompt in cache. Total run time 252.2 s, 13.1% under the two defaults' mean, inside their own 11.6% spread.
- **4, budget:** each replay 8.2 min, 11.7 min from one variant's start to the next, the whole experiment 38 min. A four-variant square file is about 47 min, a square about 3.1 h, plus `make down`/`make up`.
Notes:
- **The host sped up through the run:** generation 26.1, 23.4 and 16.6 ms per token in the variants' order, warm-up first tokens 249, 209 and 199 ms. So the filter's -13% cannot be told from its position; Gate 2 saw the variant run second generate faster too. The squares' balanced positions are for this.
- **Compiled pods changed the load:** run times are about 25 times shorter than on eager pods (P3.7's run completion p50 ~280 s), and 193 of 313 calls are still over the KV limit, but queues stay short. The overload guard acts only past `routing.overload_queue_threshold` (1) waiting for `overload_sustained_seconds`, so at this load it and the parallel spill would barely fire, and P5.1c would ablate rules that did not act.
- **Decided after the result (the user, 2026-11-24):** P5.1's squares run a heavier burst, a new pattern beside `burst-fan-out` with 10 runs per burst instead of 5. One default replay checks it first against a stricter rule fixed before it: more than 1 call waiting on a pod within 60 s after every burst.
- What it does not show: one seed, one load, the variants in one order; whether the filter is faster.

### 2026-11-24 · Gate 4 · green with stated limits (feature freeze: every Phase 4 row built and working end to end)
Command: the user, on `bf79164`: `make test`, `make lint`, `make up`, `make smoke`. The rows are read from the Phase 4 entries below.
Result:
- **`make test`:** 3,323 Python tests, Go `gateway/...`, 22 training tests and 258 UI specs, 0 failed. **`make lint`:** every hook passed.
- **`make smoke`, on real with adapter `e03c0981507c`:** every layer ok.
  - Pods: vllm 2/2, gateway, picker, redis, agent and app.
  - A chat run through the app (`run-14603b4042c8`, "What is 7 times 8?") ended done in 5 s: "7 times 8 is 56". It took 3 steps, step 1's pick included.
  - The gateway logged the run's 3 steps, and the picker made 3 picks. Redis held status done at step 3, and Prometheus had samples from both vLLM pods.
- **Every Phase 4 row works, with the evidence its own entry gives:**

| Row | What works | Evidence |
|---|---|---|
| P4.1 | priority by the run's share of steps left, with aging | `make priority-check`, real: with priority on, a last step went ahead of all six waiting first steps; off, of none |
| P4.2 | warm-up routing to new pods | sim burst: 14 of 14 first calls to a new pod while one was new (off: 8 of 14) |
| P4.3 | drain on scale-down | real 2 -> 1: 0 interrupted runs with it, 2 without |
| P4.4 | failover: calls sent again, runs resumed from Redis | sim kill: 30 of 30 runs with it, 27 without; real: 5 live runs through a vLLM kill and 5 through an agent kill |
| P4.5 | the autoscalers at real 1↔2 | the same ranking as on the simulator: remaining work rose at 85.0 s against the queue's 95.0 s, losing 1 run against 10 |
| P4.6 | demo buttons Start and Kill, `retry N` and `resumed` tags | 20 of 20 runs through two kills; a chat step read `retry 1` on the other pod |
| P4.7 | the 3 demo scenarios through the chat | csv 8/10, contracts 10/10, support 10/10; step 1 right in 30/30 |
| P4.8, P4.8b | routing step (D13) and chat history in a token budget | real held-out 168/168 in both modes, go/no-go 10/10; demo's chat showed `Scenario · csv`; the demo trace recorded again with the pick |
| P4.9-P4.12 | cache pressure measured, exported, shown and scaled on | first-token median 0.4 s under 0.75 up to 23.1 s at 3 and over; `make context-check` 267 of 267 scrapes; the panel matched Grafana; KEDA on context tokens: target passed at 60 s, scaled at 100 s, second pod Ready at 265 s |
| P4.13-P4.13c | CUDA graphs in real, real-plain and demo | real 12.4-12.5 ms per token (eager 200.9); the 2-pod stall not reproduced in three replays |

- **Stated limits, for chapter 6 and Phase 5:**
  - P4.7: csv 8/10. `two-step` was wrong in both seeds, with the right product and the wrong revenue. It is the untrained 1.7B's miss, the same as in demo's go/no-go since P4.13b (the user, 2026-11-24: logged, no new task).
  - P4.13b-c: the simulator's timings miss real's. At 2 pods they miss by 17-68% and only the hit rate is within; at 1 pod, run completion p50 misses by 19.8% and TTFT p50 by 16.9%. So simulated p95 figures stay labelled optimistic (Gate 2). P4.13b's 2-pod stall has no known cause and was not seen again.
  - P4.2: with warm-up on, run completion p50 was worse (56.6 s against 41.8 s), and a burst's 5 runs went whole to one new pod. Not run on real pods.
  - P4.12: the second pod was Ready 15 s after the second burst, so 10 of 26 kept runs failed at the deadline. P4.5: run time p50 does not separate the four autoscalers, and the queue idled most although it scaled last (cause not found).
  - P4.2-P4.5 and P4.12 ran one seed each. Phase 5 repeats the comparisons.
Notes:
- PLAN.md dated the freeze Sun 22.11. It closes on 24.11 because Phase 4 had no slip order (the user, 2026-11-19: build every row), and P4.13-P4.13c and P4.8b were added within it. Phase 5's 23-29.11 starts two days late.
- From here on, only bug fixes.

### 2026-11-24 · P4.7 · red on csv (csv 8/10, contracts 10/10, support 10/10; logged as a limit of the untrained 1.7B)
Command: Claude: card 71, tests first (`experiments/tests/test_task_suite.py`, 12 tests) · the user, one unattended block after P4.8b's checks: `make down`, `make up PROFILE=demo`, `make task-suite` (suite hash b963193f1d3a, agent `c5cf306f32ee`)
Result (`task-suite-b963193f1d3a-c5cf306f32ee.csv`), 5 questions x 2 seeds per scenario, one message in a new chat each, through the app backend:

| Scenario | Right | Step 1 picked | Calls per run | Duration |
|---|---|---|---|---|
| csv | **8/10** | csv 10 | 4-6 | 2.1-5.2 s |
| contracts | 10/10 | contracts 10 | 3 | 2.1-3.1 s |
| support | 10/10 | support 10 | 4-6 | 3.1-7.1 s |

- No-go on csv, below the 9/10 bar. Every pick was right, and no run made an invalid call. The 30 runs took 1.7 min.
- **Both misses are `two-step`** (seeds 1 and 2): "Widget sold the most units ... (617) ... total revenue ... 2224.0", against 15,116.5. The product and its units are right and the revenue is not. This is the question demo also got wrong in P4.8's and P4.13b's go/no-go.
- The scorer passed two loose answers. "What is the status of order 1043?" (seed 2) got a whole reply draft, and "status of order 1041" (seed 1) added the shipping policy. Both hold the status. The untrained 1.7B makes more calls than the 0.6B with its adapter: on csv, 4-6 against the 3 real's go/no-go runs make.
Notes:
- Decision (the user, 2026-11-24): the csv result is logged as a limit, with no new task. It goes into Gate 4 as a stated limit. (Offered: a task to fix `two-step`, or training demo's adapter too.)
- It ran in the second of two unattended blocks. The first stopped at `make up PROFILE=demo`'s sudo prompt, so the second block renewed sudo in the background.

### 2026-11-24 · P4.8b · green (adapter `e03c0981507c`: held-out 168/168 in both modes, real go/no-go 10/10; the demo trace recorded again with the routing step)
Command: the user, overnight: `make down`, `make finetune-data` (data b631851a43e6), `make finetune` (run bfba5b59087c) · Claude: `config/real.yaml`'s `model.lora` to the new adapter (sha256 checked against the file) · the user, one unattended block, run twice (the first stopped at the second `make up`'s sudo prompt): `make up`, `make heldout BASELINE=experiments/results/finetune-heldout-091b52c4a457-323935f068c4-5554fcf81b09.csv`, `make go-no-go EXPERIMENT=experiments/real-go-no-go.yaml`, `make record EXPERIMENT=experiments/record-demo.yaml` (run only if both modes reached 9/10; the second block's refused the trace the first wrote) · Claude: the trace read with `load_trace`, the profiles and tests changed, `uv run --locked pytest` (3,321 passed; P4.13c's `test_kv_capacity[validate-sim-2pods.yaml]` failed, below), ruff and mypy on the working tree
Result:
- **Training:** 7,400 examples (5.17 M tokens, longest 1,549), 926 steps in 223 min. Loss went from 1.491 to 5.5e-05, and torch reserved at most 1,816 MiB.
- **Held-out** (`finetune-heldout-b631851a43e6-c5cf306f32ee-e03c0981507c.csv`): **168/168 in both modes**, 0 invalid calls, 13.1 min of run time (P2.1b's took 86, before CUDA graphs). Against P2.1b's adapter: `clause-text` went 13/14 to 14/14 in each mode (1 fixed, 0 broken, McNemar p = 1). Off-topic was 14/14: these runs now end at step 1's `out_of_scope` pick.
- **Real go/no-go** (`real-go-no-go-dde11d9c1871-c5cf306f32ee-e03c0981507c.csv`): **10/10 in each mode**, 0 invalid calls, 2.0-3.0 s per run. `agent.tool_choice` stays `auto`.
- **The new trace** (`record-demo-e1044feb534c-c5cf306f32ee-e03c0981507c.jsonl`): 34 runs, 112 calls, about 2-3 min (P2.2b's took 13.5). Every step 1 has a 2-3-token reply (the pick), and every run has one call more than in P2.2b's recording:

| Type | P2.2b's calls per run | P4.8b's | `expected_steps_by_type` |
|---|---|---|---|
| csv | 2 x8, 3 x2 | 3 x8, 4 x2 | 2 -> 3 |
| contracts | 2 x4, 3 x4 | 3 x4, 4 x4 | 3 -> 4 |
| support | 2 x4, 3 x4 | 3 x4, 4 x4 | 3 -> 4 |
| arithmetic | 2 x8 | 3 x8 | 2 -> 3 |

- **History budget:** the new trace's longest call is a support run's step 4, 1,075 prompt and 142 reply tokens (1,217, against P2.2b's 1,419). 4,096 - 1,217 leaves 2,879, so `history_budget_tokens` stays 2,600.
Notes:
- Decisions (the user, 2026-11-24, card 70):
  - The profiles' table comes from the new trace alone. `test_expected_steps` now counts only the recorded demo trace a profile replays (`app.demo_controls.trace`). P2.2b's stays for `baseline-check`, `drain-real` and `convert-apb`. Counted together, they gave contracts and support 3.
  - `test_convert` checks the converted trace's tokenizer (base model and revision) and that its adapter name has the `thesis-<12 hex>` form. Its meta names `5554fcf81b09`, the adapter served while it was converted; a LoRA adapter leaves the tokenizer as it is. (Offered: converting it again, under the same name as the trace the P3 and P4 replays ran on.)
- `demo_controls.trace` names the new trace in every profile, so the demo runner replays runs with the routing step. A trace's step 1 carries `expected_steps_default` (2), and later steps carry the scenario's value as it was at recording time.
- Fixed for P4.8: `record.py`'s `Task` comment said the runtime has no scenario; `loadgen/tests/test_record.py` still imported `offered_tools` (a separate commit).
- `make lint` with unstaged changes lints the staged copies (pre-commit stashes the rest). Its mypy cache then reported `offered_tools` on the fixed file, until `.mypy_cache` was deleted.
- Left by P4.13c and fixed after P4.8b's commit (the user, 2026-11-24): `test_kv_capacity` lists `validate-sim-2pods.yaml` with the files counted against a real pod's cache, as `validate-sim.yaml`, whose 4,384 it takes; a comment line in `experiment.py` wrapped; `test_experiment.py:3417` formatted.

### 2026-11-23 · P4.8 · green on demo (routing step and chat history work; real's current adapter picks out_of_scope until P4.8b retrains it)
Command: Claude: card 69, tests first (`agent/tests/test_scenarios.py`, `test_history.py`, loop, app and store tests, `app/tests/test_chats.py`, `experiments/tests/`); `uv run --locked pytest` (3,307 passed, P4.13c's `test_kv_capacity[validate-sim-2pods.yaml]` deselected, below); after the chat fixes, `uv run --locked pytest agent app experiments` (1,300 passed) and the UI's `run-view.spec.ts` (47 passed) · the user: `make up PROFILE=demo`, `make go-no-go`; `make up`, a chat on real through `make app-forward` and `make ui PROFILE=real`; again on demo · Claude, on the real pods' Service: one pick call per question and seed with `structured_outputs.choice`, 10 questions x 2 seeds, adapter and base model, a script in the session's scratchpad
Result:
- **Demo go/no-go** (`demo-go-no-go-832673627066-10ff2bb380fa.csv`): 8/10 in each mode, 0 invalid calls. The same four `two-step` rows failed as in P4.13b's run (`...-e988b1e54a57.csv`), with the same answers word for word. Every run took one more step. So the 1.7B picked `csv` in all 20 runs, and steps 2..n sent the prompts they sent before P4.8. P4.8's demo bar is P4.13b's result, not 9/10 (the user, 2026-11-23): demo was at 8/10 before P4.8.
- **Chat on demo**, a CSV attached, two messages: step 1 read `Scenario · csv` in both runs. The second run's steps were its own, numbered 1-4. Step 1's cached share was 0% in the first run and 59% in the second: the second turn's prompt starts with the first's.
- **The pick on real:** vLLM v0.31.0 takes `structured_outputs.choice` with the LoRA adapter, but the current adapter picks wrong.

| Model | Scenario prompt | Right picks |
|---|---|---|
| 0.6B + adapter `5554fcf81b09` | as in `config/` | 4/20 |
| 0.6B + adapter | + "Reply with the scenario's name only." | 14/20 |
| 0.6B base | as in `config/` | 16/20 |
| 0.6B base | + the line | 14/20 |

Asked freely, the adapter answers in a sentence ("The last question ... belongs to the attached CSV files"), so the forced first token lands on `out`. Kept as it is (the user, 2026-11-23). P4.8b's retrain teaches the bare word, and real's chat answers out of scope until then.
Notes:
- Decisions (the user, card 69): one card; `arithmetic` joins D13's list; the run's files narrow the list, `out_of_scope` always on it; the history cut is replayed from the first turn on every run, so it only moves with a drop; the real adapter is retrained, moved to P4.8b with the re-record so it runs overnight; after the chat on real, an orders CSV allows `csv` too and the step view shows step 1 as `Scenario`.
- Found in the user's chat on real and fixed: the saved messages start with the history, and the step view showed its answers as steps, each later question as a step's error, with the badges on the wrong cards. `RunRecord.history_messages` now tells the step view how many to skip.
- Changed while coding: a pick outside the list fails the run at once (only a server that ignores structured outputs can send one). History turns are `{question, answer}` pairs. The history share is training-only, so P4.8b's held-out still pairs with P2.1b's. Each call's prompt is counted with `/tokenize` before it is sent, so P4.10's one-call lag is gone. `history_budget_tokens` is 2,600: 4,096 less the demo trace's longest call, 1,419.
- Answers on demo are the untrained 1.7B's, with odd tool choices ("row with highest avg value" became the mean revenue per value of `units`), for P4.7 to measure.
- Found, not fixed (P4.13c's commit, rule 1): `test_kv_capacity` fails on `experiments/validate-sim-2pods.yaml`, which has no top-level `profile`; `make lint` fails on `loadgen/load_generator/experiment.py:189` (line length) and `loadgen/tests/test_experiment.py:3417` (format). `loadgen/load_generator/record.py`'s `Task` still says the runtime has no scenario until P4.8, for P4.8b.

### 2026-11-23 · P4.13c · green (P4.13b's 2-pod stall not reproduced in three replays; the 2-pod pair still misses the simulator's tolerance, as the 1-pod pair does)
Command: Claude: card 68, tests first (`loadgen/tests/test_experiment.py`): the Windows GPU log (`typeperf.exe` beside nvidia-smi on every real run) and a variant's `start` (`together`, `one_at_a_time`) · the user: `make test`, `make lint`, `make down`, `make up`, `make experiment NAME=two-pod-stall` (hash 959ccdc9db3d); `make test`, `make lint`, `make experiment NAME=validate-sim-2pods` (hash 05f6428bd00c, stopped at sim-2pods' run 29 of 40) · Claude: the 2-pod verdict scored with the runner's functions:
`PYTHONPATH=agent:loadgen uv run --locked python -c` with `call_rows(...)` on `validate-sim-2pods-05f6428bd00c-real-2pods.jsonl` (`start_times(pattern, seed)`, KV 4384, 5 runs discarded), then `metrics(variant_rows(rows)["real-2pods"], summarise(rows)["real-2pods"])` against the `sim` column of `sim/validation-f27264e942ba.csv`'s real-2pods rows, with `relative_error`
Result:
- **The stall did not come back.** Three 2-pod real replays of validate-sim's load ran normally: 35 of 35 runs and 0 failed calls in each. P4.13b's stalled real-2pods had a 79.1 s run completion p50 and 2 failed calls.

| Replay | Pods started | Per token | Run completion p50 |
|---|---|---|---|
| two-pod-stall `together` | at once, as P4.13b | 12.5 ms | 4.93 s |
| two-pod-stall `one-at-a-time` | second beside a Ready first | 12.4 ms | 4.21 s |
| validate-sim-2pods `real-2pods` | at once | 12.5 ms | 4.87 s |

- **Windows' memory:** shared usage on the NVIDIA adapter stayed at 158-217 MiB in every replay, about what it reads with the pods idle. Dedicated usage peaked at 3,910 MiB. Nothing spilled into system memory.
- **Graph capture:** pods started at once logged `took 1.73 GiB` again (5 s and 12 s captures, against P4.13b's 27-28 s) and then ran normally. The reading comes with a simultaneous start, not with the stall.
- **The 2-pod verdict, P2.9's 15% rule**, today's real-2pods against P4.13b's sim-2pods:

| Metric | real 2 pods | sim 2 pods | error | (1 pod, P4.13b) |
|---|---|---|---|---|
| TTFT p50 | 171 ms | 141 | 17.5% miss | 16.9% miss |
| TTFT p95 | 836 ms | 290 | 65.3% miss | 56.9% miss |
| call duration p50 | 391 ms | 308 | 21.2% miss | 13.3% within |
| call duration p95 | 3,114 ms | 1,009 | 67.6% miss | 27.0% miss |
| run completion p50 | 4,868 ms | 3,386 | 30.4% miss | 19.8% miss |
| run completion p95 | 19,958 ms | 8,403 | 57.9% miss | 24.8% miss |
| hit rate | 0.855 | 0.894 | 4.5% within | 4.3% within |

Notes:
- **Why P4.13b's sim-2pods stands in:** `config/sim.yaml` is unchanged since (sha256 67bd84e8…), and the simulator has no randomness. The stopped sim-2pods' 249 calls (`validate-sim-2pods-05f6428bd00c-sim-2pods.jsonl.partial`) matched P4.13b's call by call: 0.7% median difference on TTFT, 0.4% on duration, 3% at p95. A full rerun (about 1 h 45 min) was declined by the user, as it could not change the verdict.
- **The 2-pod pair is now the 1-pod pair's kind of miss:** the simulator is faster than real, most of all in the tails, and somewhat more at 2 pods. That fits `sim/calibration.md`'s stated limit: two real pods share one GPU, simulated pods do not. It replaces P4.13b's 72-99% misses, which were the stall.
- **Cause unknown.** Neither start order nor a memory spill showed. P4.13b's stall began about 5 minutes into its replay (10:27, after normal first calls) at 100% GPU and 35 W. It may have been the host's state, as with P3.7's pod stalls, but that is not shown. A variant's `start` and the Windows log stay, so a stall on a later real run is caught with Windows' memory beside it.
- **Finding, not fixed:** a hard Ctrl-C (pressed three times) ended the runner before `stop_windows_gpu_log`, so the stopped run's Windows log kept typeperf's CRLF line ends and the computer's name. Claude applied `windows_gpu_csv` to it before commit. It has no meta.json, as a stopped run has none.

### 2026-11-23 · P4.13b · red at 2 pods (graphs adopted; answers unchanged; simulator remapped; at 1 pod close, at 2 pods real compiled pods stalled when both were busy)
Command: Claude: profiles, tests first (`infra/checks/test_cuda_graphs_chart.py`, `infra/checks/test_compile_cache_chart.py`, `sim/tests/test_calibrate.py`) · the user, 2026-11-22/23: `make up`, `make smoke`, `make go-no-go EXPERIMENT=experiments/real-go-no-go.yaml`; the CPU run (card 67); `make up PROFILE=demo`, `make go-no-go`; `make up`, `make calibrate` (hash 050859dea9d9, three reruns, below); the cold starts again with the compile cache; `make test`, `make lint`, `make experiment NAME=validate-sim` (hash f27264e942ba, 07:50-10:44 UTC)
Result:
- **Adopted:** real, real-plain and demo run `cuda_graphs.mode: compiled` at capture sizes `[1, 2, 4, 8]`, with `model.compile_cache: true`. Every start fitted at 4 sizes, so the card's fallback to `[1, 2]` was not needed.
- **Answers:** real 10/10 in both modes (`real-go-no-go-dde11d9c1871-e988b1e54a57-5554fcf81b09.csv`). Demo 8/10 in both (`demo-go-no-go-832673627066-e988b1e54a57.csv`), the same answers and the same four two-step misses as demo's last eager run (2026-11-01, a go at 8/10). Demo kept compiled by the user's decision (card 67).
- **CPU:** `pod.cpu_request: 374m` in real, real-plain and demo (P3.10's eager pod: 1174m). It is the median of 31 `kubectl top` samples over a 1-pod burst at seed 6 (`p4-13b-cpu-top-1pod.txt`, `replays/p4-13b-cpu-burst-1pod.jsonl`): idle ~142m, busy 224-1219m.
- **Calibration** (`sim/calibration-050859dea9d9-*`, `sim/cold-start-050859dea9d9-*`): lora 1 pod, per-token p50 12.1 ms at concurrency 1 (10.9-13.3 over the 12 cells; the eager table P2.8c: 154.2). 13.0 at 2, 1.12× at 4, 1.20× at 8. Two pods busy: 31 ms median, with stalled cells up to 24 s TTFT p50. P2.8b's mapping, unchanged, gave `config/sim.yaml`: `prefill_overhead` 127ms, `prefill_time_per_token` 91us, `inter_token_latency` 12ms, `time_factor_under_load` 1.08, `startup_duration` 141s (eager: 298ms, 146us, 154ms, 1.0, 140s). The line misses a cell by up to 65 ms. `sim/tests/test_calibration_mapping.py` passes on the new files.
- **Cold start** with the compile cache: lora alone 140 s to Ready (median of 5, 131-188), both at once 127-157 s, plain alone 131 s. Without the cache (`experiments/results/p4-13b-no-cache/`): lora alone 254 s, both 268-297, plain 231. Eager was 126 s. First TTFT on a fresh pod 0.9-1.5 s alone (eager 13.7-15.0), 1.7-4.3 s with two starting.
- **Validation**, `sim/validation-f27264e942ba.csv`, P2.9's 15% rule:

| Metric | real 1 pod | sim 1 pod | error | real 2 pods | sim 2 pods | error |
|---|---|---|---|---|---|---|
| TTFT p50 | 172 ms | 143 | 16.9% miss | 519 | 141 | 72.8% miss |
| TTFT p95 | 694 ms | 299 | 56.9% miss | 44,933 | 290 | 99.4% miss |
| call duration p50 | 361 ms | 313 | 13.3% within | 1,560 | 308 | 80.3% miss |
| call duration p95 | 1,390 ms | 1,015 | 27.0% miss | 68,523 | 1,009 | 98.5% miss |
| run completion p50 | 4,234 ms | 3,396 | 19.8% miss | 79,121 | 3,386 | 95.7% miss |
| run completion p95 | 11,281 ms | 8,482 | 24.8% miss | 332,855 | 8,403 | 97.5% miss |
| cache hit rate | 0.854 | 0.891 | 4.3% within | 0.820 | 0.894 | 9.1% within |

  P2.9's eager 1-pod real run (`validation-5593507542a4.csv`) took 29.2 s per run at the median, 2.7 s per call. Compiled it took 4.2 s and 0.36 s.

Notes:
- **At 1 pod the speed matches.** Real generated at 12.4 ms per token, sim at 12.5, the table 12.1. P2.9a's open question (an eager replay ran faster than the table's calls) does not show on compiled pods. The misses are in first tokens, through limits `sim/calibration.md` already states:
  - Real's 29 calls over the KV limit took 0.50 s to the first token at the median (p95 1.65 s), sim's 22 took 0.15 s: a real pod waits for KV blocks, a simulated one does not.
  - 26 of real's 243 later steps had less of their previous prompt cached (sim 0). The sim cache is 1.9× real's.
  - Real's first warm-up call took 1,373 ms.
  - Under the KV limit TTFT p50 was 0.16 s real against 0.14 sim.
  - Run completion p50 misses by 19.8% where the eager validation was within 2.5%: with calls 7× faster, the same absolute waits likely weigh more (not checked).
- **At 2 pods the real side broke down; the finding of this task.**
  - When both compiled pods were busy at once, each generated about 1 token per second (vLLM's own lines: generation throughput 0.2-1.2 tokens/s with 1 request running). A pod busy alone ran at 40+.
  - The GPU sat at 100% utilisation at 1,957-1,995 MHz and 34-38 W. All 232 samples at 100% fell in the real 2-pod replay, 10:19-11:01 local, about 19 minutes in all. It used 3,873-3,904 of 4,096 MiB.
  - 33 of 35 runs finished and 2 calls failed.
  - Warm-up was normal (116-195 ms after the first call), so the pods were warm when it started.
  - The eager 2-pod runs used the same memory (3,886-3,955 MiB in P3.7-P4.5's GPU logs) and spent 1-17 samples at 100%. P2.9's eager 2-pod run took 28.4 s per run at the median, compiled took 79.1 s.
  - The cause is not known. Calibrate's 2-pod table (64-token calls) mostly ran at 31 ms per token but had stalled cells up to 24 s TTFT. The first calibrate rerun stopped on a both-pods warm-up at ~35 s per call, which a check afterwards did not repeat. Both are likely the same effect.
  - Each pod's log also shows Triton JIT-compiling top-p sampling kernels (`_topp_sb_*`) about 30 minutes into the replay. That came well after the stall began.
- **Verdict:** red at 2 pods, kept as the result (the user, 2026-11-23; offered: rerun the 2-pod real side first; real back to eager). Gate 2's wording is not reopened. The 1-pod comparison stands with the limits above. The 2-pod stall goes to P4.13c before anything else runs real at 2 pods. Real stays compiled until then.
- **`make calibrate` and WSL:**
  - The first run (overnight 2026-11-22) lost its lora 2-pod file when the clock read after its last cell failed: powershell.exe gave "UtilAcceptVsock: accept4 failed 110". Since then a failed Windows call is made once more (`WINDOWS_TRIES`).
  - The second rerun lost its lora cold-start file to two failed reads in a row. Since then a failed read after a file's last row keeps the file with `"drift": null` (card 67).
  - Every failed read came with 2 pods running and the WSL VM at 0 of 9 GB available. The cause is a guess, not proven.
  - Drift otherwise 0-4.9% slow, not corrected (`sim/calibration.md`).
- **The compile cache** (folded into this task by the user): without it every compiled pod compiled again, 254 s to Ready. With it `~/.cache/thesis/vllm-compile` holds one entry per model and flags. The first pod after a change still compiles. The cell tables were measured without the cache, the cold starts with it.
- **Reported, not fixed:** the EPP scrapes each vLLM pod's `/metrics` about 6 times a second, so a pod's startup lines rotate out of `kubectl logs` within minutes.
- **Kept as they are** (card 67): the Phase 3-4 real results ran eager pods (P3.7, P3.10, P4.1-P4.6, P4.11, P4.12, P4.5); P5.2 reuses P4.5's eager real 1↔2 runs; `infra/local/vllm-common.sh` stays eager. The four experiment files' header notes went in with P4.13's commit.

### 2026-11-22 · P4.13 · green (CUDA graphs: 16x faster per token on real at 1 pod, 10x at 2, 4x on demo; all variants fit)
Command: tests first (Claude): `infra/checks/test_cuda_graphs_chart.py` and `sim/tests/test_cuda_graphs.py` red, then green; 15 changes to the driver, 14 failing a test (the 15th, an unneeded rule, removed) · the user, on real after `make down`, `make up`: `make cuda-graphs` (hash 02617bd616c5), 00:00-01:05 UTC, two earlier tries stopped in the host check before anything changed (below)
Result: every variant fit and answered every call; real was deployed again at the end. 1,024-token prompt, partial cache (752 cached), 64 tokens, 20 calls per cell; per-token and TTFT p50, ms. Each row is from the same night, so compare within a row first:

| Profile, pods, calls in flight | eager | graphs (torch.compile) | graphs-nocompile (`FULL_DECODE_ONLY`) | P2.8c / P2.8a table, eager |
|---|---|---|---|---|
| real, 1 pod, 1 | 200.9 (TTFT 397) | 12.7 (205) | 12.3 (208) | 154.4 (306) |
| real, 1 pod, 2 | 202.1 (452) | 13.2 (363) | 13.7 (458) | 153.1 (390) |
| real, 2 pods, 1 (each pod) | 342.7 / 267.2 | 28.1 / 27.6 | 13.4 / 56.0 | 309.8 / 309.1 |
| real, 2 pods, 2 (each pod) | 260.9 / 276.1 | 29.3 / 29.8 | 14.2 / 61.0 | 312.1 / 306.3 |
| demo (1.7B), 1 pod, 1 | 63.7 (161) | 16.5 (105) | 17.1 (101) | — (plain 0.6B: 56.3) |
| demo (1.7B), 1 pod, 2 | 68.5 (244) | 17.6 (190) | 17.5 (181) | — (plain 0.6B: 58.2) |

Starts (one each). "First answer" is created to Ready plus Ready to the first warm-up reply; VRAM is nvidia-smi's whole GPU once every pod was warm, the Windows desktop included:

| Profile, start | eager: Ready / first answer / first TTFT | graphs | graphs-nocompile | VRAM used of 4,096 MiB (eager / graphs / nocompile) |
|---|---|---|---|---|
| real, first pod alone | 127 s / 159 s / 17.0 s | 228 s / 232 s / 0.4 s | 166 s / 170 s / 0.5 s | 2,148 / 2,209 / 2,188 |
| real, second pod added | 141 s / 186 s / 23.8 s | 296 s / 305 s / 1.4 s | 198 s / 209 s / 1.6 s | 3,846 / 3,857 / 3,809 |
| demo, one pod | 158 s / 174 s / 9.9 s | 162 s / 165 s / 0.5 s | 157 s / 160 s / 0.7 s | 3,724 / 3,173 / 3,177 |

- vLLM's own lines: graph capture took 10-12 s and 0.04 GiB (graphs) or 0.02 GiB (nocompile) per real pod, and 1-2 s and 0.00 GiB on demo (2 sizes captured, against 4 with LoRA). The KV cache stayed 4,384 tokens (real) and 7,312 (demo) in every variant, and model loading took 0.77 and 1.92 GiB.
- graphs captured `PIECEWISE` and `FULL` graphs; graphs-nocompile only `FULL` ones. In eager vLLM printed "Enforce eager set, disabling torch.compile, CUDAGraphs, and JIT kernel warmup", the likely reason an eager pod's first call took 10-24 s and a graph pod's 0.4-1.6 s.
- Eager had stalls the graph modes did not: TTFT p95 12,761 ms (real, 1 pod, 2 in flight), 19,282 ms (real, 2 pods) and 8,708 ms (demo); the highest p95 in a graph mode was 3,821 ms.
- Meta: clock drift −0.00004 (±0.0002); 0 clock jumps in every cell.
Notes:
- **Why calls were slow (cuda-graphs-spike, 2026-11-18):** mostly `--enforce-eager` with the adapter. With graphs the 0.6B with LoRA (12.7 ms) is faster than the 1.7B without it (16.5 ms); eager, LoRA cost 3x (P2.8a: lora 154, plain 56). The launch overhead of LoRA's extra kernels under WSL is the likely cause; not measured apart.
- **Fits twice:** two graph pods used 3,857 MiB of the GPU against eager's 3,846. The graphs cost tens of MB because capture was limited to batch sizes 1 and 2.
- **Start time:** torch.compile adds ~100-155 s to a real pod's Ready (no compile cache is kept between starts), graphs-nocompile ~40-57 s. Counted to the first answer, the gap shrinks to +73/+119 s and +11/+22 s, since eager's first call is slow. On demo the 150 s readiness delay hides any difference (all three Ready at 157-162 s), and real's 120 s delay may hide part of eager's: start differences there are an upper bound.
- **Two pods share the GPU unevenly without torch.compile:** in graphs-nocompile the first pod ran at 13-14 ms and the added one at 56-61 ms, and the first pod's p95 at 1 in flight was 209 ms. Summed throughput is about the same as graphs' even 28-30 ms per pod. Cause not looked into; the eager pair was uneven too (343 / 267).
- **Host slower tonight:** eager at 1 pod was 201 ms against the table's 154 at the same cell, so the absolute numbers here do not replace P2.8's, and the ratios within one night are the result.
- **Not measured, by the user's choice (card 66):** whether answers stay correct with graphs (no go/no-go, no held-out). Outputs here had a fixed length (`ignore_eos`).
- No profile changed: real, real-plain and demo still run `mode: eager`. Adopting a mode is the user's decision. Real's would ripple: `config/sim.yaml` is calibrated on eager pods (P2.8b), and the Phase 3-4 real results ran eager.
- Two earlier tries stopped before the cluster was touched: the first was interrupted in `check_journal_readable` (`journalctl -b 0 -q -n 1`, which took 6.6 s when timed later); the second failed reading Windows' clock (`powershell.exe`: WSL's `UtilAcceptVsock: accept4 failed 110`, an interop timeout). Both worked when timed by hand afterwards; no code changed. The user ran `make down`, `make up` before the run that wrote these files.
- Built as planned except the key's shape: `model.cuda_graphs.mode` of `eager`, `compiled`, `decode_only` in place of card 66's `{enabled, compile}` (card 66 says why). The chart renders byte-identical args in every profile.

### 2026-11-22 · P4.6c · green (Kill refuses the last Ready vLLM pod, and says it is killing while the press runs)
Command: tests first (Claude): `loadgen/tests/test_demo_runner.py` and `demo-controls.spec.ts` red, then green; 10 changes to the new rule lines, all failing a test · the user: `make test`, `make lint`
Result:
- `make test` exit 0: 2732 Python tests, the Go packages, 22 training tests, 256 UI specs (23 files); `make lint` exit 0.
- The runner's kubectl list (card 65's `POD_FIELDS`), run read-only on the live cluster while planning, printed `name<TAB>True<TAB>` for each of the two vLLM pods: an empty deletion time when the pod is not terminating.
- Changes to the new lines, each failing a test: the Ready check dropped, the deletion check dropped, `and` made `or`, the chosen pod counted as its own fallback, the guard inverted, the 409 made 404 (runner, 6 of 6); the label's reset dropped after an answer and after a refusal, the label never set, the label's condition inverted (UI, 4 of 4).
Notes:
- The fix for P4.6b's finding (card 65, the user's choice of the four offered): the host runner refuses a kill when no other vLLM pod is Ready and not terminating, with a 409 the caption shows; nothing is deleted or recorded. The pod chosen may itself be unready. The runner reads the cluster at the press, so a second press 2 s after a kill sees the force-deleted pod gone and the replacement not Ready, and is refused; the UI's pod list can be a poll behind, so the guard is not in the UI.
- While a Kill press is in flight (~1.2-1.7 s in P4.6b's run) the button reads `Killing <pod>…`.
- One existing test changed with the user's yes (rule 4): the kill test's expected kubectl list call, as the list now reads readiness; its fake kubectl prints the new form. No other existing assertion changed.
- Limits: done by tests only, no live check of its own (the user's choice); the refusal has not yet been seen on real pods.

### 2026-11-21 · P4.6b · green (a step sent again shows it: `retry 1` read on the other pod after a kill; failover-live's log matched the saved calls)
Command: tests first (Claude): `make test`, `make lint`; 18 changes to the new rule lines, all failing a test · the user, on real after `make down`, `make up`: `make failover-live EXPERIMENT=experiments/failover-live-p4-6b.yaml` (hash 1f5b56754c1d); then `make demo-runner`, `make app-forward`, `make ui PROFILE=real`: a chat question with Kill on its pod, and Start (steady) with a Kill mid-replay. Then Claude, read only: the results JSON, the agent's and the app backend's logs, the run's calls in Redis, the replay's file
Result:
- `make test` exit 0: 2726 Python tests, 22 Go-side, 254 UI specs; `make lint` exit 0. Changes to the new lines in the loop, both schemas, `failover_live.py`, the call-to-badge mapping and the step card: 12 of 12 Python and 6 of 6 UI failed a test.
- **failover-live, vllm case**: `vllm-6b8f7487d9-nv8q6` killed (4 live pins, the other pod 1); 5 of 5 runs done and correct; 4 "llm call retried" lines, all on step 1 and all a 503 from the gateway, against 4 retries on the saved calls, one per run on the killed pod; the run on the other pod had none.
- **failover-live, agent case**: `agent-6fdfb47c4b-fkmv6` killed; 5 of 5 done and correct; 2 "run resumed" lines against 2 calls marked resumed, one each on `run-e707dc996dc9` and `run-eb4fcda26fb9`. Both cases passed with the new check.
- **The tag in the browser**: chat run `run-e5aa8df88572`, step 1 answered on `vllm-6b8f7487d9-mfmkn`; Kill on `mfmkn`; step 2's first attempt got a 503, the retry 5 s later was answered on `vllm-6b8f7487d9-888zh`, and its saved call holds `"retries": 1`. The expanded answer read `vllm-888zh · 0% cached · 33.9 s · retry 1` on step 2, and `error` on step 1 (the model called `group_by` twice with the same arguments in one reply): each tag on its own step. The red border is not in the pasted text.
- **P4.4b's live check** (card 63): replay `demo-steady-20261121T195702`, Kill on `vllm-6b8f7487d9-6r99q`: steps 1 of runs 2 and 3 were cut mid-reply (`RemoteProtocolError`), sent again 5 s later, got a 503 (no free pod yet), then were answered on the third attempt on `vllm-6b8f7487d9-c2shb`. The replay stopped at 11 of 20 runs (its `.partial` last written 20:01:29 UTC, the runner restarted before the chat check), 26 calls, none without a reply.
Notes:
- The kill landed as cut streams, not as an error chunk, so P4.4b's error-chunk path is still held by tests against vLLM's source only, as card 63 allowed.
- Finding for P4.6a's buttons (not fixed here, rule 1): a Kill press shows nothing for ~1.5 s (the runner lists the pods, then deletes, both with kubectl: POST /demo/kill took 1655 and 1239 ms), then the select moves to the pod that is left and Kill is enabled again. A second press at 19:52:15 UTC killed `qtx5q` 2 s after `9mclc`; with no pod left the chat run's step got 503 on all 3 attempts (~10 s) and the run failed, which is P4.4's rule, as replacements take 2-3 min. The user reloaded the page after it; why is not looked into. Options for a later card: Kill refuses the last Ready pod; Kill shows "killing" until the pod is gone.
- The agent case resumed 2 of 5 runs; the other 3 have neither a resume line nor a resumed call, consistent with each other. That their step 2 was finished by the old pod in the ~3 s it keeps running after a force delete (P4.4's limit) fits, and is not checked.
- Two existing tests changed, data only, with the user's yes (card 64): failover-live's passing case now carries the retry its log line counts, and the UI's run-calls contract fixture holds the two new fields.
- Limits: one seed; one chat run through one kill; `resumed` is seen in Redis and the check, not in the browser (no button kills the agent).

### 2026-11-21 · P4.4b · green (the replayer sends a call again when vLLM ends its stream with a 5xx error chunk)
Command: tests first (Claude): `make test`, `make lint`; 9 changes to the new rule lines in `replay.py`, 8 failing a test
Result:
- `make test` exit 0: 2682 Python tests, 22 Go-side, 248 UI specs; `make lint` exit 0. The 9 new replay tests: a 500 error chunk is sent again 5 s later with the same body and headers and the run finishes; 503 on every attempt fails the call after 1 + 2 attempts; a 400 or 499 code is not sent again (printed as `HTTPStatusError`), nor a missing code, a code as text, a code as bool or an error that is not an object (printed as `ReplyError`). Before the change the two 5xx tests failed and the seven others passed.
- The surviving change passes another request into the error; nothing reads it, so it is the same program.
Notes:
- The chunk's shape is vLLM v0.31.0's (source read 2026-11-21): on an exception after the 200 the stream writes `{"error": {"message", "type", "param", "code"}}` then `data: [DONE]`, the code an int, the status it would have answered with (`entrypoints/openai/chat_completion/serving.py`, `serve/engine/protocol.py`, `serve/exception_handling/error_response.py`). The test's chunk is that shape with P4.6a's message.
- Changed while building (card 63): the plan raised a status error for 500 and up only, which repeated `agent_runtime.retry.retryable`'s threshold; 4 of 10 changes to it survived. Now any int code is the reply it stands for and `retryable` alone decides, so 5xx is sent again and 4xx is not, as decided.
- Not checked live: the user chose (2026-11-21) to see it in P4.6b's real run with a kill, logged whichever way the kill lands (a cut stream or an error chunk). Until then the rule is held by tests against vLLM's source, not by a killed pod.

### 2026-11-21 · P4.6a · green (the panel's Start ran a replay and its Kill deleted pods; one kill lost a call that P4.4's retry does not cover)
Command: tests first (Claude: 2668 Python tests and 248 UI specs, `make lint`; 23 changes to rule lines in the runner, the app backend and the UI, all failing a test, one only after a test was added) · the user, on real after `make down`, `make up`: `make demo-runner`, `make app-forward`, `make ui PROFILE=real` in their own terminals; in the panel Start (steady), then Kill on one pod near the start and on the other mid-replay. Then Claude, read only: the replay's file
Result:
- **Start** ran `make replay TRACE=experiments/results/traces/record-demo-e1044feb534c-d86ed436c5b2-5554fcf81b09.jsonl PATTERN=steady PROFILE=real OUT=experiments/results/replays/demo-steady-20261121T181356.jsonl`, 18:13:57-18:23:35 UTC: 20 of 20 runs, 46 calls, 1 failed, no `.partial` left; the replay exited 1 and `make` 2.
- **Kill 1** force-deleted `vllm-6b8f7487d9-gt87b` ~22 s in: run 2's first call (18:14:19) ended in an error chunk inside a 200 stream, `{'message': 'EngineCore encountered an issue...', 'code': 500}`, and was not sent again: P4.4's rule retries a lost connection, a cut stream or a 5xx status, and this was none of them. Its engine died while its HTTP server still answered.
- **Kill 2** force-deleted `vllm-6b8f7487d9-pdnvs` at ~18:18:16, while the first pod's replacement `6kh9b` was up: run 12's first call was cut mid-reply, retried once 5 s later, and the run finished its 3 steps on `6kh9b`. Calls per pod: `pdnvs` 21, `6kh9b` 24, none 1.
Notes:
- Decided after the run (the user, 2026-11-21): a replay that wrote its file is "done" with its lost calls named (`Replay done: 20 of 20 finished, 1 call lost`), "failed" only without its file, as `make` exits 2 either way; demo.v1's replay gains `calls_failed`, counted by the replay's own rule (`failed_calls`). Built after the run, tests only: the user's terminal and panel were from before it.
- Finding for P4.4b (the user chose a follow-up card, 2026-11-21): the replayer should treat an error chunk with a 5xx code as a 5xx reply, so P4.4's retry covers a pod killed before its stream ends. The agent's own calls are not streamed and got real 500s in P4.4's live check.
- `make demo-runner` keeps listening after a replay ends, by design (until Ctrl+C); the user took it for stuck. The Makefile comment and its first line say so.
- Limits: one replay, one seed; the panel's caption during the run was not reported; make up on real keeps 2 fixed pods, so Start shows no scale-up (card 62, out of scope).

### 2026-11-20 · P4.5 · green (same ranking as on the simulator: on real 1↔2 remaining work scaled no later than the queue, finished alike within spread, and lost 1 run to the deadline against the queue's 10)
Command: tests first (Claude: `make test` exit 0, 2534 Python tests + Go + 22 training + 225 UI specs, `make lint`; 18 changes to rule lines in `autoscale_compare.py`, 17 failed a test, 1 only after a test was added, 1 equivalent) · the user, in one terminal with the laptop idle (16:40-21:45 local): `make down`, `make up`, `make experiment NAME=autoscale-real-1to2-a` (hash 123818af027f), `-c` (8b08972749ea), `make down`, `make up`, `-b` (04bf4f4f6a8c), `-d` (af8cf634cc21); each file 4 variants on the default picker, real, converted trace, `burst`, seed 6, ~19 min per variant. Then `make autoscale-compare META="<the four .meta.json>"`. Then Claude, read only: the run's log, two autoscale CSVs
Result:
- **All 16 variants ran**, none refused by the stall check; the KEDA operator restarted 0 times in every one. All 24 failed calls were `TimeoutError` at the 120 s deadline (P4.4's retry leaves those alone by design); none was interrupted, as no variant scaled down within the replay.
- **Per variant over the four files**, mean (min-max), the files' orders a Williams square (card 61):

  | Autoscaler | Spec rose | Second pod Ready | Failed kept runs | Run time p50 (finished) | Idle pod-min |
  |---|---|---|---|---|---|
  | cpu | 46.2 s (40-55) | 177.5 s (170-185) | 6 of 104 | 267.9 s (256.1-280.7) | 0.38 (0.25-0.58) |
  | pressure | 82.5 s (80-85) | 213.8 s (210-225) | 6 of 104 | 296.1 s (220.9-357.5) | 0.50 (0.42-0.67) |
  | remaining | 85.0 s (65-140) | 226.2 s (195-300) | 1 of 104 | 281.4 s (214.3-382.5) | 0.50 (0.42-0.58) |
  | queue | 95.0 s (95-95) | 230.0 s (220-245) | 10 of 104 | 278.2 s (207.7-343.1) | 0.81 (0.58-1.00) |

- **Per position** (whichever variant ran there): run time p50 274.9, 288.7, 258.8, 301.2 s; failed kept runs 1.50, 1.25, 2.25, 0.75 per file. No steady drift over a file.
- **Verdict** (fixed in card 61 before the runs): scale-up holds (85.0 s against 95.0 s, no file without a rise); completion holds (3.2 s apart, within remaining's own 168.2 s spread); failures hold (1 against 10). `verdict: same ranking as on the simulator`. The CSV `experiments/results/autoscale-real-1to2-compare.csv` came out the same bytes from Claude's read-only run and the user's.
Notes:
- **What the ranking is, at 1↔2.** As on the simulator (P3.10), remaining work scaled no later than the queue and finished alike; the simulator's other lead, fewer pods, cannot show under a ceiling of 2. What real pods add is the deadline: the queue reacts only once calls wait, its second pod was Ready last (230 s, against the second burst at 240 s), and it lost 10 runs to the 120 s deadline, remaining work 1. CPU scaled first in every file, as P3.10 found (one busy pod reads ~100% of its request), and finished alike too; P5.2's argument against it stays that it cannot scale down while anything runs. Pressure scaled within 3 s of remaining work's mean and lost 6.
- **Run time p50 does not separate them.** Each variant's p50 spread over the files (135-168 s for remaining and queue, 25 s for CPU) is much larger than the gaps between their means (3-28 s), and a failed run drops out of the p50, so a variant that loses its slowest runs reads faster: queue's file d had the lowest p50 of all (207.7 s) with 6 failed runs. Read the p50 with the failed count beside it.
- **The prediction on idle pod-minutes was wrong.** Card 61 expected whichever scaled earlier to pay more idle time. The queue, last to scale, had the most (0.81 against 0.38-0.50), the highest in every file (tied with pressure in b at 0.67, with CPU in c at 0.58). The cause is not found: in file d its second pod got 48 of 189 picks, against 107-116 for the others in that file, but in file a it got 107 of 248 and still idled 1.00 pod-minute. So when a pod came does not set its idle time at 1↔2; what does is left to P5.2.
- **File c's remaining work scaled late (140 s).** Its series sat at 10-12 from 65 s on the warm-up runs alone, just at the target of 10. The HPA acts only past 10% over the target and samples every 15 s, so it missed the moments the series read 12, until the first burst lifted it to 37 at 130 s. File d caught a 12 at 60 s and rose at 65 s. P4.12 lost 25 s to the same tolerance. That variant also had the replay's largest send delay (5,976 ms, against 5-674 ms elsewhere), so the host may have stalled once; without it the verdict still holds on all three lines (scale-up 66.7 s against 95.0 s, p50 247.7 s against 278.2 s).
- **A crossing the report misses.** The crossing rule divides by spec replicas, as the HPA does. When KEDA scales within the scrape in which the queue passes its target, the series shows the higher spec already, and the crossing never reads: file b's queue variant shows 2 waiting at 95 s with spec 2 (1 per pod, not past), so the report says the queue passed at 135 s and "the scale-up did not begin before" reads wrongly. The scale-up times are right; the queue crossings in these files are late by up to that.
- **`make autoscale-compare` printed nothing the first time.** The module lacked `if __name__ == "__main__": main()`, and its tests called `main()` directly. Fixed, with a test that runs it with `python -m` as the Makefile does; the user reran it.
- Decided while planning (the user, card 61): four files in a Williams square; the verdict judges only what can exist at 1↔2 (scale-up, completion within spread, failures; idle pod-minutes reported); P5.2 reuses these 16 runs as its real 1↔2 data. Limits: one seed and one trace shape; 4 samples per variant; laptop-idle runs, the spread above being what the host adds.

### 2026-11-20 · P4.12 · green on the done-when's first branch (first tokens faster once the second pod was Ready: 11.4 s against 39.9 s), with 10 of 26 kept runs failed while one pod held two bursts
Command: tests first (Claude: `make test` exit 0, 2495 Python tests + Go + 22 training + 225 UI specs, `make lint`; 18 changes to rule lines in `autoscale.py` and `experiment.py`, all failed a test, 2 only after a test was made stronger) · the user: `make experiment NAME=autoscale-pressure` (hash 44eb17b0cb5c, real, converted trace, `burst`, seed 6, one variant `pressure` on the default picker; replay from 14:43:59 local; the pasted output starts near the replay's end, so `make down`/`make up` before it are not in it). Then Claude, read only: the autoscale CSV, the replay lines, the meta, both vLLM logs, the second pod's status and events. Times are seconds from the replay's start
Result:
- Report: `context tokens passed 4384 per pod at 60.0 s, spec replicas rose at 100.0 s, the pods asked for were Ready at 265.0 s, the first scale-down never; later steps' first token p50 before the rise - (0 calls), from the rise to Ready 39.9 s (11 calls), after Ready 11.4 s (130 calls); KEDA operator restarts 0 from the rise to Ready, 0 in the replay`.
- Crossings: remaining work passed 10 per pod at 60 s, the queue 1 per pod at 90 s; the scale-up (100 s) did not come before the queue.
- Summary: 16 of 26 kept runs finished, 10 failed, 0 interrupted (no scale-down); run time p50 213.4 s, p95 491.2 s (finished runs only); makespan 595.0 s, 1.61 runs per minute; capacity in 165.0 s; 2.33 idle pod-minutes. 195 calls, 11 failed. Stall check passed; no `ERROR` or `Traceback` in either vLLM log; 22 clock jumps.
- **Against P3.10's CPU run** on the same replay (autoscale-real-e9c2b238ac4f): CPU scaled at 35 s and had 2 pods Ready at 180 s, 25 of 26 runs finished (1 failed), p50 290.4 s, makespan 621.1 s, capacity 145 s, 0.33 idle pod-minutes.
Notes:
- **Why the runs failed: the second pod was Ready 15 s after the second burst.** All 11 failed calls were sent at 195-258 s, while one pod served with 6-13 calls waiting, and timed out at the 120 s deadline (`TimeoutError`, which P4.4's retry leaves alone by design): 7 first steps, 5 of them the second burst's at 250 s, and 4 later steps; one of the 11 is a warm-up run's (`tau2_telecom-963-2`), so 10 kept runs failed. The bursts come at 120 s and 240 s; Ready came at 265 s, so both landed on one pod. CPU, scaling at the first busy call, had its second pod Ready 60 s before the second burst.
- **Why the scale-up came at 100 s, not 60 s.** The context passed 4384 at 60 s on the 4 warm-up runs alone (4487), before any kept run, so the "before the rise" window has no calls. The HPA ignores readings within 10% of its target: it acts past 4822 on 1 pod, which the context reached at 85 s (4826); the pod was created at 92 s (13:45:31Z), the next 15 s sync, and the series showed spec 2 at 100 s. The 10% tolerance cost 25 s here.
- **Where the 165 s went** (pod status and events): created 13:45:31Z, the drain waiter's init container and the vLLM container started by 13:45:35Z, vLLM's first log line 41 s later, startup complete at 13:48:16Z, Ready at 13:48:18Z after one refused probe. The model load ran beside a serving pod with 8 waiting; P3.10's idle-host capacity was 145 s.
- **The after-Ready median is flattered by the failures.** 10 runs had died by ~380 s, so the two pods then served 16 runs' calls, not 26: the CPU run's two pods gave per-minute first-token medians of 19-51 s from 240 to 600 s, this run's 14-25 s. So "lower after Ready" holds, and the size of the drop is not the second pod's alone. The rise-to-Ready window has 11 calls, since kept runs begin at 120 s.
- **The KEDA operator did not restart** during the model load or the replay (count 2 from `make up`, unchanged): P3.9a's risk did not show on this run.
- **For P4.5:** on this replay a work signal that crosses before the first burst still loses to CPU, whose reaction is immediate on one busy pod, because capacity is the cold start and the second burst comes 240 s in. The 120 s deadline turns that lateness into failed runs, which P4.5's comparison must count beside completion times (finished runs only). One seed, one order, as the card planned.
- Decided while planning (the user, card 56): the crossing and windows for every autoscaled variant (so `pressure_target` is in `sim.yaml` too, report only); windows count kept runs only, later steps, by `ts_start`. Claude's choices are on card 56: threshold round(`kv_cache_tokens` x `pressure_target`), the CSV's `context_tokens` and `keda_restarts`, the after window ending at the first scale-down. Spec changes to existing tests (fixtures, `helm_values`'s third argument, expected rows, header, query list, meta) are listed there.
- Size: ~750 changed lines with tests, over PLAN rule 1's rough 200, as P4.1-P4.11.

### 2026-11-20 · P4.11 · green (the cluster panel's cache pressure matches Grafana's and turns to the warning colour at 1.00 and back during a real burst replay)
Command: tests first (Claude: `make test` exit 0, 2459 Python tests + Go + 22 training + 225 UI specs, `make lint`; 13 changes to rule lines in the endpoint and the UI component: 12 failed a test, one of them only after a test was made stronger, and 1 is equivalent, below) · the user: `make down`, `make up`, `make app-forward`, `make ui PROFILE=real`, `make grafana`, `make replay TRACE=experiments/results/traces/convert-apb-ca5fc26bbb1d-cd81f326aece.jsonl PATTERN=burst PROFILE=real OUT=experiments/results/replays/p4-11-panel-burst.jsonl` (~05:50-06:04 local), the panel beside Grafana's "Cache pressure" panel while it ran
Result:
- The user: the panel's cache pressure matched Grafana's, and it turned to the warning colour with "high" at 1.00 and back under it. No screenshot time recorded.
- **The replay:** 30 runs, 169 calls, 0 failed, on both pods; 13.5 min from the first call to the last end.
- **What Prometheus held** (Claude, read-only afterwards: Grafana's expression on a 5 s range over the replay): highest 2.35; at or over 1.00 in 27% of the samples, three times: 05:55:10-05:55:50 (from 1.20), 05:57:15-05:57:25 (1.11, one or two scrapes, so the panel may have caught it in a single poll), 05:59:10-06:02:25 (from 1.82).
Notes:
- Decided with the user 2026-11-20 (card 55): Grafana gets one pod's KV size from a hidden constant dashboard variable, `kv_cache_tokens`, which each chart's `templates/dashboard.yaml` sets from the profile, since real and demo share one dashboard file; the denominator counts the pods the panel shows as ready, so a draining pod, still Ready to Kubernetes but sent nothing new by the picker, holds no share; the two fields join cluster.v1, as no kept file holds a cluster payload; the test that holds the experiment files to their profile names `self-built-check.yaml` and `validate-sim.yaml` as measured against real's cache, as their comments say (sim pods, "over" at real's 4,384).
- Claude's choices (card 55): the profile key is `model.kv_cache_tokens`, beside `kv_cache_memory_bytes`, so both charts get it with the `model` section they already receive and P4.12 can reuse it: real and real-plain 4384 (vLLM's 274 blocks of 16), sim 8192 (`simulator.kv_cache_blocks` x `block_size`, held by a test), demo 7312 (P0.4's entry at the 800 MiB demo.yaml still sets; not read again from a 1.7B pod). `app.pressure_warn` is 1.0 in every profile: the cache full on paper, where P4.9's median first token bent. The pressure is computed in the backend from the readings the panel already shows; the Grafana panel's PromQL is pinned by an app test built from `cluster.py`'s own queries. The state is a word as well as a colour ("high", D14's README), in `--draining-ink`, the design system's warning amber.
- Outside the card's first list: `app/app_backend/app.py` (one line: `cluster.router` takes the app config) and the `AppConfig` fixtures of `test_app_logs.py`, `test_auth.py` and `test_chats.py`, which gained the two required fields; spec changes to existing tests: the mapping test's expected body and the panel spec's view gained the two fields.
- Mutants: a hard-coded warning value survived while the test's value was 1.0, the profiles' own; the test now uses 1.25. The one left is equivalent: dropping the UI's null check, since `null >= 1` is false in JavaScript; TypeScript's strict null checks need it.
- While running: `make ui` first failed with `ng: exec: node: not found`, a terminal that had not read `~/.profile`, where nvm loads, so `npx` resolved to the Windows install; `source ~/.profile` fixed it. The replay first refused a leftover `convert-apb-ca5fc26bbb1d-cd81f326aece-burst-1.jsonl.partial` (4 calls, a replay stopped 2026-11-19 ~10:18); it was left in place and this replay wrote its own file, as P3.11's did.
- Size: ~530 changed lines with tests, over PLAN rule 1's rough 200, as P4.1-P4.10.

### 2026-11-20 · P4.10 · green (the run tracker's context gauge equals the replay's file at every scrape: 267 of 267)
Command: tests first (Claude: `make test` exit 0, 2412 Python tests, `make lint`; 23 changes to rule lines in the tracker, the loop, the replayer and the check, all failed a test, 3 only after a test was made stronger, below) · the user: `make down`, `make up PROFILE=sim`, `make replay TRACE=experiments/results/traces/convert-apb-ca5fc26bbb1d-cd81f326aece.jsonl PATTERN=steady-long PROFILE=sim OUT=experiments/results/replays/p4-10-context-steady-long.jsonl` (~04:40-05:04 local), `make context-check REPLAY=experiments/results/replays/p4-10-context-steady-long.jsonl PROFILE=sim` twice: failed (the check's own fault, below), then passed on the same replay, no new run
Result:
- **The replay:** 20 runs, 81 calls, 0 failed, 1,410 s from the first call to the last end; at most 2 runs live at once.
- **The check, passed:** 267 scrapes of `thesis_context_tokens{job="replayer-metrics"}` every 5 s, from one scrape before the first call to four after the last end; 267 of 267 equal one of the file's sums within one scrape either side. Highest 4,607 tokens at 697.8 s, the file's sums within one scrape 4,055 and 4,607 (4,607 = gaia_dev-315-11 at 3,847 + gaia_dev-311-12 at 760). 178 scrapes with no run live in the file read 0; 37 with runs live all through read above 0; no scrape after the replay.
- **The first check, failed:** 2 of 282 readings of `sum(thesis_context_tokens)`, a range query on a 5 s grid: 2,442 at 470 s and 944 at 560 s, while the file had no run live within 5 s of either. Both were the check's: the gauge read what the runs held at its scrapes.
Notes:
- **Prometheus's scrapes slip, and WSL steps the wall clock.** Consecutive scrapes of the replayer were 5.0 to 7.6 s apart, 40 of 266 gaps over 5.5 s. A range query's value at t is the latest scrape before t, so the reading at 560 s was the scrape at 553.7 s, 6.9 s old, which read 944, right for its own time. Between a run's calls, the wall clock (`ts_start`) moved 1.7-2.0 s more than the monotonic durations and gaps 6 times in 18 minutes (WSL resyncing the VM's slow clock, P2.5's 2%): a call end in the file, wall-clock start plus monotonic duration, lags the clock Prometheus stamps with by that much when a step falls inside the call. hotpotqa-210-7's last call spanned one, so the file ended the run at 464.6 s and the scrape at 465.3 s still held its 2,442 tokens.
- Decided with the user 2026-11-20, after the first check: judge Prometheus's raw scrape samples at their own times, and only the replayer's series, since the file holds the replayer's runs alone (on real the agent serves its own). Window and verdicts unchanged. The same replay's samples, read again, pass.
- Decided while planning (the user, 2026-11-20, card 54): the comparison with the file is a script, `make context-check`, not a second terminal (rule 9); a run P4.4 resumes starts with the prompt tokens of its latest saved call. Claude's choices (card 54): a fanned-out step counts once, its calls sharing one prompt (P4.9's rule); a retry sends the same prompt and changes nothing; in the replayer a run with a failed call keeps its figure until the step's other calls are done, where P4.9 stops at the failed call's start.
- **The agent's runs trail by one call**, as card 54 states: the runtime learns a prompt's tokens from the reply's usage, so a run adds 0 during its first call and holds the previous call's count during each later one, until P4.8 counts prompts before sending. Not run here: sim has no agent. Tested in `test_agent_loop.py`.
- Mutants that first survived: the gauges read outside the lock (a test with a second thread never hit the gap under the GIL, 0 of ~100,000 reads with the split read; replaced by a lock that lets a run arrive right after its release), the resumed run's first saved count instead of its latest, and the latest failed call of a step instead of the first. Each got a stronger test. The range rounded down instead of up got a test with a fractional window.
- Spec change to an existing test: `test_exposition_is_prometheus_text`'s expected text gained the third gauge. Test helpers only otherwise: `TrackedGateway` notes the context, and `replay_tracked` takes a retry policy.
- For P4.11: the panel against Grafana "within one scrape" meets the same slipping scrapes; compare at the scrapes' own times. For P4.12: on real, `sum(thesis_context_tokens)` adds the agent's series to the replayer's. Reported, not checked: experiment.py's range queries (the stall check, the autoscaling series) read on the scrape-interval grid too, so a point there may repeat the previous scrape when one slips.
- Size: ~870 changed lines with tests, over PLAN rule 1's rough 200, as P4.1-P4.9.

### 2026-11-20 · P4.9 · green (first tokens slow and the cached share falls as the live runs' context passes the pods' KV cache; the median bends between 1 and 1.5, the p90 already at 0.75-1)
Command: tests first (Claude: `make test` exit 0, `make lint`; 34 tests in `loadgen/tests/test_pressure.py`; 13 changes to rule lines in `pressure.py`, all failed a test, 3 only after a test was added) · the user: `make pressure` twice and `cmp` of the two CSVs (no output: the same file). Hash 23bc873caac9: `experiments/results/pressure-23bc873caac9.csv`, `experiments/graphs/pressure-23bc873caac9.png`
Result:
- **Pooled**, 7,412 later-step calls of kept runs from 28 real-pod variants in 14 files (every real-pod variant with a fixed pod count; per-variant tables in the command's output, reproduced by `make pressure`):

  | pressure | calls | first token p50 | p90 | cached share (mean) |
  |---|---|---|---|---|
  | under 0.75 | 3,174 | 0.4 s | 0.7 s | 0.86 |
  | 0.75-1 | 579 | 0.6 s | 4.9 s | 0.75 |
  | 1-1.25 | 289 | 1.7 s | 15.8 s | 0.74 |
  | 1.25-1.5 | 317 | 4.9 s | 22.6 s | 0.57 |
  | 1.5-2 | 529 | 7.1 s | 27.9 s | 0.45 |
  | 2-3 | 1,870 | 13.2 s | 30.5 s | 0.35 |
  | 3 and over | 654 | 23.1 s | 41.7 s | 0.34 |

  Highest pressure 4.31. One run ended by a failed call (validate-sim-5593507542a4 real-2pods).
- **Calls at pressure 1 or over, by load:** burst-fan-out files (routing-burst, -context, -faster, 2 pods) 89% on the default picker (1,798 of 2,009) and 86% on the plugin (1,727 of 2,009); the baseline pattern on 2 pods (affinity, baseline, validate-sim real-2pods) 11 of 2,908; the same pattern on 1 pod (validate-sim real-1pod) 123 of 486.
- **Against the spike** (card 53, wall-clock times, warm-up runs' calls included, 9 replays): the same shape. Medians per bucket 0.4-0.5 / 0.8 / 0.8 / 6.2 / 9.0 / 14.0 / 26.6 s then, 0.4 / 0.6 / 1.7 / 4.9 / 7.1 / 13.2 / 23.1 s on rebuilt times; cached shares within 0.06 of the spike's in every bucket.
Notes:
- **Where it bends.** The median stays under 1 s up to 1, is 1.7 s at 1-1.25 and 4.9 s at 1.25-1.5; the cached share holds at 0.74-0.75 from 0.75 to 1.25 and drops to 0.57 past 1.25. The p90 bends earlier, 0.7 s under 0.75 to 4.9 s at 0.75-1. So the card's 1.0 for P4.12's `pressure_target` is where the median starts to rise, not where the tail does; this table does not move it, and P4.12 states which it targets.
- **Pressure does not hold the queue apart.** At the same pressure the one-pod steady replays were faster than the two-pod bursts: 1.5-2 gave a median of 2.6 and 3.2 s on one pod, 3.8-16.5 s across the burst files, whose bursts also put more calls in flight at once. Per file the medians in one bucket spread widely (1.5-2: 2.6-16.5 s), so the curve is the pooled shape, not a law per replay. The card stated this limit: pressure and the queue rise together.
- **The pickers give the same curve**, as the spike found: default and plugin are both mostly over 1 on the bursts (89% and 86%), and their per-bucket medians cross each other from file to file.
- **The steady load seldom passes 1 on 2 pods** (11 of 2,908 calls), so the baseline and affinity files add points under 1 only; the curve past 1 comes from the bursts and the 1-pod runs.
- Decided while planning (the user, 2026-11-20, card 53): every real-pod variant with a fixed pod count, listed in `experiments/pressure.yaml` (the plan's "32 in 16 files" was a miscount, corrected before the run); discarded warm-up runs are live but give no row; a run whose call failed stops being live when that call was sent. Claude's choices are on card 53: a fanned-out step counts once, a call counts itself, the cached share per bucket is the calls' mean, the start times come from today's pattern at the file's seed (unchanged since the first of these files). `config/report.yaml` gained `pressure_bucket_edges`, fixed at the spike's edges before this run; `test_report_config.py`'s settings fixture gained the key.
- Size: ~820 changed lines with tests, over PLAN rule 1's rough 200, as P4.1-P4.4.

### 2026-11-20 · P4.4 · green (a pod killed mid-replay: 30 of 30 runs completed with the retry, 27 of 30 without; live agent runs survived a vLLM kill and an agent-runtime kill)
Command: tests first (Claude: `make test`'s Python and Go parts, 2337 Python tests, `make lint`; 50 changes to rule lines in the retry rule, the loop, the replayer, the resume, the report and the live check: all failed a test but one equivalent, some only after a test was added, below) · the user: `make test`, `make lint`, `make down`, `make up`, `make failover-live EXPERIMENT=experiments/failover-live.yaml` (failover-live-b8c31f99f2fb, ~01:55-02:01 local), `make down`, `make up PROFILE=sim`, `make failover-check EXPERIMENT=experiments/failover.yaml` three times: stopped at the start (a check of mine, below), failover-576b813b6b4c (02:26-02:48, red, kept), failover-aa3c44493359 (03:11-03:34, green)
Result:
- **The done-when** (sim, P3.9b's burst at seed 6, 2 pods, affinity on; at 125 s the pod with the most live pins force-deleted with no grace, the ReplicaSet replacing it; retry-off is the replay as before P4.4):
  | run | variant | calls on the killed pod at the kill | retried | runs failed by the kill | completion | verdict |
  |---|---|---|---|---|---|---|
  | aa3c44493359 | retry-off | 4: 1 answered by it, 3 failed (2 cut streams, 1 gateway 503) | 0 | 3 | 27 of 30 (90.0%) | control |
  | aa3c44493359 | retry-on | 4: 1 answered by it, 3 retried once and answered on the other pod | 3 | 0 | 30 of 30 (100.0%) | passed |
  | 576b813b6b4c | retry-off | 4: 1 answered, 3 failed (1 cut stream, 2 gateway 503s) | 0 | 3 | 27 of 30 (90.0%) | control |
  | 576b813b6b4c | retry-on | 4: 1 answered, 1 retried and answered, 2 cut streams not retried | 1 | 2 | 28 of 30 (93.3%) | failed |
  0 runs failed on their deadline in any variant; the picker did not restart. In aa3c44493359's retry-on, the three retries were sent 8.3 s after the kill (the call failing ~3 s after it, as the kubelet's SIGKILL comes, then the 5 s backoff) and took 4.9, 12.3 and 22.1 s on the pod left with the load.
- **Live, real pods** (failover-live-b8c31f99f2fb; the go/no-go's 5 questions on sales.csv, seed 1, started at once, the kill at 10 s):
  | case | killed | signal in the agent's log | runs done | answers correct | call steps 1..n each once | saved steps unchanged |
  |---|---|---|---|---|---|---|
  | vllm | the vLLM pod holding all 5 pins | 5 `llm call retried`, all after a gateway 500 | 5 of 5 | 5 | yes | yes (0 saved at the kill) |
  | agent | the agent runtime's pod | 2 `run resumed` | 5 of 5 | 5 | yes | yes (1-2 saved at the kill) |
Notes:
- Decided while planning (the user, 2026-11-19, card 60): both failures, a vLLM pod's (the runtime retries the call) and the agent runtime's (the next runtime resumes the runs it left from Redis); one retry rule in `agent_runtime/retry.py` that the replayer imports, as it does the run tracker (D2): connection errors and 5xx answers, not the deadline (overload), not 4xx, not a body that is not a chat completion; same x-step and history; `agent.llm_retries` 2, `agent.llm_retry_backoff_seconds` 5 (P3.4's settle), every profile; replays retry by default (`replay.retry: true`), so results before P4.4 were taken without retry; the agent Deployment's strategy is Recreate, so every run still running in Redis when a runtime starts was left by a dead one; retries are log lines, no schema change (the UI's "retry 1" tag goes with P4.6); one task, one commit.
- The kill is a failure, not a drain: a plain delete runs P4.3's preStop drain. Kubernetes v1.36.5's kubelet (pod_workers.go, kuberuntime_container.go) gives a force delete at grace 0 1 s of preStop, then SIGTERM and SIGKILL 2 s later, on vLLM and the simulator alike.
- **The first green-looking runs hid two things, found reading the files:**
  - The replayer streams, to time the first token, and the agent does not. When a pod dies after a reply has started, the gateway ends the stream cleanly, with neither the token counts nor the `[DONE]` mark; the replay read that as a reply of another shape and did not retry it, so in 576b813b6b4c the retry lost 2 runs the agent would not have lost (in the live check its non-streaming calls got 500s, all retried). Decided with the user 2026-11-20: such a stream counts as a cut connection (httpx's RemoteProtocolError), retried; a `[DONE]` with no counts is still a reply of another shape. Asked as "no `[DONE]`"; narrowed while building to "neither counts nor `[DONE]`", since the counts come in the last chunk before it: a stream with them is whole, and no existing replay test changed. The simulator's stream ends with the counts then `data: [DONE]`, read with curl on the cluster. `experiments/failover.yaml` got a comment on the first run, so its hash changed and 576b813b6b4c's files stay.
  - The report placed a failed call by its run's pin, and a first call has none, so it missed calls on the killed pod (576b813b6b4c: 1 and 2 counted of 4 and 4), P4.3's limit. Decided with the user: a failed or retried call is placed by the plugin's last pick of its run and step before the kill, the pin only without one. Recomputed on 576b813b6b4c's files: 4 in each variant, as the table shows.
- **A race the live check passed but does not exclude:** in the agent case 4 runs were mid-way at the kill, 2 were resumed by the new runtime and the other 2 finished `done` on the dying one in the ~3 s before its SIGKILL. A force delete removes the pod from the API at once, so Recreate does not wait for the old container: a new runtime that started within those seconds could run a run twice. Here the new pod took longer, and no step repeated. A crash or an eviction keeps the pod in the API until it has gone, so Recreate waits then; only this check's kill opens the window.
- Live vllm case: all 5 runs were pinned to one pod (5 live pins against 0): their first calls share the system prompt and the CSV, so the default scorers sent them to the same pod. The kill came before any first call had answered, so "saved steps unchanged" had nothing to compare there; the agent case is the one that tests it.
- My own bug, the first sim try: the check of the cluster's profile read the agent's ConfigMap, and `make up PROFILE=sim` deploys no agent; it stopped before changing anything. failover.py now checks the pods' Helm release (the sim chart for sim, the vllm chart otherwise, with the profile's model section); failover_live.py keeps the ConfigMap check.
- Claude's choices while building (card 60's Built section): a run that fails after its last retry keeps today's error text (record.py and heldout.py match its start); the replay's retry line names when the failed attempt was sent, so the report places a retried call by its first attempt; failover.py keeps kubectl's message on an error, writes the picker's log before waiting for the replacement and the kill thread's traceback to the kept .log; a resumed call's gap runs from the last saved call's end on the wall clock, never below 0.
- Mutants: survivors got tests (the retry line's time, a control that never passes, a pick that is not a remap, a gap from the last of two saved calls, the chart and the model of the pool check); a `final_answer` guard in the rebuilt repeated-call set was dead (a running run's history holds none) and was removed; skipping an invalid saved call is an equivalent mutant (its key can never match a valid call).
- Spec changes to existing tests, fixtures only, no assertion changed: `make_config` in test_agent_loop.py and test_app.py (`retry=NO_RETRY`), test_replay.py's tiny profile (the retry keys), RunRecord's new `seed` in test_app.py, test_store.py and test_record.py, the fake pipelines in test_store.py and test_record.py (`srem`, which every save now sends).
- `make test` once timed out one UI spec (chat-list-toggle, 5 s, with every spec slow: environment 49%); P4.4 touches no UI file. Not rerun here.
- One seed, one kill per variant; 3 lost runs is a small number. For P4.5: while the agent runtime restarts, its remaining work drops to 0 and comes back with the resumed runs, a dip KEDA sees. For P4.6: the demo profile has one vLLM pod, so "kill pod" belongs on real. Size: ~3,600 changed lines with tests, over PLAN rule 1's rough 200, as P4.1-P4.3.

### 2026-11-19 · P4.3 · green (a scale-down during a replay interrupted no run with the drain on; on real pods without it, 2 runs)
Command: tests first (Claude: `make test`'s Python and Go parts, 2178 Python tests, `make lint`; 28 changes to rule lines in the waiter, the charts and the report: 26 failed a test, 1 hung the test that waits for a pin (caught, slowly), 1 survived, a redundant branch in the metrics parser, removed) · the user: `make down`, `make up PROFILE=sim`, `make drain-check EXPERIMENT=experiments/drain.yaml` (drain-4bf3d23011e9, ~18:50-19:20 local), `make down`, `make up`, `make drain-check EXPERIMENT=experiments/drain-real.yaml` (drain-real-7aea5343e5d1, ~21:08-21:38 local)
Result:
- **The done-when** (the Deployment scaled down by one partway through the replay, the pod with the most live pins removed first; drain-off is the pods as before P4.3):
  | run | variant | calls running on the removed pod at the scale-down | interrupted runs | deadline-only failures | answered by it after the settle | pod gone after | verdict |
  |---|---|---|---|---|---|---|---|
  | sim, burst seed 6, at 125 s | drain-off | 4, 0 failed | 0 | 0 | 0 | 13.6 s | control |
  | sim | drain-on | 4, 0 failed | 0 | 0 | 0 | 17.4 s | passed |
  | real 2 -> 1, demo trace, steady seed 1, at 45 s | drain-off | 1 counted (2 by the picker's log), 1 failed | 2 | 0 | 0 | 33.5 s | control |
  | real | drain-on | 1, 0 failed | 0 | 0 | 0 | 15.8 s | passed |
- Real, drain-on: run-20dac356bd80-3's step 1 ran on the removed pod from 4.8 s before the scale-down to 3.7 s after it and was answered; its step 2 went to the other pod as a remap. The pod was gone 15.8 s after the scale-down: that call, the 5 s quiet time, then vLLM's exit. 48 calls, 0 failed.
- Real, drain-off: both calls on the removed pod failed with `ReplyError('the stream ended without the token counts')`, vLLM v0.31.0 aborting them on SIGTERM: run-212a1dcd6a4b-2's step 3 (sent 5.5 s before) and run-20dac356bd80-3's step 1 (sent 5.8 s before); the picker's log names that pod for both. 46 calls, 2 failed. The pod took 33.5 s to go, past its 30 s grace.
- Sim: 252 calls, 0 failed in both variants. The simulator's own SIGTERM drain (30 s, llm-d-inference-sim v1.0.0) saved the 4 calls in the control too, as the card expected, so the sim cannot tell the two variants apart; the real run is the evidence. With the drain the pod went 3.8 s later (13.6 against 17.4 s), about the quiet time.
- No new run reached a removed pod: 0 calls answered by it after the settle in all four. Its pinned runs moved, as planned: sim 3 of 4 remapped in both variants (the fourth, hotpotqa-83-9, sent no later step), real drain-on 1 of 1. The picker did not restart in any variant.
Notes:
- Decided while planning (the user, 2026-11-19, card 59): the drain guarantees that the calls on the pod finish, not that its runs do. llm-d-router v0.11.0 drops a pod from its pool at its DeletionTimestamp, before any preStop hook, so pinned runs move at once and lose their cache whatever the pod does; the draining mark is Kubernetes' own deletion time. One waiter for both pod kinds: a Go program built into the picker's image (the simulator's image has no shell), copied in by an init container and run as the preStop hook. It reads the pod's own `/metrics` until running plus waiting have been 0 for `drain.quiet_seconds` (5), or `drain.timeout_seconds` (120, the call deadline) pass; a failed read counts as busy. The grace period is the timeout plus an exit margin (vLLM 30 s, sim 35 s). The scale-down is the script's, the busiest pod given the lowest pod-deletion-cost; a sim run plus a short real run at 2 -> 1.
- Claude's choices: `drain.enabled` is true in every profile, off only in the control; the pod removed is the one with the most live pins in the picker's log (P3.4's choice), not the most calls by its `/metrics` as first planned, to avoid a third copy of the count parser (card 59 says why). A drained variant passes with a call running on the removed pod at the scale-down, no interrupted run and none answered by it after the settle.
- **Report limit, found reading these files:** a failed call names no pod, and the report places it by its run's last answered call, so a run's failed first call is not counted as running on the removed pod (the control above: 1 counted, 2 by the picker's log). The interrupted runs count both. A drained variant whose only calls on that pod were failed first calls would print void instead of failed; make drain-check exits 1 either way. Reading the picker's picks would count it; not changed.
- Found outside the task, not fixed: comments and 120 s timeouts still assume a 30 s grace period (`infra/down.sh`, `UNINSTALL_TIMEOUT` in `experiment.py`, `POD_GONE_TIMEOUT` in `pod_removed.py`, which P4.4 reuses; `priority_check.py`'s comment, its timeout 900 s). Idle pods drain in ~5 s, so nothing broke here; a busy pod can now take up to 150 s. The waiter counts a refused connection as busy, so a real pod deleted while vLLM still loads waits the full 120 s; counting refused as idle would avoid it.
- For P4.5: a draining real pod keeps its GPU slot until it exits, so a scale-up during a drain waits for it. For P5.2: a draining pod is still in the pod series; `kube_pod_deletion_timestamp` tells it apart. P4.1's unexplained ~50 s before a fresh pod's engine counted its calls did not show here.
- Spec change to an existing test: `test_autoscale.py`'s `real_pod_values`, "what make vllm-deploy hands the chart", gained the drain section and the waiter's image that make vllm-deploy now passes. No assertion changed.
- One seed per profile, one scale-down each. Size: ~2,350 changed lines with tests, over PLAN rule 1's rough 200, as P4.1 and P4.2.

### 2026-11-19 · P4.2 · green (with warm-up on, every run's first call while a pod was new went to a new pod; off, 6 of 14 went to the old one)
Command: tests first (Claude: `make test`'s Python and Go parts, 2096 Python tests, `make lint`; 31 changes to rule lines in the plugin and the report, each failed a test, two only after a case was added: a Ready condition of Unknown, and calls at a window's two edges) · the user: `make down`, `make up PROFILE=sim`, `make picker-image`, `make experiment NAME=warmup` (warmup-0145e4a3b1a5, ~14:40-15:08 local), `make warmup-report RESULT=experiments/results/warmup-0145e4a3b1a5`
Result:
- **The done-when, from the report** (P3.9b's sim burst at seed 6, KEDA on remaining work, affinity on in both, warm-up the only difference; 252 calls each, 0 failed):
  | variant | pods added | first calls while a pod was new | to a new pod | to the old one | of them with no new pod with room |
  |---|---|---|---|---|---|
  | warmup-off | 3 | 14 | 8 | 6 | (not judged) |
  | warmup-on | 2 | 14 | 14 | 0 | 0 |
- Each added pod got its first call 2.9-17.1 s after its Ready time. With warm-up off one pod (b78kn) saw a first call go elsewhere after it turned Ready, to nhq8v, another new pod; with it on, none did.
- The pod watch works on the live picker: each variant's picker log has a `Pod ready` line for every vLLM pod with its Kubernetes Ready time, and the warmup-on log 14 `reason: warmup` lines, 0 `warmup-full`.
- Run completion, one seed (autoscale summary): warmup-on p50 56.6 s against 41.8 s, p95 142.5 s against 140.0 s, total run time 1457.5 s against 1383.9 s (+5.3%); idle pod-minutes 6.0 against 8.9; time to capacity 140 s in both.
Notes:
- Decided while planning (the user, 2026-11-19, card 58): a pod is new by its Ready condition's lastTransitionTime from Kubernetes, read through llm-d-router v0.11.0's own Pod watch (the plugin is a datalayer Registrant on k8s-notification-source; the picker's Role already lists and watches pods, and k8s.io/apimachinery was already required); every pod in its window, not only the newest, as KEDA adds several at once; a window (`routing.warmup_seconds` 120, one gap between bursts) and a room cap (`routing.warmup_queue_threshold` 1); affinity on in both variants.
- Claude's choices: a first call is one with `x-step` 1 and no pinned candidate, so warm-up needs no affinity; all pods new (right after `make up`) or none new changes nothing; a pod with no Ready time known counts as old; while pods are new warm-up decides first calls, the least-work and least-context rules only when none is; the Ready times are logged whatever the flag, so the warm-up-off variant has them for the report.
- **Finding: each burst went whole to one new pod.** With warm-up on, the 5 runs of the burst at 249 s all went to lx6fp, and those at 373 s all to kw2cx, while the old pod kcfmm took no first call from 211 s to 454 s. The room cap reads each pod's waiting queue as the picker last read it (every 50 ms), and a burst's calls arrive within one read, so it never fired (card 58 states this limit). That is the likely cause of the worse p50, not shown: one seed, and warm-up-on ended with 3 pods where warm-up-off had 4 (KEDA's later steps differed; both first scaled at 70 s). Counting the calls warm-up sent and not yet seen in the metrics, as P3.6 counts a group's calls in flight, would spread a burst; not built. P4.5 and P5.2 measure warm-up's effect on completion.
- Not shown: real pods, whose first call is slow (14.3 s median TTFT, folded into the simulator's 140 s startup) and where P4.1 saw a fresh pod take ~50 s to count its calls; warm-up sends new runs into exactly that. P4.5 runs real 1<->2.
- `make warmup-report` first had only `loadgen` on its path and failed on import (it reuses `pod_removed.picker_lines`, which pulls in the replayer); fixed to `agent:loadgen` before the run. The tests had both paths.
- Spec changes to existing tests: the plugin's config gained two required keys, so `plugin_test.go`'s parameter helpers and `test_routing_values.py`'s profile fixture and expected parameters carry them. No assertion was weakened.
- Size: ~1,450 changed lines with tests, over PLAN rule 1's rough 200, as P4.1.

### 2026-11-19 · P4.1 · green (a last step went ahead of six waiting first steps with priority on, of none with it off)
Command: tests first (Claude: `make test`'s Python and Go parts, 2066 Python tests, `make lint`; 23 changes to rule lines over three rounds: 2 survivors were redundant code (a step-0 guard, a fallback for a pod name vLLM never sends late), removed; 2 showed missing cases (a stray call in an engine, a preempted filler), added; all caught after) · the user: `make lint`, `make down`, `make up`, then `make priority-check PROFILE=real` four times (the last 13:06-13:16 local), each through the gateway and the picker built from `gateway/`
Result:
- **`priority-check: passed`**, on one real pod (vllm-6cbddb6859-26kjm), the adapter's model, prompts of 1,752-1,753 tokens (the KV cache of 4,384 tokens holds two), 150 tokens each:
  | mode | queue when the finisher went (running, waiting) | fillers waiting at its send | of them served after it | finisher's first byte after its send |
  |---|---|---|---|---|
  | priority on | (2, 6) | 3, 4, 5, 6, 7, 8 | all six | 31.8 s |
  | priority off (plugin on, the control) | (2, 6) | 3, 4, 5, 6, 7, 8 | none | 81.7 s |
- With priority on, the finisher took the first free slot, beside filler-3: its first byte came 1.8 s before filler-3's, and fillers 4-8 followed two at a time. With priority off it came in the fourth pair, after filler-7. So the picker's rewritten body reaches vLLM through agentgateway v1.6.0 (D3's spike), and vLLM v0.31.0 orders its queue by it.
- The profile's routing and both pods came back at the end (`set-routing: config/real.yaml is serving`, `deployment "vllm" successfully rolled out`).
Notes:
- Decided while planning (the user, 2026-11-19, card 57): the picker's plugin writes the priority in PreRequest, behind `routing.priority`, through llm-d-router v0.11.0's `MutatePayloadMap`, with `propagatePriority` left off (on, it would write the InferenceObjective's one priority over it). Priority = arrival in Unix ms + `priority_aging_seconds` × (expected − step) / expected, 0 past the expected steps; lower first. Aging as a deadline: no call is overtaken by one arriving more than the aging after it, proven by a property test over 10,000 random pairs, not by this check, since vLLM cannot raise a queued call's priority. First guess 30 s, about one median real run. `model.scheduling_policy` is priority in real, real-plain and demo and fcfs in sim; the rule on an fcfs profile is refused by `routing-values.sh` and `make experiment`, since vLLM answers 400 to any priority but 0 there.
- Claude's choices: every call gets a priority, also one without `x-run-id` (set-routing's probe, smoke), since vLLM reads a missing one as 0, ahead of everything; a call without the headers gets the whole aging. A body the picker did not parse into a map keeps vLLM's 0 and a "Priority not written" line.
- With the rule off every call is 0, so the waiting queue is first come, first served as before; under KV pressure vLLM now preempts the latest arrival instead of the last scheduled call. P2.8 calibrated on fcfs; not rerun.
- **Three tries before the pass, each the check's fault, not the rule's** (rule 8: stopped after each from the second on and asked the user):
  - First try: crash, `KeyError: system_fingerprint`. vLLM v0.31.0 names the pod on the last chunk only (`chat_completion/serving.py`); the check now reads it there.
  - 11:48-11:55, on two pods after `make down`, `make up`: FAIL by the check's verdict. Priority on, the finisher went ahead of fillers 3, 4 and 8 but not filler-2; off, after all. Prometheus showed pod 26kjm's engine counted no call for ~50 s after the fillers were sent, then running 2 and waiting 3 in one scrape: all five reached it together, and vLLM started the finisher and filler-2 at once. The check had counted filler-2 as waiting for having no first token. Since then the finisher goes only once the pods' own `/metrics` show every filler running past its first token, waiting or ended (the user's choice).
  - ~12:16: no queue formed in 180 s, no finisher sent. One pod got its fillers ~15 s before the other, and a call counts as running ~10 s before its first token, so the two pods' queues never stood at once. Since then the check scales vLLM to one pod and back (the user's choice).
- Finding, for P4.3-P4.5: right after `make up` a pod took ~50 s before its engine counted the calls sent to it, while the other took 12 s; the delay is between the client and the engine, and its place is not known.
- Spec changes to existing tests: the plugin's config gained a required `priorityAgingSeconds`, so `plugin_test.go`'s JSON helpers and one least-work factory test, and `test_routing_values.py`'s profile fixture and expected parameters, carry it. No assertion was weakened.
- What this does not show: any effect on run completion or first-token time under a replay; P5.1's ablation measures it. One pod, one seedless check. The simulator has no priority scheduling, so the rule has no sim result.
- Size: ~1,260 changed lines with tests, over PLAN rule 1's rough 200, as P3.3 and P3.4.

### 2026-11-19 · Gate 3 · green with stated limits (closed from the existing results, no rerun)
Command: none new. The gate is read from the Phase 3 entries below (decided by the user, 2026-11-19); `make test` and `make lint` are the user's run before the `gate-3` tag
Result:
- **Every routing rule except priority passes its tests and a replay** (PLAN.md's Gate 3 line):
  | rule | task | tests | replay |
  |---|---|---|---|
  | the self-built picker picks as upstream's | P3.1 | `go build`, `go test`, image diffed against upstream's | sim, three variants: hit rate 0.892 inside upstream's 0.891-0.892, moved steps 2 of 243 in all three, pod switches 0.282 inside 0.279-0.295 |
  | plugin skeleton, one flag per rule | P3.2 | `gateway/runrouter` tests, `test_routing_values.py` | sim: the picker loads `thesis-run-router`, 15 of 15 calls through it, the switch works both ways |
  | task affinity | P3.3 | table-driven `plugin_test.go` | real, one order (247bb2ccf91c): 0 of 243 later steps moved (default 44), 0 failed; hit rate is the limit below |
  | pod removed, runs remapped | P3.4 | the removed-pod cases | sim (346f89bc516e): the pod with the most live pins deleted, its 2 runs remapped, 0 of 126 calls after the settle failed |
  | overload guard | P3.5 | `overload_test.go`, spike vs sustained | sim: 12 spills on burst, every one over the threshold, 0 remaps on short spikes; a sustained remap shown by the tests only |
  | parallel calls | P3.6 | the parallel-group cases | sim: 28 spills on burst-fan-out and 1 on steady-fan-out, every one over the threshold, each run's next call back on its pin |
  | burst replay against default | P3.7 | (the rules above) | real, both orders, GPU log: 4 × 357 calls, 0 failed; first-token p95 not worse; run-completion p95 is the limit below |
- **KEDA scales on remaining work** (P3.9b, sim burst, 3fb2040041ef): 1 → 4 → 5 pods, 252 calls, 0 failed. Remaining work passed its target at 125 s, the queue at 130 s, spec replicas rose at 140 s, one 15 s HPA sync later: card 45's second branch, the numbers and the cause. P3.10 repeated it beside KEDA on the queue: alike within noise on completion, remaining work asking for fewer pods (4-7 against 8) at 31-56% fewer idle pod-minutes, one seed each.
- **Stated limits, both for chapter 6 and P5.1:**
  - P3.3: affinity's hit rate 0.807 against default's 0.821, both inside default's four-run range 0.794-0.836, so no gain shows overall. Run by run, affinity was higher in 12 of the 15 runs default moved a step in; the overall rate lost on one collision of two long runs pinned to one pod over its KV limit.
  - P3.7: the plugin's run-completion p95 426.48 s against default's 405.77 s, 5.1% over against a 5% tolerance, worse in both orders (+7.3%, +2.6%), while the host swung 11-21% between files. Its first-token p95 was lower (47.88 s against 49.54 s).
Notes:
- P3.7b, a rule that would make the plugin finish runs faster, closed red (neither least_work_first nor least_context_first faster in both orders); every rule is off in the profiles since then. Its findings (KV admission, GPU starvation between the pods, 20% spread of default alone across files) go to P4.9-P4.12 and P5.1.
- P3.10, P3.11 and P3.13 slipped past 15.11 as PLAN.md allowed and closed between 2026-11-17 and 2026-11-19; none is on Gate 3. P3.12 closed on 2026-11-17.
- Not covered by this gate: priority (P4.1), and every claim at more than one seed. P5.1 repeats the routing comparisons in both orders with a GPU log.

### 2026-11-19 · P3.13c · green (steps under each answer, the cluster panel beside the chat behind a toggle)
Command: tests first (Claude: 218 UI specs, `make lint`; 15 changes to rule lines, each failed a spec; headless Chrome screenshots against a throwaway mock app backend, not kept in the repo) · the user: card 52's done-when (`make test`, `make lint`, `make down`, `make up`, `make app-forward`, `make ui PROFILE=real`, the browser check of PLAN.md's P3.13 row)
Result:
- The user: "its good". The full output of `make test`, `make lint` and the browser check was not handed to Claude.
- Claude's side: 218/218 UI specs (24 new: saved answers 12, the panel toggle 3, the layout 3, the top bar 2, saved step cards 3, the chat screen 1), `make lint` green. Screenshots at 1366 px with the chat list and panel each shown or hidden: three columns fit (list 240 px, panel 400 px), three step cards per row; the login screen was not screenshotted.
Notes:
- Decided while planning (the user, 2026-11-19): one task, no split. The panel moved from app.ts into the chat screens as their third column (chat list | chat | panel), so the login screens have none; the top bar's Cluster button beside Chats shows or hides it, remembered per browser like the list. Saved steps from `GET /runs/{id}` lack `run_id` and `expected_steps`, so `run-view.ts` gained `savedStepCards` on the fields both share. The answer whose run just ended opens with its steps; every other answer, and all of them after a reload, start folded. UI cohesion stays in Phase 6.
- Claude's choices: the steps are read on the first expand only (run and calls together); a 404 says in one line that the steps are no longer kept, with no TTL number since the UI does not know it, and is not asked again; any other failure says the steps could not be read and is tried again on the next expand; calls that fail leave the cards without badges. A run whose event stream was lost also counts as just ended. Live and saved steps share one grid (`chats/step-grid.ts`). Hiding the panel removes it, so it stops polling `/cluster`.
- Known limit: P2.6c's warning ("No tool result backs this answer") needs the steps, so on a saved answer it shows only once expanded; since P3.13b a saved answer had shown none.
- Two existing chat-screen specs gained an expectation for the run read of the answer that now opens on its own; a spec change for the new behaviour, nothing weakened. `ui/icon.ts` gained the design system's `pods` icon for the Cluster button, outside the files agreed at planning.
- The design system README's "the panel never collapses" gives way to D14's toggle; the README is not edited.

### 2026-11-19 · P3.11 · green (the cluster panel's numbers match Grafana's during a real burst replay)
Command: tests first (Claude: `make test` 2014 Python + Go + 22 training + 194 UI specs, `make lint`; 14 changes to rule lines, 12 failed a test and the 2 left were redundant code, removed) · the user: `make test`, `make lint`, `make down`, `make up`, `make app-forward`, `make ui PROFILE=real`, `make grafana`, `make replay TRACE=experiments/results/traces/convert-apb-ca5fc26bbb1d-cd81f326aece.jsonl PATTERN=burst PROFILE=real OUT=experiments/results/replays/p3-11-panel-burst.jsonl` (started ~01:53 local), the panel beside Grafana's "vLLM pods" dashboard while it ran
Result:
- The user: the panel's numbers matched Grafana's (each pod's waiting count against "Queue length", the remaining work against the new "Remaining work" panel) and the panel looked fine. No screenshot taken.
- Replay: 154 calls, 7 failed, all step 2 of runs 2-8 and all within one minute (00:54 UTC); the runs after it went through on both pods. `make replay` exits 1 on any failed call.
- Before building, Claude checked the seven instant queries on the live cluster (Prometheus API through the kubectl service proxy): phase, ready and `kube_pod_deletion_timestamp` per vLLM pod, the queue and running sums by pod, `sum(thesis_remaining_work)`, `sum(thesis_active_runs)`; all answered.
Notes:
- Decided while planning (the user, 2026-11-18): the panel fills app.ts's existing right column, shown only to a logged-in user (P3.13b had removed the card's first host, `run-screen.ts`); the UI polls at `monitoring.scrape_interval_seconds`, sent in the payload and in the 503, so there is no `app.cluster_poll_seconds`; the same number is the Prometheus timeout. Claude's choices: a pod being deleted is draining (until P4.3's drain), phase Failed or Unknown failed, Ready ready, anything else starting; a pod without a vLLM series yet has null queue and running, shown as a dash; no active runs is 0 (the replayer exports no series then, P3.8); the pod list comes from kube-state-metrics, `pod=~"vllm-[a-z0-9]+-[a-z0-9]+"`, which leaves out the picker's `vllm-pool-epp-*` pod; with no interval known (the app backend down from the first read) the panel stops and says to reload. The design's PodCard and RemainingWork kept to name, state, running · waiting and the number: no KV, hit rate, notes or sparkline.
- `create_app` takes the Prometheus reader, so the existing app tests pass one that refuses any query; no test was weakened. httpx was already pinned (P3.12b), so `versions.md` is unchanged.
- Finding, for P4.4 and P4.5 (not P3.11's code): the 7 failures were the picker's restart. Its 1 s gRPC readiness probe failed 11 times from its start during `make up` (vLLM loading), then liveness failed 3 times under the replay and the kubelet killed it; while it drained (NOT_SERVING) and restarted, agentgateway's ext_proc, set to fail closed, answered 500 ("no healthy backends"). The VM was at 90% memory, the node at 30% CPU, each vLLM pod ~1.2 cores. Like P3.9a's KEDA leader-lease loss: the host starves small control-plane pods while vLLM works.
- Left untracked: `experiments/results/replays/convert-apb-ca5fc26bbb1d-cd81f326aece-burst-1.jsonl.partial`, from an earlier replay that stopped; not this task's.

### 2026-11-18 · P3.13b · committed (d91af6f); the user's done-when output not recorded
Command: tests first (Claude: 184 UI specs with `ui/vitest-base.config.mts`, `make lint`; 8 changes to rule lines each failed a spec) · the user: card 51's done-when (`make test`, `make lint`, `make down`, `make up`, `make app-forward`, `make ui PROFILE=real`, the browser check), then the commit
Result:
- Claude's side: 184/184 UI specs with the cluster up, plain `ng test` included, and a stale-cache check (a deliberately broken spec fails, then passes once reverted). `make lint` green.
- Browser, the user, before the commit: runs went through the chat and the model's answers were correct. The full done-when output (make test, reload keeps history, second question still uses the CSV, the list toggle) was not handed to Claude; the commit was made on it.
Notes:
- Decided while planning (the user, 2026-11-18): the chat list is a left column inside the chat screens, toggled from the top bar and remembered per browser; a chat is created on its first send, titled with that message, and a refused first message (422) keeps the chat for the next send; the running answer shows RunScreen's header, step cards and waiting answer, replaced by the saved answer on end; the steps come back on expand in P3.13c; `make test` runs the UI specs.
- Found while building: with the cluster up, the full UI run's 15 vitest workers were killed (about 1 GB free), and vitest's on-disk module cache ran specs against an earlier build, so a broken change passed and a clean one failed. `ui/vitest-base.config.mts` caps workers at 4 and turns that cache off (`angular.json` runnerConfig).
- The chat list's width, 240px, has no token in `docs/design-system/tokens.json`; D14 not edited.
- Runs are slow (~270 ms per generated token on the real profile: eager mode, LoRA, two pods sharing the GPU); a measuring-only CUDA-graphs spike is placed after P3.13c, before P4.7 (the user, 2026-11-18).
- Stray files `404`, `run,`, `repeat` at the repo root came in with f8b8f62; reported, not touched.

### 2026-11-17 · P3.13a · committed (87c045a); the user's done-when output not recorded
Command: tests first (Claude: 153 UI specs, run per folder, `make lint`; 7 changes to rule lines each failed a spec) · the user: card 50's done-when, then the commit
Result:
- Claude's side: 22 new specs in `ui/src/app/auth/` (the guards' three cases, a wrong password's message, a 401 returning to /login, the backend's 422 detail shown as sent); 153 UI specs and `make lint` green.
- The browser check's output (register, log in, log out) was not handed to Claude; the commit was made on it.
Notes:
- Decided while planning (the user, 2026-11-17): register logs in at once and opens /; the top bar shows Log out only; New task is hidden when logged out. `GET /auth/me` once on start; no token storage, the cookie is HttpOnly.
- Password length (the user, 2026-11-18): first 15 (NIST SP 800-63B-4 for a single factor), then 8 so a password is quick to type during the demo; `app.min_password_length` 8 in all four profiles, no composition rules, the profile comment says it is below NIST's 15.
- `make test` ran no UI specs then; card 50's done-when added `(cd ui && npx ng test --watch=false)`. P3.13b moved the UI specs into `make test`.
- The browser devtools' `<illegal path>` message is the Angular dev server's `com.chrome.devtools.json` naming a WSL path; harmless.

### 2026-11-17 · P3.12b · green (a chat message through every layer; the app passes a run's detail, calls and events to its owner only)
Command: tests first (Claude: the 105 app tests, ruff and mypy on `app/` passed as built; 11 changes to the rule lines each failed a test) · `make down`, `make up` (profile real) · `make smoke` · `make app-forward`, then card 49's curl block in a second terminal (register and log in ana, create a chat, send "What is 7 times 8?", read the chat, `curl -N` the run's events through the app; register and log in bob, read ana's chat and run)
Result:
- `make smoke`, every line `ok`, now through the app backend: `ok pods: vllm 2/2 inference-gateway 1/1 vllm-pool-epp 1/1 redis 1/1 agent 1/1 app 1/1`; `ok app: chat 1 of smoke-8b6c55ccc0fa@smoke.invalid, run run-8be201cbf293 (What is 7 times 8?, seed 7) done in 42 s, answer: 7 times 8 is 56.`; `ok app: GET /runs/run-8be201cbf293 through the app answers status done`; gateway 2 lines with steps [1,2] on one endpoint, 2 picks, Redis `done` at step 2, a Prometheus sample for both vLLM pods.
- Card 49's block: chat 4, run `run-e385ec0bf259`. The first read of the chat found the reply `running` with that run_id. The events stream through the app sent `run`, step 1 (calculator `7*8` → 56), step 2 ("7 times 8 is 56."), `end` (`done`, 2 steps, 0 invalid calls, 5829 ms), then closed by itself. bob's `GET /chats/4` and `GET /runs/run-e385ec0bf259`: 404 and 404.
Notes:
- Decided while planning (the user, 2026-11-17): a message may carry run-request.v1's `seed`, sent with its run only and not saved, so smoke keeps its seeded answer; the events stream is read with an async httpx client with no read timeout (connecting keeps `app.runtime_timeout_seconds`), so no new config key. Claude's choices: the owner check is a dependency (off the event loop, its connection closed before the stream starts); the stream is passed on as bytes as they arrive, with its `content-type` and `cache-control`; a runtime that drops mid-stream ends it after what it sent, with a `run events dropped` warning carrying the run-id; a run the runtime no longer has stays its 404, and a runtime that cannot answer is 502. The owner check has no `role = 'assistant'` condition, since only assistant rows ever hold a run_id.
- Smoke reaches the app by its pod IP, like the agent before. The session cookie is Secure (`app.cookie_secure`), and curl neither keeps nor sends a Secure cookie over plain http to a pod IP, so smoke reads the token from the login's `Set-Cookie` and sends it by hand. Each smoke run leaves a `smoke-<hex>@smoke.invalid` user and its chat in the app's database; `make reset-app` clears them.
- The smoke run took 42 s for 2 calls, the manual one 5.8 s. The smoke run was the first run after `make up`, so the extra time is most likely the pods' first requests; not measured further.
- The first try of card 49's block failed in the shell, not in the app: the expected results were written as `-> ...` after the commands, and pasted whole they became arguments. The block now has them as `#` comments; the rerun above used it.
- Not changed here, outside card 49's files: the Makefile's comment on `smoke` still says "agent answer"; the UI's `/api` proxy still goes to the agent until P3.13; `make agent-check` still calls the agent directly.

### 2026-11-17 · P3.10 · green (after the review's fixes: remaining and queue on the sim, CPU on real 1↔2 scaling on the replay's own load)
Command: the fixes below (tests first; 343 tests in `loadgen/tests/test_autoscale.py` and `test_experiment.py` and lint on the changed files passed as built) · `make down`, `make up PROFILE=sim` · `make experiment NAME=autoscale-sim` (hash 4dab13427b51) · `make experiment NAME=autoscale-sim-fan-out` (dc3f5b1ee9a0) · `make down`, `make up` · `make experiment NAME=autoscale-real` (e9c2b238ac4f) twice, laptop idle: once with the HPA installed right after the warm-up (files in `experiments/results/p3-10-cpu-lag/`), once with the wait for a quiet CPU reading. Then Claude, read only: the summary, autoscale and CPU CSVs, the meta files, the replay lines, the vLLM logs. Series times are seconds from the experiment clock just before the replay
Result:
- **Summary** (`<stem>-autoscale-summary.csv`; no variant was scaled before its replay):

  | Replay | Variant | Spec replicas | Time to capacity | Run time p50 / p95 | Makespan | Runs per min | Idle pod-min | Failed runs |
  |---|---|---|---|---|---|---|---|---|
  | sim burst | remaining | 4 at 135 s, 5 at 255 s | 145 s | 40.0 / 144.7 s | 376.1 s | 4.15 | 9.1 | 0 of 26 |
  | sim burst | queue | 5 at 135 s, 8 at 250 s | 140 s | 39.0 / 145.6 s | 376.1 s | 4.15 | 14.9 | 0 of 26 |
  | sim fan-out | remaining | 2 at 60 s, 4 at 135 s, 6 at 250 s | 140 s | 57.1 / 186.0 s | 382.7 s | 4.08 | 9.7 | 0 of 26 |
  | sim fan-out | queue | 3 at 90 s, 7 at 135 s, 8 at 150 s | 140 s | 49.2 / 180.5 s | 376.1 s | 4.15 | 19.0 | 0 of 26 |
  | real burst | cpu | 2 at 35 s | 145 s | 290.4 / 471.2 s | 621.1 s | 2.41 | 0.33 | 1 of 26, not interrupted |

- **Crossings.** Burst: remaining work passed its target at 60 s (remaining variant) and 55 s (queue variant), the queue at 125 s and 120 s; both scaled at 135 s, so neither scaled before the queue passed. Fan-out: remaining work passed at 55 s in both; the remaining variant scaled at 60 s, before the queue passed at 80 s; the queue variant scaled at 90 s, after the queue passed at 75 s. Real: remaining work and the queue passed at 125 s; CPU scaled at 35 s.
- **CPU on real pods, final run.** The wait found the pods' CPU quiet 27 s after the warm-up. The HPA read 12% at 5-30 s, while the replay's first run was already calling from 3.1 s, then 98% at 35 s, and 93-111% to the end (144 samples, none blank); spec went to 2 at 35 s, Ready at 180 s. 251 calls, 1 failed: `tau2_airline-764-7` step 3 at 206 s timed out at the 120 s deadline, on the one pod with up to 14 calls waiting; no scale-down, so not interrupted. No `ERROR` or `Traceback` in either vLLM log.
- **The lagged run** (`p3-10-cpu-lag/`, HPA installed at once after the warm-up): the HPA read 95% at 5-15 s and 12% at 20-30 s, while a call was running, and spec went to 2 at 5 s: the warm-up, read late. 252 calls, 0 failed, p50 170.9 s, p95 430.0 s, capacity 145 s, idle 0.33 pod-min.
Notes:
- **The CPU HPA reads the pods about 30 s late.** metrics-server's samples on this cluster span windows of 17-32 s at a 15 s resolution, and the HPA syncs every 15 s. Installed right after the warm-up, it scaled on the warm-up 5 s into the replay; installed only once a sample wholly after the warm-up was under target, it read the replay's first ~30 s as idle and scaled at 35 s. The series cannot see this on its own, since both started at 1 pod; the CPU HPA CSV can. So a CPU HPA's reaction time here is its metric pipeline's lag plus one sync, and it still scaled 90 s before remaining work or the queue passed their targets, because one busy pod reads ~100%.
- **Remaining work against the queue, one seed each.** As the first runs: on the burst both reacted in the same scrape and capacity was the simulated cold start (140-145 s); on fan-out remaining work scaled 30 s earlier than the queue and before the queue passed its target. Completion does not follow: today the queue's p50 is lower on both (by 1 s on the burst, 8 s on fan-out), in the first runs remaining work's was (by 2 s and 4 s), so within P3.7c's ~20% noise. What repeats in all four pairs, first runs and these: remaining work asks for fewer pods (4-7 against 8) and costs 31-56% fewer idle pod-minutes. The thesis risk P3.9b named holds: on bursty traces the signals differ in pods paid for, not in completion time.
- **Real run-to-run spread.** Three idle real runs of the same replay gave run time p50 228.3 s (first), 170.9 s (lagged) and 290.4 s (final), and makespans 635.9, 600.8 and 621.1 s. The scale-up came at different times in each, but the spread is wide enough that P4.5 needs repeats before comparing autoscalers on real pods.
- **Clock jumps:** 13-16 per sim replay today (0 yesterday) and 24 on real. Idle pod-minutes and interrupted runs now use `ts_start`, the clock Prometheus stamps with, so the jumps no longer move them; completion and makespan stay on D9.
- **Not recorded:** `vmstat` beside the final real run; no file was written in either try. The lagged run's terminal showed swap at ~780 MB near its end.
- **Host trouble, not in any result:** `make up` failed twice on WSL's DNS resolver (`Could not resolve host: github.com` in `install-gateway.sh`, and a lookup timeout on `nvidia.github.io` in `install-k3s.sh`), and once the experiments ran on the half-built cluster and stopped at the routing switch (`services "inference-gateway" not found`) before writing anything. Each `make up` that got through was clean.
- The closing `experiment: wrote ...` line still does not name `<stem>-autoscale-summary.csv`; cosmetic, not fixed.

### 2026-11-17 · P3.10 · first runs (before the review's fixes; files in `experiments/results/p3-10-before-review/`): done-when met, two of the real run's summary numbers invalid
Command: the CPU request, measured 2026-11-15: `kubectl scale deploy/vllm --replicas=1`, a burst replay at seed 6 (`experiments/results/replays/p3-10-cpu-burst-1pod.jsonl`, 252 calls, 0 failed) with `kubectl top pod` every 15 s beside it (`experiments/results/p3-10-cpu-top-1pod.txt`) · `make test`, `make lint` (green at the build, 2026-11-16; no code changed since) · `make down`, `make up PROFILE=sim` · `make experiment NAME=autoscale-sim` (hash 4dab13427b51) · `make experiment NAME=autoscale-sim-fan-out` (dc3f5b1ee9a0) · `make down`, `make up` · `make experiment NAME=autoscale-real` (e9c2b238ac4f), first with the laptop in use (stopped, files kept), then after a restart with the laptop idle and `vmstat -t -w 5` beside it (`experiments/results/p3-10-before-review/autoscale-real-vmstat-2026-11-17.txt`). Then Claude, read only: the autoscale, CPU and summary CSVs, the meta files, the vLLM logs, the GPU log, `vmstat`. Series times are seconds from the experiment clock taken just before the replay, about 2 s before the replay's own zero
Result:
- **CPU request.** 58 `kubectl top` samples between the first call and the last reply: median 1174m, middle half 1171-1176m. A loaded pod sat at a flat ~1.17 cores whatever the load, and at ~140m idle. `pod.cpu_request: 1174m` in real, real-plain and demo (demo's copied, not measured on the 1.7B); `cpu_target_percent: 80`.
- **Summary** (`<stem>-autoscale-summary.csv`; every variant 26 of 26 kept runs finished, 0 failed calls, 0 interrupted runs):

  | Replay | Variant | Spec replicas over time | Time to capacity | Run time p50 / p95 | Makespan | Runs per min | Idle pod-min |
  |---|---|---|---|---|---|---|---|
  | sim burst | remaining | 4 at 130 s | 145 s | 40.5 / 153.9 s | 376.1 s | 4.15 | 7.0 |
  | sim burst | queue | 5 at 140 s, 8 at 260 s | 145 s | 42.3 / 152.9 s | 376.1 s | 4.15 | 15.8 |
  | sim fan-out | remaining | 2 at 70 s, 4 at 130 s, 7 at 250 s | 145 s | 53.7 / 203.5 s | 382.7 s | 4.08 | 13.0 |
  | sim fan-out | queue | 2 at 85 s, 6 at 145 s, 8 at 160 s | 140 s | 57.4 / 201.2 s | 376.1 s | 4.15 | 18.75 |
  | real burst | cpu | 2 at 0 s, from the warm-up | 150 s as computed, not valid (review 1) | 228.3 / 480.8 s | 635.9 s | 2.45 | 0.08 as computed, not valid (review 2) |

- **Crossings.** Burst: remaining work and the queue passed their targets in the same scrape (125 s); remaining scaled at 130 s, the queue at 140 s, so "scale-up before the queue passed its target" is false for both. Fan-out: remaining work passed its target at 60 s and scaled at 70 s, the queue passed at 80 s and scaled at 85 s, so remaining work scaled before the queue passed its target.
- **CPU on real pods.** The HPA's reading (`<stem>-cpu-cpu-hpa.csv`, 145 samples, none blank) was 93-117% of the request for the whole replay, 96% at 0 s from the warm-up, so spec replicas went to 2 before the first kept run and stayed there: the reading never fell under the 80% target, even with 1-3 calls of work left. Ready went to 2 at 150 s. 252 calls, 0 failed, both pods 0 restarts, no `ERROR` or `Traceback` in either vLLM log.
- **First real try, laptop in use** (22:07, files in `experiments/results/autoscale-real-laptop-in-use/`): spec 2 at 5 s; the second pod crashed once with `CUDA error: CUDA-capable device(s) is/are busy or unavailable` after 3.5 min, and its restart took 3 min 22 s from the banner to `Resolved architecture` (seconds when idle); Ready at 625 s. The serving pod made no tokens for 50 s from 85 s, the GPU read 0% for most of the replay, 20 of 99 calls failed and the stall guard stopped the experiment before the summary. The VM was at its 10 GB cap (92 MB free, swapping).
Notes:
- **What CPU measures here: busy or not.** A vLLM pod on this laptop uses ~1.17 cores the moment it has one call and no more with many, so CPU against any target under ~85% means "scale to the maximum when anything runs, never scale down while anything runs". It saw no difference between 1 call and 14 waiting. This is the card's expected result ("GPU work doesn't show on the CPU"), measured; it is the argument for a work-based metric in P5.2. On this replay it costs nothing: at a 2-pod ceiling, going to 2 at once is the best any autoscaler can do, which is why its idle pod-minutes are 0.08. The ranking question needs P4.5's KEDA runs at the same 1↔2.
- **Remaining work against the queue, one seed.** On the burst both reacted in the burst's first scrape and capacity came 145 s later for both, the simulated cold start; completion and throughput are the same within noise (P3.7c measured ~20% run to run). Remaining work asked for fewer pods (4 against 8) at less than half the idle pod-minutes. On fan-out, where several long runs are active before a queue forms, remaining work scaled 15 s earlier, with a 6% lower p50 and 31% fewer idle pod-minutes; p95 and throughput are the same. P3.9b's thesis risk holds: on bursty traces the cold start dominates and the signals differ little on completion time; they differ on pods paid for.
- **Laptop use breaks real scale-ups.** The idle rerun matched P2.8's idle cold start (150 s against 124-143 s); in use, the same scale-up took 625 s with a crash, and stalled the serving pod. Windows shares the GPU with WSL, which fits the `CUDA busy` crash; not measured. Real runs need the laptop idle (as P2.5 and Gate 2 found).
- **For P4.5:** on the idle run the VM still swapped during the cold start: swap 320 → 923 MB, swap-out 5.3 MB/s on average over its 150 s and swap-in peaks of 77 MB/s, calm after. 24 clock jumps (0 on the sim runs), likely from those pauses. Kept at 10 GB, decided 2026-11-17 with the user, so the real runs stay comparable with P2.8's calibration. Time to capacity on real 1↔2 will be the cold start, as on the sim.
- **Not comparable across profiles:** the sim files run at 8192 KV tokens per pod, real at 4384; on real 203 of 223 kept calls were over the KV limit (TTFT p50 25.4 s) and the hit rate was 0.204, so real run times are ~5x the sim's. P5.2 compares within a profile.
- **Interrupted runs are 0 of 0 everywhere and test nothing yet:** no variant scaled down within a replay (the 300 s window outlasts the replay's quiet spells). P4.3's drain and P5.2 need a replay with a scale-down in it.
- Decided while building (2026-11-15/16, the user): the HPA's CPU reading goes in its own `<stem>-<variant>-cpu-hpa.csv`, so P3.9b's autoscale CSV and its tests stay as they were; `LiveCluster` remembers the kind it started, so stopping waits for `hpa/vllm` after cpu and for KEDA's objects otherwise; `results._timed_calls` became public `timed_calls`, no logic change (card 46's files gained `results.py`). Two tests that used `cpu` as an unknown autoscaler name now use `memory`: a spec change, since cpu is now a known kind, decided with the user. The CPU request also gives each vLLM pod a cgroup CPU weight it did not have before.
- The closing `experiment: wrote ...` line does not name `<stem>-autoscale-summary.csv`, though it is written. Cosmetic, not fixed.
- **Fresh-eyes review (2026-11-17, read only; 304 tests passed; the summary CSV reproduces from the code's own functions; Helm and `LiveCluster` no findings).** Not fixed, for the user to decide:
  1. The plain HPA is live during the warm-up, which `run_experiment` runs after `start_autoscaler`; the warm-up's direct calls put the pod at ~100% CPU, so the series starts at spec 2. `time_to_capacity` reads the first sample over the floor as the scale-up, so its 150 s is a lower bound, and `scale_up_before_queue: true` measures nothing. KEDA's signals do not see the warm-up, so the sim variants start at spec 1. No test has a series that starts scaled.
  2. On real pods the calls' D9 times and the Prometheus series drift apart: with 24 clock jumps, a call's wall start minus its D9 start goes from +3.2 s to -33.7 s, the last reply is at 722.2 s wall but 755.9 s on D9, and 20 call spans end after the last sample. `idle_pod_minutes` and `interrupted_runs` compare the two, so on this run idle reads 0.083 where wall-clock placement gives 0.417; the module docstring's "about 2 s" holds on the sim (0 jumps), not here.
  3. Low: `test_the_summary_reads_the_kept_runs_and_the_series` gives the discarded run no failed call, so passing all spans to `interrupted_runs` would not fail it.
  4. Low: three guards that cannot fire, there for mypy (`span.ended_ms or 0`, `asked.spec_replicas is None`, `timing is not None`).
- **Fixed 2026-11-17 (decided with the user, card 46):** the autoscaler is installed after the warm-up; a series that starts over the floor is flagged `scaled_before_replay` with no scale-up time, verdict or time to capacity; idle pod-minutes and interrupted runs place calls by `ts_start`; the kept-run test and the three guards fixed. Tests first, and 7 mutations of the fixes each fail a test. All three experiments run again; this entry's files moved to `experiments/results/p3-10-before-review/`.
- Host trouble on 2026-11-16, not in any result: a Docker Desktop update turned on its WSL integration at 18:24, which replaced `/usr/local/bin/kubectl` (I/O errors), took over `/var/run/docker.sock`, and mounted `/Docker/host` with an unescaped space in its options, so kubelet refused to start (`wrong number of fields (expected 6, got 7)`) and k3s restarted 586 times after `make down`. Fixed by quitting Docker Desktop, `wsl --shutdown` and `sudo ln -sfn k3s /usr/local/bin/kubectl`; `versions.md` already says Docker Desktop is installed, not used.

### 2026-11-14 · P3.9b · green on the done-when's second branch (KEDA scaled on remaining work; only the pipeline's delay missed)
Command: `make test` · `make lint` · `make down`, `make up PROFILE=sim` · `make experiment NAME=autoscale-remaining` (hash 3fb2040041ef, sim, converted trace, `burst`, seed 6, one variant `remaining` on the default picker). Then Claude, read only: `autoscale-remaining-3fb2040041ef-remaining-autoscale.csv` and the `.meta.json`. Times are seconds from the replay's start
Result:
- `make test` 1812 + 22 passed, `make lint` passes. The ScaledObject installed and turned Ready, KEDA scaled the pods 1 → 4 → 5 of 8, and the object was uninstalled after the replay. 252 calls, 0 failed. 26 of 26 kept runs finished, run time median 40.7 s.
- Report: `remaining work passed 10 per pod at 125.0 s, spec replicas rose over 1 at 140.0 s, the queue passed 1 per pod at 130.0 s; the scale-up did not begin before the queue passed its target`.
- Series: remaining work was 9 at 5 s, fell to 1 by 50 s, read 10 at 60 s (the next long run's start: at the target, not past it), then 4-8 until the burst. At 125 s it read 25 on 1 pod and the queue 0. At 130 s the queue read 5. At 135 s remaining work read 32, and spec replicas went to 4 at 140 s (ceil(32 / 10)). Ready replicas went to 4 at 290 s, 150 s after the scale-up (the 140 s simulated cold start plus a scrape). The queue peaked at 8 at 250-260 s, during the second burst, while the new pods were still starting. Spec went to 5 at 270 s, Ready to 5 at 420 s.
- 13 clock jumps during the replay, many for a sim run; the series stay ordered.
Notes:
- **Why only the pipeline's delay misses.** Remaining work crossed 5 s (one scrape) before the queue, and the scale-up came 15 s after remaining work crossed (one HPA sync). With no delay it would have begun at 125 s, before the queue's 130 s. Card 45 takes the numbers and the cause instead of tuning (rule 8). k3s's HPA period is a machine-wide flag and would make it a tie at best.
- **Why the lead was one scrape, which is the finding.** Remaining work counts runs already started, so it cannot see a burst before it arrives. On one sim pod with no queue a run of the converted trace finishes in about 50 s, so before the first burst runs never stacked: one run at a time, at most 10. The 5 runs arriving at once move both signals within one scrape. On this replay no target scales before the burst without also scaling on a single long run (9-10 remaining). Lowering the target to 5 would pass by giving every long run its own pod, which is tuning to the test at the cost of idle pods (decided 2026-11-14, not done).
- **For P3.10:** the fair question is whether KEDA on remaining work scales before KEDA on the queue on the same replay. By these numbers the queue would cross at 130 s and scale around 145 s, about 5 s after remaining work. A ramp of long runs, where several are active before a queue builds, is where remaining work should lead; it is a candidate variant for P3.10 or P5.2.
- **For P5.2:** time to capacity is mostly the 140 s cold start, against at most 15-20 s of signal difference. A thesis risk: on bursty traces remaining work and the queue may differ little on completion time.
- KEDA asked for 4 pods in one step, not one at a time: the HPA's default scale-up policy allows that within 15 s.
- Decided 2026-11-14 (the user): `scale_down_stabilization_seconds` instead of the card's `polling_seconds` and `cooldown_seconds`, which do nothing at a floor of 1 pod (KEDA 2.21's ScaledObject reference). Both KEDA objects, remaining and queue, are built here, and P3.10 adds cpu. demo has no autoscaling section. One variant only.

### 2026-11-14 · P3.9a · green (KEDA installed by make up; the operator restarted 3 times while vLLM loaded, then stayed up)
Command: `make lint` · `make down`, `make up` (profile real) · `kubectl get pods -n keda` · `kubectl get apiservice v1beta1.external.metrics.k8s.io` · `kubectl top pods -n keda` · the pods' `imageID`s · `make smoke`. Then Claude, read only: the operator's `--previous` logs, `kubectl describe`, the restarts across the cluster, `journalctl -u k3s` from 11:13 to 11:19. Times local (UTC+1)
Result:
- `make lint` passes. `install-keda.sh` installed chart 2.21.0 at 11:12:18, before the vLLM pods. `--wait` passed, and the operator's first pull took 28 s (99 MB).
- After `make up`: the metrics server was 1/1 Running with no restarts, and `v1beta1.external.metrics.k8s.io` showed `AVAILABLE True`. The operator was in `CrashLoopBackOff`, 2 restarts at that moment and 3 in all. It has run with no restarts since 11:18:47 (still true at 11:25:52).
- `kubectl top`: operator 32Mi and 3m CPU, metrics server 72Mi then 84Mi and 3-5m CPU. Digests are in `versions.md`.
- `make smoke`: every line `ok` (pods, agent, gateway, picker, redis, prometheus).
Notes:
- **Why the operator crashed: the host, not KEDA.** Its previous log ends with `Failed to renew lease ... context deadline exceeded`, then `leader election lost`, exit 1. A liveness probe also timed out (`/healthz`). This happened while both vLLM pods were loading the model (11:13:43-11:17). In the same minutes, k3s logged 40 `Slow SQL` and `took too long` lines; one was the INSERT of KEDA's own lease `keda/operator.keda.sh`. agentgateway's controller restarted at the same second as the operator's last crash, 11:18:20. This is the same starvation of k3s's SQLite datastore as P0.7, here from the model load.
- **For P4.5 (real 1↔2):** a scale-up starts a model load on the second pod. That load can starve the API server and knock the operator over while it is scaling, so a scale-up or scale-down may come late. The operator recovers by itself, and its restarts are a number to record in P4.5. P3.9b runs on sim, where no model loads.
- KEDA's CRDs are templates of the release (`crds.install`, no `helm.sh/resource-policy: keep`), so `make down` removes them with it, along with any ScaledObject.
- Choices: the images come from the chart's tag, like the monitoring stack (the user, 2026-11-14). Claude set `image.pullPolicy: IfNotPresent`, since the chart's default `Always` pulls from ghcr.io on every pod start. The metrics server's memory request went from 64Mi to 96Mi after the measurement (the user's choice; requests are bookkeeping here, since no other pod requests memory).
- The chart registers only `v1beta1.external.metrics.k8s.io`. k3s's own metrics-server keeps `v1beta1.metrics.k8s.io`, which `kubectl top` needs.

### 2026-11-14 · P3.8 · green (the run tracker's sum reads in Prometheus from the replayer and the agent)
Command: `make test`, `make lint` · `make down`, `make up PROFILE=sim`, `make replay TRACE=experiments/results/traces/convert-apb-ca5fc26bbb1d-cd81f326aece.jsonl PATTERN=steady-long PROFILE=sim OUT=experiments/results/replays/p3-8-tracker-steady-long-2.jsonl`, with a loop in a second terminal sending `sum(thesis_remaining_work)` to Prometheus's `/api/v1/query` every 15 s, from before make up ended until after the replay ended · `make down`, `make up`, the same query with `thesis_active_runs{pod=~"agent-.*"}`. Times local (UTC+1)
Result:
- `make test`: 1754 Python tests passed, Go ok; `make lint` passes.
- **Sim, run 2** (2026-11-14; 20 runs, 81 calls, 0 failed; first call 10:38:16, last call ended 11:01:03):
  | when | reading |
  |---|---|
  | 10:36:19-10:38:08, make up still running, no replayer | `[]` (no series) |
  | 10:38:24-11:00:54, the replay | 0 between runs, 1-9 while runs were active |
  | 11:01:10-11:03:16, after the replay | `[]` (no series) |
  The readings while runs were active rose and fell with them; the highest was 9, at 10:54:54.
- **Real, agent:** `thesis_active_runs{pod=~"agent-.*"}` returned one sample, 0, from `agent-775cf4bffc-bfpwh`, job `default/agent`. So Prometheus scrapes the agent through its PodMonitor.
- **Mutation check** (Claude, before the run, one change at a time, then `make test`): 19 of 20 mutants caught. The survivor drops `server_close()` from `serve_metrics`: the port-in-use test still passes, because CPython closes the server socket once the server object is freed when the block ends. The explicit close stays, so the socket's closing does not depend on garbage collection.
Notes:
- **Run 1 did not check "after"** (2026-11-14 01:43:59-02:06:19, `p3-8-tracker-steady-long.jsonl`, also 81 calls, 0 failed): all three queries ran during the replay, at about 5, 109 and 190 s, and read 0, 6 and 0. The user chose to run sim again with the loop left running, and run 2 is the result above.
- **0 mid-replay is a gap between runs, not idle time before them.** steady-long on sim has short runs with gaps between them. During the replay Claude first read the early 0s as the replayer counting prompt tokens before any run started. The file shows otherwise: the first run (`hotpotqa-13-1`, 1 call) ended at 10:38:17, and the next began at 10:39:11.
- **Discovery, decided with the user 2026-11-13:** the replayer runs on the node, so Prometheus reaches it through a Service with no selector, a v1 Endpoints object naming the node's InternalIP (`infra/deploy-replayer-metrics.sh` writes it on every make up), and a ServiceMonitor labelled `release: monitoring`. A hand-written EndpointSlice, as the card first said, is never seen: this Prometheus discovers targets with role `endpoints`. kubectl warns that v1 Endpoints is deprecated; k3s v1.36 still serves it.
- `sum()` drops every label, so the result shows `"metric":{}`; `sum by (job)` shows which source a value came from. Between replays the replayer's target is down and its series go stale, which is why the result is `[]` and not 0.
- What it does not show: the sum over both sources at once with real agent runs. Here the agent read 0 with no run active, and the replayer ran alone on sim. P3.9b's ScaledObject reads the same sum.

### 2026-11-13 · P3.7b · red (neither first-call rule made runs faster in both orders); closed with the findings stated
Command: the spike (P3.7's second-session files, a script outside the repo, numbers below) · sim: `make up PROFILE=sim`, `bash infra/set-routing.sh sim <rules>`, `make replay ... PATTERN=burst-fan-out PROFILE=sim SEED=6` for least_work_first and for least_context_first · real: `make experiment NAME=routing-faster`, `routing-faster-reversed`, `routing-context`, `routing-context-reversed` (the last three through the overnight script `p3-7b-overnight.txt`, outside the repo; its output in `experiments/results/p3-7b-*.log`) · `make experiment-compare CSVS="<both csv>" STALL_SECONDS=5` per rule · `make test`, `make lint` (green before every real run)
Result:
- **Spike** (P3.7's b36ab68af75c and e19c9624b221, runs paired by id, plugin minus default 566.1 s over both orders): A, runs whose first call went to the pod with more pinned remaining work, held 341.7 s; B, stayed calls over the KV limit that lost their cache, held 345.0 s (139.1 s of it in A's runs). The fixed criterion gave B by 3.3 s; the user called it a tie and chose A. Measured KV use (`vllm:kv_cache_usage_perc`) had a median of about 0.60 per pod, over 0.9 in 1-6% of scrapes, and barely differed at a stayed call's start between calls that lost their cache (0.69) and kept it (0.66), so B's premise was weak.
- **Sim checks green:** least_work_first 357 calls, 0 failed, 16 least-work; least_context_first 357 calls, 0 failed, 30 least-context, sizes in 30 lines. 0 rule breaks in both.
- **Real, both rules, every replay clean** (357 calls, 0 failed, 26 of 26 runs, no pod stall; clock jumps 0, and 19 in routing-faster-reversed); total run time, the verdict's measure:
  | rule | order | plugin | default | plugin vs default |
  |---|---|---|---|---|
  | least_work_first (A) | d7acfd33b019 | 3,441.2 s | 3,718.7 s | -7.5% |
  | | 9a6c4680fec5 (reversed) | 3,692.8 s | 3,550.9 s | +4.0% |
  | | averaged | 3,567.0 s | 3,634.8 s | -1.9%: not faster |
  | least_context_first | 3930f5a0c2f4 | 3,668.1 s | 4,272.0 s | -14.1% |
  | | 5b00a10b5b0c (reversed) | 4,437.0 s | 3,566.1 s | +24.4% |
  | | averaged | 4,052.6 s | 3,919.0 s | +3.4%: not faster |
  P3.7's not-worse check on the same files: A worse on both measures (run-completion p95 312.94 s against a limit of 312.04 s; first token 33.63 s against 32.86 s); the context rule not worse on both (327.35 s against 352.00 s; 34.86 s against 36.50 s).
- **The host moved more than either rule:** default alone, the same picker and load, took 3,550.9-4,272.0 s across these four files, a 20% spread. Each rule looked like a gain in one order and a loss in the other.
- **Reasons per plugin picker log** (each `first` count includes set-routing's probe), and 0 lines breaking any rule in every log (least-work not on the lightest or within the slack, first over the slack, least-context not on the smallest, first with unequal context, spill at queue ≤ 1, remap under 10 s, parallel-spill with room):
  | log | first | least-work / least-context | pinned | parallel-stay | parallel-spill | spill | remap |
  |---|---|---|---|---|---|---|---|
  | d7acfd33b019 | 16 | 15 | 106 | 167 | 18 | 30 | 6 |
  | 9a6c4680fec5 | 11 | 20 | 109 | 190 | 17 | 6 | 5 |
  | 3930f5a0c2f4 | 1 | 30 | 102 | 188 | 10 | 21 | 6 |
  | 5b00a10b5b0c | 1 | 30 | 103 | 196 | 3 | 19 | 6 |
- **Where A's first order gained** (plugin minus default per step, by routing reason): pinned -214.5 s, spill -46.2 s, parallel-stay -37.6 s, remap -35.6 s, first -4.0 s, parallel-spill +3.4 s, the placed first calls themselves +57.1 s (they skip the queue scorer's pick).
Notes:
- **Findings for the thesis:** on one 4 GB GPU with two pods, (1) losing the cache costs through KV admission, not prefill compute: later prompts are 2,465 tokens at the median against 4,384 tokens of KV per pod, both pods run about one call at a time (vLLM's own stats, P3.7c), and stayed calls that lost their cache waited 8.5 s for a first token against 3.1 s for those that kept it, while the simulator prices a hit at 0.146 ms per uncached token (at most about 3% of run time here); (2) pod "stalls" are one pod starved of the shared GPU (P3.7c's entry); (3) run-to-run noise is about 20% of total run time, so one seed per order cannot resolve a 5% effect. P5's comparisons need more repetitions than its three seeds to claim an effect of that size.
- **Decided with the user, 2026-11-12/13:** A first (the spike's tie); the verdict on total run time instead of run-completion p95, changed after A's first order and before its reversed order ran (at 26 runs a file's p95 is its second-slowest run, bfcl-565-21 in both variants, 291.43 s and 292.16 s); B dropped after its premise failed; least_context_first as the second and last try (rule 8), against Claude's reading that the data did not support it; close with the findings stated, then P3.8.
- **Failed attempts, files kept:** `routing-faster-reversed-pod-stall/` (both pods stalled, 30 of 73 calls failed, 2026-11-12); `routing-context-dns-fail/` (WSL's DNS stopped resolving ghcr.io at the first routing switch); `routing-context-pod-stall/` (both orders stalled in the plugin variant, 2026-11-13 morning, with the two salvaged vLLM logs). The overnight script failed twice before that, Claude's script: a failed `make up` did not stop it, and a re-run's sim replay refused its own earlier output, so `least-context-burst-fan-out-6-picker.log` holds an empty run's log; the passing sim check's counts are in `p3-7b-overnight-2026-11-12-2319.log`.
- **Changed along the way:** the gateway chart is installed from a local copy that make up pulls once (`infra/router-chart.sh`, same digest, `helm template` output identical, sha256 db341e11…), so an experiment needs no network after make up; make experiment keeps both vLLM pods' logs (P3.7c). Every rule stays off in every profile.
- What it does not show: whether either rule helps on a GPU per pod or with more repetitions; one seed, one load.

### 2026-11-13 · P3.7c · green (both vLLM pods' logs kept per real variant)
Command: `make test`, `make lint` · `make experiment NAME=routing-context`, `routing-context-reversed` (P3.7b's last runs)
Result: each of the four variants left two `<stem>-<variant>-vllm-<pod>.log` files (1.43-1.62 MB, every line timestamped by `kubectl logs --timestamps`, 61-71 engine stats lines each), and each variant's meta names them (`vllm_logs`).
Notes:
- **What the two salvaged logs showed** (`routing-context-pod-stall/`, the reversed run of 2026-11-13 morning, plugin variant): pod 6dhf6 made 0 prompt and generation tokens in some 10 s intervals and printed no stats line in others (one long engine step), 1 call running and 6-9 waiting, while pod jjnph made about 630 prompt tokens/s every 10 s. No preemption line in either log. So a "stall" is one pod starved of the shared GPU, not a frozen one: a prefill of about 0.6 s took 30 s or more, and the calls behind it timed out at 120 s. Why one process starves, and whether a rule makes it likelier, is open; the next stall comes with these logs.
- No stall in the two runs since, so the logs were not yet needed.

### 2026-11-12 · P3.7 · red on run completion (plugin's p95 5.1% over default's, the tolerance 5%), first token not worse; closed with the result stated
Command: the spike (`make replay ... PATTERN=burst-fan-out PROFILE=real SEED=6` on the default picker, to `experiments/results/replays/routing-burst-spike-6.jsonl`) · first session: `make test`, `make lint`, `make down`, `make up`, `make experiment NAME=routing-burst` (hash e7ba766de6cd: default 13:03, plugin 13:18), `make experiment NAME=routing-burst-reversed` (22bc5d047b67: plugin 13:37, default 13:52), the reversed file again (plugin 15:29, default 15:46) · Windows restarted, screen unlocked, display never off · second session, after the stall check: `make test` (1672 Python, Go, 22 training), `make lint`, `make down`, `make up`, `make experiment NAME=routing-burst` (b36ab68af75c: default 17:58-18:10, plugin 18:15-18:28), `make experiment NAME=routing-burst-reversed` (e19c9624b221: plugin 18:35-18:47, default 18:53-19:05) · `make experiment-compare CSVS="experiments/results/routing-burst-b36ab68af75c.csv experiments/results/routing-burst-reversed-e19c9624b221.csv" STALL_SECONDS=5` · card 42's Prometheus queue read and three `jq` checks on each plugin picker log, on the user's run. Times local (UTC+1)
Result:
- **Spike** (default picker, real, seed 6; criterion fixed before: after at least 2 of the 4 bursts at 120/240/360/480 s a pod has more than 1 call waiting within 60 s): 357 calls, 0 failed, 13.6 min; at most 5/3, 10/8, 12/12, 11/11 waiting per pod. It overloads, so burst-fan-out stayed as it was. From burst 2 on both pods had 8-12 waiting, so the guard and the parallel rule, which move a call only to a pod at or under their threshold, mostly find no room.
- **The verdict, second session** (both files clean: 4 replays of 357 calls, 0 failed, 26 of 26 runs finished, no pod stall):
  | p95 | plugin (order 1, order 2) | default (order 1, order 2) | limit (default x 1.05) | |
  |---|---|---|---|---|
  | run completion | 426.48 s (469.12, 383.83) | 405.77 s (437.33, 374.21) | 426.06 s | worse |
  | first token | 47.88 s (50.86, 44.91) | 49.54 s (53.41, 45.68) | 52.02 s | not worse |
  The plugin's run-completion p95 is above default's in both orders (+7.3%, +2.6%); its first-token p95 below in both. Run time per file, averaged over the two: default 5,260.1 s, plugin 5,543.1 s (default 5.1% under the plugin; 3.0% without the 2 runs that favour default most, 1.4% without 5); default faster in 18 of 26 paired runs, median 15.3 s.
- **The host moved more than the routing did:** the same variant took 586.6 s (default) and 1,320.0 s (plugin) less in the second file than the first, 11-21%, against a 5% effect. Order 1 has plugin +11.7% on total run time, order 2 plugin -1.7%.
- **The first session's clean order does not agree on the p95s:** routing-burst-e7ba766de6cd, 0 failed, run-completion p95 plugin 378.63 s against default 382.74 s (plugin 1.1% better), first-token p95 44.05 against 34.12 s (plugin 29% worse). It agrees on total run time only: plugin 4,950.0 s against default 4,114.9 s, default faster in 21 of 26 runs. So the two p95s swing by more than their gap between sessions.
- **Where the plugin's runs lose time (an observation, not a cause shown):** it moved 21-23 of 287 later steps where default moved 64-93; over the KV limit its stayed calls waited longer for a first token (p50 22.12 s against default's 14.33 s in order 1, 14.73 against 12.29 s in order 2), while its few moved calls were fast (p50 5.87 and 11.01 s). Pinned runs wait on a full pod that default would leave.
- **Every replay overloaded** (most calls waiting per pod in the 60 s after the bursts at 120/240/360/480 s):
  | replay | 120 s | 240 s | 360 s | 480 s |
  |---|---|---|---|---|
  | b36ab68af75c default | 5, 5 | 8, 7 | 12, 9 | 10, 11 |
  | b36ab68af75c plugin | 6, 4 | 9, 8 | 10, 8 | 10, 10 |
  | e19c9624b221 plugin | 4, 4 | 5, 9 | 9, 6 | 7, 7 |
  | e19c9624b221 default | 3, 7 | 6, 6 | 8, 9 | 9, 9 |
- **Reasons per plugin picker log** (each with one `first` for set-routing's probe), and 0 lines breaking a rule in every log (spill with queue ≤ 1, remap under 10 s, parallel-spill with queue + in flight ≤ 2):
  | log | first | pinned | parallel-stay | parallel-spill | spill | remap |
  |---|---|---|---|---|---|---|
  | e7ba766de6cd (first session) | 31 | 111 | 194 | 10 | 8 | 4 |
  | 22bc5d047b67 reversed, try 1 | 31 | 107 | 172 | 8 | 35 | 5 |
  | 22bc5d047b67 reversed, try 2 (stalled) | 31 | 51 | 90 | 2 | 8 | 1 |
  | b36ab68af75c | 31 | 112 | 196 | 6 | 9 | 4 |
  | e19c9624b221 | 31 | 110 | 196 | 5 | 12 | 4 |
- **GPU logs** (`<stem>-gpu.csv`, nvidia-smi every 5 s): no gap over 7 s, at most 71.8 °C, nvidia-smi never ended early; clock-event reasons the same in both sessions.
Notes:
- **The first session failed on the host, twice.** From about 13:55, in every replay and on both pickers, one vLLM pod at a time made no tokens for 30-135 s with calls running and waiting (its Prometheus numbers frozen, its log's throughput lines stopped) while the other pod on the GPU went on; 17, 16 and 13 calls hit the 120 s timeout, and the default picker's saturation filter then sent most calls to the other pod (149 against 47 picks). The three replays before had none. Cause unknown: the screen was locked throughout, the GPU showed full clocks and 100% use during the stalls, clock jumps were 0-6 in the first four replays (6 in the first stalled one), 19-21 in the second try and 22-23 in the clean second session, so jumps do not mark it. Files: `experiments/results/routing-burst-reversed-pod-stall/` and `-pod-stall-2/`, each with the replay files, CSV, meta, GPU log, graph and both picker logs; the vLLM logs in the first are empty (saved after those pods were gone), the second's are the stalled default replay's two pods, with 41-62 s gaps in their throughput lines. The routing-burst files' comment says 21 runs failed: that is the second try's alone (14 plugin, 11 default); the first try's default lost 15 more. Left in the files, since an edit changes their hash. The 2-file verdict over the broken run printed "worse" on both lines and is void (21 failed runs left out).
- **The stall check, decided with the user after that:** both files name `pod_stall_seconds: 30`; after each replay `make experiment` asks Prometheus (`kubectl get --raw` through the API server's service proxy) for each pod's 30 s windows with calls running or waiting all through and no prompt or generation tokens, and any stops the run with pod, time into the replay and length. 30 s is six 5 s scrapes; `main` refuses a window under two. The three clean replays of the first session had none, the three bad ones 5-8 each. In the second session every pod had both series in every replay (read back from Prometheus after the run), so the check ran on data; after the review, a pod with calls and no token series is an error rather than a pass. Tests first; Claude's mutation check of its 14 rule lines caught all after one added test (main's window check). It changed both files' hashes, so the first session's clean e7ba766de6cd stays beside the new results and is not in the verdict.
- **Decided after the result (the user's choice):** P3.7 closes red on run completion with the numbers above; no threshold tuned. A follow-up row, P3.7b, finds why affinity costs run completion under saturation, planned on its own.
- Decided while planning (card 42): pattern burst-fan-out (the converted trace has no parallel groups); the verdict is code in `make experiment-compare`, from `not_worse_tolerance` and the reference variant in each `.meta.json`; the spike on the default picker with its criterion fixed before; picker logs kept for plugin variants. Claude's choices: GPU log on when a variant is not sim, at the scrape interval; `runs_discarded` 4, the runs before the first burst.
- `make experiment-compare CSVS="$(ls ...)"` fails with "Unterminated quoted string": ls's newlines split make's shell line. Name the files.
- **Fresh-eyes review** (a separate agent, read-only; the two test files 210 passed, ruff clean): it recomputed the verdict table, percentages, moved counts, TTFT p50s, reason counts, rule-break checks, GPU claims, stall counts and run times from the files, all correct except as fixed here: the first session's clean order had been given the stalled file's plugin p95 (394.96 s for 378.63 s) and so read as agreeing; per-file means had been called totals; the clock-jump and vLLM-log wording; the spike's 13.7 min (13.64). Fixed in code: a missing token series passed as no stall (tests added); a test name that claimed a refusal it does not test. Left: Prometheus's proxy path is checked at the first replay's end, not at the start as nvidia-smi is; the busy query misses a window where a call moves from waiting to running (conservative); no test of metas whose reference variant differs.
- Size: about 1,260 added lines in code, tests, card and the two files, without this entry and the PLAN rows, over PLAN rule 1's rough 200, as P3.3-P3.6.
- What it does not show: one seed, one load; two orders in one session, the first session's clean order in another; the effect (5%) is under the host's swing between files (11-21%); P5's three repetitions are the stronger test.

### 2026-11-12 · P3.6 · green (the rule held in both replays; the card's "0 spills on steady-fan-out" prediction missed by 1)
Command: `make down` · `make up PROFILE=sim` (failed at the picker, see Notes) · `make picker-image` · `bash infra/install-gateway.sh sim` · `bash infra/set-routing.sh sim /tmp/parallel-on.yaml` (`routing: {plugin: true, affinity: true, parallel_spill: true}`, the guard off as decided) · `make replay TRACE=experiments/results/traces/convert-apb-ca5fc26bbb1d-cd81f326aece.jsonl PATTERN=steady-fan-out PROFILE=sim SEED=6 OUT=experiments/results/replays/parallel-steady-fan-out-6.jsonl` (23:53:54-23:55:58) · `kubectl logs deployment/vllm-pool-epp` to `experiments/results/parallel-steady-fan-out-6-picker.log` · set-routing again (restarts the picker: empty log, pins and counts) · the same replay with `PATTERN=burst-fan-out` to `parallel-burst-fan-out-6.jsonl` (23:56:37-00:05:16) and its picker log · card 41's two `jq` lines on each log, on the user's run. Threshold: the profiles' first guess, queue plus the group's calls in flight over 2. Times here are local (UTC+1); the picker logs' are UTC
Result:
- **Both replays: 0 failed** (steady-fan-out 47 calls, burst-fan-out 357).
- **Reasons per picker log** (each includes one `first` for set-routing's probe; the counts add up to the replay's calls plus 1):
  | replay | first | pinned | parallel-stay | parallel-spill | spill with queue + inFlight ≤ 2 |
  |---|---|---|---|---|---|
  | steady-fan-out | 6 | 10 | 31 | 1 | 0 |
  | burst-fan-out | 31 | 117 | 182 | 28 | 0 |
- **steady-fan-out spilled 1 call, against the card's prediction of 0:** hotpotqa-22-5 step 2 at 22:54:57 UTC, whose pinned pod 2p9bv had 2 calls waiting while the group's first call was in flight (2 + 1 > 2), to 49dj6. The rule did as written; the prediction that 5 runs leave no pod full was wrong: 4 of the 5 runs (tau2_telecom-963-2, 18 calls, and three hotpotqa runs) had their first pick, and so their pin, on 2p9bv; tau2_retail-867-1 ran on 49dj6. Recorded green with the miss stated (the user's choice): PLAN's criterion, spill only under overload, holds in both logs. Card 41's line is left as it was written.
- **burst-fan-out spilled 28 calls, every one over the threshold:** 20 were a group's second call (queue 2, 1 in flight), 8 were both calls of 4 groups at queue 3 (0 in flight: a spilled call is counted nowhere, so a group whose first call finds no room spills its second too; hotpotqa-22-5 step 2, bfcl-615-6 step 4, bfcl-514-16 step 3, tau2_airline-816-14 step 4, each pair to 2p9bv); 27 went 49dj6 → 2p9bv, 1 the other way. 8 calls stayed with queue + in-flight over 2, since the other pod had no room either (the user's planning choice). First spill 22:58:50, last 23:03:28 UTC.
- **The pin stayed:** after each of the 28 spills the run's next call went back to its pinned pod (26), or the spill was the run's last step (2: both calls of hotpotqa-22-5's step 2 of 2, the same run and step as steady-fan-out's one spill). 0 remapped lines.
- **Counting in Filter mattered:** a group's second call saw its sibling in flight in 101 of burst's 105 groups (81 stays, 20 spills; the other 4 are the groups whose first call spilled) and in all 16 of steady's (15 stays, 1 spill). Counted in PreRequest, as the card first said, the calls sent together (`asyncio.gather`) would likely have seen 0.
- **What a spill cost in cache** (the replays' `cached_tokens`): burst's 28 spilled calls found 60% of their prompt tokens cached on the other pod (35,200 of 59,091), against 96% for the 182 group calls that stayed and 90% for the 117 later steps of no group; steady's one spill found 0 of 2,069. Whole replays: hit rate 0.876 steady-fan-out, 0.878 burst-fan-out; call duration p50 7.1 s / 3.7 s, p95 24.8 s / 20.4 s (nearest rank). No latency claim: no run with the rule off, and P3.7 compares on real pods.
- Calls per pod in burst-fan-out: 213 on 49dj6, 144 on 2p9bv; first picks 17 and 13.
Notes:
- Decided while planning (card 41): the guard judges a group's call first, and the done-when runs with the guard off (with thresholds 1 and 2, while the guard is on, a group of 2 finds its pod full only when every pod's queue is over 1, since the guard spills first whenever another pod is at or under 1: a point for P3.7; planning said "never", which the fresh-eyes review corrected, and a unit test now covers the case); the count rises in Filter under the room check's lock and falls in ResponseBody at end of stream; a spill offers only the other pods at or under the threshold, otherwise the call stays; a group with no live pin gets no rule (the card's "binds at its first call" dropped: the replayer never fans out step 1). Claude's choices: the count is per (run, group, pinned pod); `parallel_spill` on with affinity off is refused by `routing-values.sh` and `experiment.py`; the threshold is a whole number and the profile's alone; SEED=6, burst-fan-out's runs and arrivals being P3.5's burst's.
- Files beyond card 41's first list, agreed while planning: `loadgen/load_generator/experiment.py` and its tests (the threshold would have read as a rule on), `loadgen/tests/test_routing_values.py` (its sample profile gains the threshold).
- Existing tests changed their input for the new required parameter, not to pass: `TestFactoryReadsEveryParameter`, `TestFactoryLogsItsParametersOnce`, `TestEndOfRunLogsTheRunUnderRunID`'s `newRunRouter` call, the `parametersJSON`, `overloadParameters` and `newRouter` helpers, and `test_plugin_on_puts_the_run_router_before_the_defaults_scorers`'s expected parameters.
- **make up failed on Claude's edit, not the code:** Claude rewrapped a comment in `gateway/runrouter/parallel.go` at 23:28 while the user's `make up` was running. `picker-image.sh` had hashed `gateway/` and built `thesis/picker:0c4134daffe4` (23:31); `install-gateway.sh` hashed it again at 23:41, got `6b96869482ec`, and the picker pod sat in `ErrImageNeverPull` until helm's timeout. `make picker-image` and `install-gateway.sh sim` recovered without a `make down`. A finding, not fixed (rule 1): the two scripts compute the tag separately, so any edit to `gateway/` during `make up` breaks it.
- Being a ResponseBody plugin makes the picker run its body plugins for every chunk of every call, which it skips when none is registered; nothing in these replays showed a cost, and none was measured.
- Size: 893 added and 74 removed lines with tests, card and review fixes, without this entry and the PLAN row, over PLAN rule 1's rough 200, as P3.3-P3.5.
- **Fresh-eyes review** (a separate agent, read-only; `go test -race`, golangci-lint, pytest of `loadgen/tests` 753 passed on its run): no correctness bug. Checked against v0.11.0's source: a count taken in Filter cannot leak while this plugin is the profile's only filter (TargetPod is set before PreRequest, and the server's deferred cleanup ends any call that got a pod); one end per call, `sync.Once` for the rest; the same request reaches Filter, PreRequest and ResponseBody. It recomputed every number; wrong and fixed above: the guard-on claim ("never" full), both calls of 4 groups spilling (said 8 first calls, and "groups of 3 or more" in parallel.go and here), the steady spill's explanation (tau2_retail ran on the other pod), 16 of 16 and 101 of 105 second calls, the 2 last-step spills being one group, the size, a changed test left out of the list, and the profiles' steady-fan-out comment ("expects no spill"). Also fixed: the upstream files and the condition behind the no-leak claim in parallel.go, three comment lines over 120 characters, and two unit tests added: a group whose first call spills spills its second; with every pod over the guard's threshold the parallel rule still spills. Left: a filter added after the plugin that returned no pod would leave a count held (a stale entry per group, no wrong routing).
- What it does not show: one seed per pattern, on sim; the rule with the guard on (shown by unit tests only); groups of 3 or more; how the threshold should be set (P3.7).

### 2026-11-11 · P3.5 · green (spill shown live; remap shown by the unit tests only)
Command: `make down` · `make up PROFILE=sim` · `bash infra/set-routing.sh sim /tmp/overload-on.yaml` (`routing: {plugin: true, affinity: true, overload_guard: true}`) · `make replay TRACE=experiments/results/traces/convert-apb-ca5fc26bbb1d-cd81f326aece.jsonl PATTERN=steady-long PROFILE=sim SEED=6 OUT=experiments/results/replays/overload-steady-long-6.jsonl` (19:51-20:09) · `kubectl logs deployment/vllm-pool-epp` to `experiments/results/overload-steady-long-6-picker.log` · set-routing again (restarts the picker: empty log, pins and timers) · the same replay with `PATTERN=burst` to `overload-burst-6.jsonl` (20:10-20:18) and its picker log · card 40's three `jq` lines on each log, on the user's run. Thresholds: the profiles' first guesses, queue over 1, sustained 10 s. Times here are local (UTC+1); the picker logs' are UTC
Result:
- **Both replays: 0 failed** (steady-long 153 calls, burst 252).
- **Reasons per picker log** (each includes one `first` for set-routing's probe; the counts add up to the replay's calls plus 1):
  | replay | first | pinned | spill | remap | spill with queue ≤ 1 | remap under 10 s |
  |---|---|---|---|---|---|---|
  | steady-long | 21 | 133 | 0 | 0 | 0 | 0 |
  | burst | 31 | 210 | 12 | 0 | 0 | 0 |
- **steady-long moved nothing:** no call found its pinned pod over the threshold while the other pod was at or under it. Whether a queue ever passed 1 the log cannot say: a call also stays pinned, with a plain `pinned` line, when every pod is over.
- **burst spilled 12 calls, all from v5xcv to h2xnj, each with 2 calls waiting, right after the bursts at 120, 240 and 360 s** (2, 1 and 9 spills; the third window 20:16:27-20:17:01 local, 19:16 UTC in the log). 10 of the 12 spilled calls were followed by their run's next call back on its pinned pod; the other 2 were their run's last call (gaia_dev-476-17 step 2 of 2, gaia_dev-310-8 step 5 of 5). bfcl-679-24 spilled steps 2, 4 and 9 and ran the rest on v5xcv; gaia_dev-345-26 steps 2, 7 and 10 of 30.
- **No remap, because no overload lasted 10 s:** the third window's 9 spills span 34 s and none was a remap, so v5xcv's timer was reset in between, by a call that found it at or under the threshold. 24 calls stayed pinned on v5xcv in that window, 1-3 s apart; which of them reset the timer the log does not show, since a `pinned` line carries no queue. A short spike did not move a pin, as the card asks; a sustained one did not occur, so remap is shown by the unit tests only (`overload_test.go`, `plugin_test.go`).
- **What a spill cost in cache** (`overload-burst-6.jsonl`): the 12 spilled calls found 48% of their prompt tokens cached on h2xnj (10,880 of 22,899), and the 10 calls right after them, back on v5xcv, 66% (14,256 of 21,736), against 93% for the other 210 later steps. Whole replays: hit rate 0.885 steady-long, 0.856 burst; call duration p50 2.5 s / 3.2 s, p95 15.9 s / 15.0 s (nearest rank, as `results.py`). No latency claim: there is no guard-off run of these replays, and P3.7 compares on real pods.
- First picks in burst: 17 to h2xnj and 13 to v5xcv; calls 133 and 119.
Notes:
- Decided while planning (card 40): the timer is per pod, from the first look over the threshold to the first look at or under it, and every call looks at every candidate's queue; over means strictly greater; a spill or a remap offers only the other pods at or under the threshold; a remap sends the call to another pod rather than to all of them, since the prefix scorer would send it back; a remap restarts the pod's timer, so the runs pinned there leave one per window (the user's choice); a spill keeps the pin and renews its TTL; queue only, no KV signal (the user's choice: the sim never makes a call wait for KV blocks); `overload_guard` on with affinity off is refused by `routing-values.sh` and `experiment.py` (the user's choice). Both limits are whole numbers and the profile's alone, like `run_ttl_seconds`.
- Files beyond card 40's first list, agreed while planning: `gateway/go.mod` (prometheus/client_golang v1.23.2 from indirect to direct for `thesis_picker_decisions_total`, no new module), `loadgen/load_generator/experiment.py` and its tests (the limits would have read as rules on, and every default variant refused), `loadgen/tests/test_routing_values.py` (its sample profile gains the limits).
- Two existing tests changed their input, both for the new spec, not to pass: `test_plugin_on_puts_the_run_router_before_the_defaults_scorers` turns affinity on with the guard, now required; `TestFactoryReadsEveryParameter` gives the two new required parameters.
- The counter is on controller-runtime's registry, which the picker serves on 9090 behind its metrics auth; a unit test reads it, the done-when read the logs.
- **Before the run, the working tree had Windows line endings:** `~/.gitconfig` had `core.autocrlf = true` (set that day), so the switch back to feature/phase-3 wrote CRLF into 444 files stored with LF, and every bash script failed (`$'\r': command not found`). With the user's OK: `core.autocrlf input`, the `\r` stripped from exactly those files, the index refreshed with no content change. The 21 CSVs stored with CRLF were left as they are.
- Size: 967 added and 85 removed lines with tests, without this entry and the PLAN row, over PLAN rule 1's rough 200, as P3.3 and P3.4.
- **Fresh-eyes review** (a separate agent, read-only; `go test -race`, golangci-lint, pytest 1596, pre-commit all passed on its run): no correctness bug; the upstream facts the comments state hold in v0.11.0's source; the changed tests are spec changes, not weakened. It recomputed every number here and corrected four in this entry (burst p50, the 24 calls, 10 of 12 spills followed by a call back, the times' zone) and two claims the logs cannot prove (that steady-long's queues never passed 1, and which calls reset the timer), all fixed above; a comment on `overloadedSeconds` (since the timer started, which a remap restarts) and an error message in `experiment.py`, fixed. Left, as the review suggested: a remap verdict restarts the pod's timer in Filter, so a call that fails before PreRequest uses up that window's remap and moves no run (rare); the timers assume the filter gets the whole pool, which P3.6 must keep true or change; the guard does not check `Metrics.UpdateTime`, so a pod whose scrapes fail keeps its last queue; pinned lines carry no queue and spills no time over the threshold, which P3.7 could add to show the hysteresis live; `versions.md` lists llm-d-router and controller-runtime only among Go modules, not client_golang (not in this card's files: the user's call); the done-when writes `/tmp/overload-on.yaml` by hand.
- What it does not show: one seed per pattern, on sim; remap on a live cluster; how the limits should be set (P3.7 measures them on real pods, where calls also wait for KV blocks).

### 2026-11-11 · P3.4 · green (second run; the first tested nothing)
Command: `make down` · `make up PROFILE=sim` · `make pod-removed EXPERIMENT=experiments/pod-removed.yaml` (steady-long, seed 6, delete at 120 s, settle 5 s; hash 346f89bc516e, 12:09-12:27), on the user's run, on the code before the fixes below · `make test` (1573 Python, `go test` of `gateway/runrouter`, 22 training) and `make lint` (all hooks passed) on the final code, on Claude's run
Result:
- **`pod-removed: passed`.** 20 runs, 153 calls, 0 failed. Files: `experiments/results/pod-removed-346f89bc516e{.jsonl,.jsonl.log,-picker.log,.meta.json}`.
  | group | calls | failed |
  |---|---|---|
  | finished before | 23 | 0 |
  | running at the delete | 2 | 0 |
  | sent during the settle | 2 | 0 |
  | sent after | 126 | 0 |
- **The pod went with two runs on it, and both went on on the other pod.** At 123.8 s the picker's log held live pins `{5lqzg: 0, nw4h2: 3}` (one of the three was set-routing's probe, below), and nw4h2 was deleted. Its two runs, tau2_telecom-963-2 and hotpotqa-124-4, each had one `remapped` line from `nw4h2-rank-0`: telecom's step 10 at +2.0 s (inside the settle), hotpotqa's step 2 at +9.3 s, both to 5lqzg, and every later step `pinned` there. 0 calls sent after the settle went to nw4h2.
- **The simulator drained.** Both calls running on nw4h2 at the delete finished: telecom's step 9 at +0.6 s, hotpotqa's step 1 at +7.9 s (18.7 s long). The pod was gone 10.5 s after the delete was asked for; in the first run, with nothing running on it, 1.0 s. So "running at the delete" was 2 calls, 0 failed, the 30 s drain llm-d-inference-sim v1.0.0's source shows, not a retry.
- **The end of run reaches the picker on the cluster:** 20 of 20 replayed runs have a `Run ended` line, in both runs (first seen here; P3.3's run had no picker log).
- The replacement pod (zf4dv) took its first call 181.5 s after the delete (the simulator's 140 s start plus scheduling) and served 21 calls, all of runs that started after it: a pin holds a run on the pod that stayed.
Notes:
- **First run, 10:21-10:39 (hash 07fcbf93ea76), red: nothing tested.** 153 calls, 0 failed, 20 of 20 Run ended, but the pod deleted, the first Ready pod by name (2mn9p), held no active run at 121.8 s: its one run, tau2_retail-867-1, had ended at 97 s, and both runs active then (tau2_telecom-963-2, hotpotqa-124-4) were on the other pod. The report also listed that ended run as pinned at the delete (fixed: only runs not finished by the delete count), and it compared the picker's endpoint names, `<pod>-rank-0` (llm-d-router's `createEndpointNamespacedName`), with plain pod names, which would have failed a run it did test. Decided with the user: the run deletes the Ready pod with the most live pins in the picker's log at the delete, ties by name; the experiment file's comment says why, so its hash changed and the first run's files stay.
- **After the passing run, one fix without a rerun (decided with the user):** kubectl's `--since-time` returned set-routing's probe pick although it was logged before the window started (the flag keeps whole seconds), so it counted as a third pin on nw4h2. `live_pins` now also skips lines whose own timestamp is before the window. On this run's picker log the fixed code chooses nw4h2 again, `{5lqzg: 0, nw4h2: 2}`, with the window's start estimated from the replay's first call (the passing run did not save it; the `.meta.json` now has `picker_log_since`). The committed code is that fix on top of the code that passed.
- **Fresh-eyes review, fixed without a rerun (decided with the user), none of it changing the pod chosen or the verdict:** a pod that outlives the 120 s wait no longer ends the run without a report (`gone_ms` null, printed); a delete thread that dies on anything but kubectl's error is named as such, not as a replay that ended before the delete; the first switch of the picker is inside the `try`, so a switch that fails halfway is put back; "running at the delete" now also counts the calls on the deleted pod, 2 of 2 in this run, 0 failed (a call with no reply counts by its run's pin); tests for those paths and for `main`. Comments made exact: the simulator's drain lasts until the pod's 30 s grace period, when the kubelet kills it; the pins are counted about 2 s before the delete, while the picker's log is fetched.
- **Second fresh-eyes review:** no correctness bug; it recomputed every number above from the result files with the final code. Left for P4.4, which reuses this code: on an error after the replay (the replacement not Ready in 900 s, a failed delete, a dead delete thread) no picker log, meta or report is written, and the `finally`'s set-routing restarts the picker, so its log is lost; the cluster's profile is not checked against the file's, only the Ready count (as `make replay`); a dead delete thread's traceback goes to stderr, not the kept `.log`; any `kubectl wait` failure reads as not gone; a failed call sent long before the delete counts as running at it. `pod-removed-346f89bc516e.meta.json` was written by the code before the fixes: `live_pins_at_delete` nw4h2 3, no `running_on_deleted` or `picker_log_since`.
- Size: about 1,200 changed lines with tests, over PLAN rule 1's rough 200, as P2.3 and P3.3. One existing Go case changed its expected reason from first to remapped (`plugin_test.go`): the new behaviour its P3.3 comment announced for P3.4, not a test bent to pass.
- What it does not show: 2 tested runs on one seed, on sim. Both remaps followed a call that the deleted pod finished while draining; a call cut off mid-reply never happened here, and a replay would not retry it (P4.4). Two calls of one run that pass the filter together with no pin to hold them may go to two pods, the second logged as remapped though no pod left (plugin.go); neither the replayer (fan-out on steps 2..n only, `plan.py`) nor the agent runtime (one call at a time) sends that today. P3.6.

### 2026-11-11 · P3.3 · red (hit rate not above default's)
Command: `make down` · `make up` (real, 2 pods) · `make experiment NAME=affinity` (default 01:03-01:41, affinity 01:47-02:25, hash 247bb2ccf91c) · `make experiment-compare CSVS=experiments/results/affinity-247bb2ccf91c.csv STALL_SECONDS=5` · `make test` (Python, `go test` of `gateway/runrouter`, 22 training) and `make lint` (all hooks passed), on the user's run
Result:
- 309 calls per variant, 0 failed; the numbers leave out the first 5 runs: 35 of 35 runs and 278 calls in each. Files: `experiments/results/affinity-247bb2ccf91c{.csv,.meta.json,-default.jsonl,-affinity.jsonl}`, `experiments/graphs/affinity-247bb2ccf91c.png`.
- **Pins hold: affinity moved 0 of 243 later steps**, default 44.
- **Hit rate not above default's: affinity 0.807, default 0.821**, both inside default's four-run range 0.794-0.836, so no detectable gain overall.
- **Run by run, affinity raised the hit rate where default had moved the run.** Of the 15 runs default moved a step in, affinity was higher in 12, default in 2, the same in 1. Of the other 20, where affinity changed no pick, 3 higher, 3 lower, 14 the same: the spread with no routing change. Over all 35: affinity higher in 15, default in 5, the same in 15. For example tau2_airline-764-7 0.224 to 0.709, bfcl-522-11 0.707 to 0.888, gaia_dev-310-8 0.347 to 0.658.
- **Under the KV limit, affinity left 64,698 prompt tokens uncached against default's 91,505** (`make experiment-compare`'s split, there since P2.5), 29% fewer; over it, 23 calls against 16, which is where the overall rate went.
- **The two it lowered are one collision**, bfcl-561-22 (0.686 to 0.263) and bfcl-565-21 (0.745 to 0.528): prompts of about 3.4k tokens each, both pinned to vllm-57d6548d4f-2rwqc at once, 10-11k tokens on a pod that holds 4,384. All 20 of affinity's stayed later steps short of their previous prompt in cache (`report_lines`' new line: 20 of 243; default 2 of 199) are theirs, over the KV limit, on that pod; over-limit calls 23 against default's 16. Default had moved one of the two away.
- Default's 44 moved steps found 56% of their prompt cached against 95% for its 199 stayed ones: 45k of about 609k prompt tokens were all affinity could win back on this trace, at most about 0.07 of hit rate (summed from the CSV's moved column by hand, in no report).
Notes:
- The per-run reading was chosen after the overall number was seen (card 38, decided with the user); grouping by the runs default moved follows from where a pin changes a pick, not from the outcome, but it is one replay of one seed. `make experiment-compare` gained the per-run hit rate for it (`experiment_compare.py`, added to the card's files).
- What P3.3 alone shows: a pin with no overload rule keeps a run's cache wherever its pod has room, and loses it to eviction when two long runs share a pod over its KV limit. P3.5's guard as worded watches the queue; this collision is cache pressure, and whether the queue grew too is not in the CSV. A point for P3.5's planning.
- No latency claim (card 38): affinity's run times were 16.1% shorter, but its generation was 142.8 ms per token against default's 170.6, so the host ran faster in the second variant, as on 2026-11-08.
- The picker's log was not read: the laptop restarted at 08:26, after the experiment had finished at 02:25, and the pods with it. 0 of 243 moved is the filter's evidence.
- Card 38's tolerance, a stayed step at least its previous prompt less 24 cached: every stayed step under the KV limit met it, in both variants.

### 2026-11-10 · P3.2 · green
Command: `make down` · `make up PROFILE=sim` · `bash infra/set-routing.sh sim /tmp/p3.2-routing.yaml` (the file: `routing: {plugin: true}`) · `kubectl logs deployment/vllm-pool-epp | grep thesis-run-router` · `make replay TRACE=experiments/results/traces/record-demo-e1044feb534c-d86ed436c5b2-5554fcf81b09.jsonl PATTERN=steady-fan-out PROFILE=sim OUT=experiments/results/replays/p3.2-plugin-on-2.jsonl` · `kubectl logs … | grep '"Run call picked"' | grep -vc set-routing-probe` · `bash infra/set-routing.sh sim` and the grep again. `make test` (1468 Python, `go test` of `gateway/runrouter`, 22 training), `make lint` (all hooks passed), on the user's run after both reviews
Result:
- **The picker loads thesis-run-router with the default's scorers, and serves through it.** Its "Plugin loaded" line names every rule false; the scheduler's config after phase two lists `Filters: [thesis-run-router, utilization-detector]` and the default's scorers with weights 2, 2, 3, picker max-score-picker. The replay: 5 runs, 15 calls, 0 failed. Picks were not compared with a plugin-off run on the same trace; the filter returns its input by its unit tests.
- **The plugin is on the request path:** 15 "Run call picked" lines carry `run-id`, one per replayed call, besides set-routing's own probe.
- **The switch works both ways:** `set-routing: /tmp/p3.2-routing.yaml is serving, on try 1` (revision 4), then `set-routing: config/sim.yaml is serving, on try 1` (revision 5), after which the picker's log names thesis-run-router 0 times.
Notes:
- `set-routing.sh` failed twice on the cluster before this run, both in lines no unit test reaches, so the first replay ran on the default picker; its file, named plugin-on, was deleted. First, `yq -e 'keys == ["routing"]'` is always false: yq v4.54.1 does not compare arrays with `==`; the keys are now counted. Second, `${file:-the profile's routing}` inside double quotes opened a quote, which bash found only when it reached the probe loop, after the Helm upgrade had gone through. `bash -n` would have caught it; `make lint` runs neither it nor shellcheck, which is not installed. `loadgen/tests/test_routing_values.py` now runs both scripts, the probe loop included, with fake helm, kubectl and curl.
- The run above was on `set-routing.sh` as committed; `routing-values.sh`'s refusals (a missing or extra routing key, a section that is not a map, a rule on while plugin is off) and `install-gateway.sh` building the routing values before any install came after it, from two fresh-eyes reviews. Rerun on the reviewed scripts (23:12-23:19): `make down`, `make up PROFILE=sim` (`install-gateway.sh sim` installed `vllm-pool` revision 1 and rolled out the gateway), `set-routing.sh sim /tmp/p3.2-routing.yaml` → `/tmp/p3.2-routing.yaml is serving, on try 1` (revision 2), `set-routing.sh sim` → `config/sim.yaml is serving, on try 1` (revision 3).
- The chart's default config names no picker and gets `utilization-detector` as a filter by the loader's defaults, in `thesis-plugins.yaml` as in `default-plugins.yaml`: the default picker's log after the switch back reads `Filters: [utilization-detector/utilization-detector]`.

### 2026-11-10 · P3.1 · green
Command: `make down` · `make up PROFILE=sim` · `bash infra/set-routing.sh sim infra/helm/router-upstream-values.yaml`, then `bash infra/set-routing.sh sim` · `make experiment NAME=self-built-check` (upstream 17:32-18:09, self-built 18:13-18:50, upstream-again 18:54-19:32, hash e141b17ac44c). Before the cluster: `go build`, `go test ./...`, `golangci-lint run`, `docker build`, and `--help` of both images diffed
Result:
- **The picker built from `gateway/` picks as upstream's image does, on every number card 36 names.** 35 of 35 runs in each variant, 278 calls in the numbers (309 replayed), 0 failed.
  | | upstream | self-built | upstream-again | upstream spread | self-built inside it |
  |---|---|---|---|---|---|
  | prefix-cache hit rate | 0.892 | 0.892 | 0.891 | 0.891-0.892 | yes |
  | later steps moved, of 243 | 2 | 2 | 2 | 2 | yes |
  | share of picks that switched pod | 0.279 | 0.282 | 0.295 | 0.279-0.295 | yes |
  | median run, s | 28.07 | 28.07 | 28.06 | | |
  | calls over the KV limit | 4 | 4 | 1 | | |
  | clock jumps | 69 | 22 | 35 | | |
- Each variant ran the image it names, by `helm history vllm-pool`: revision 4 upstream's digest (17:31), 5 `thesis/picker:34d311a905f1` (18:11), 6 upstream's (18:53), 7 `thesis/picker` again when the experiment put the default back (19:32). The switch check before it: revisions 2 and 3 (17:17, 17:18), both directions.
- The image itself: its `--help` text is upstream's to the byte but for the timestamp of the start-up log line, which carries the same `commit-sha a5cbe600…` and `build-ref v0.11.0`; same user (65532), entrypoint, ports and layer count (14); 103 MB, upstream's 104 MB. All 110 module versions in `gateway/go.mod` are those of llm-d-router v0.11.0's `go.mod`.
- Cost: the first `go build` took 119 s, one compile process at most 1.4 GB of memory; the first `docker build` 336 s. `make test` (1431 passed, `go test` compiles the module, no test files yet) and `make lint` (golangci-lint 0 issues) pass on Claude's run.
Notes:
- **What this check does not cover.** On sim the default picker moved 2 of 243 later steps, against 27-43 on real pods (Gate 2), and its hit rate is 0.89 against 0.79-0.84 there. So it shows the two builds agree where the prefix scorer decides; moves driven by queues and KV use under load barely happen here. A difference that only shows under that load would not show in this check.
- The picks per pod differ between the three runs (184/125, 172/137, 166/143) while the summary numbers agree; pod names change with each restart, so the split is not comparable pod by pod.
- 22-69 clock jumps per variant (Gate 2's runs had none, P2.5's 67-70); the largest gap deviation was 1-2 ms, so the replay kept its timing. Cause not looked into.
- Found while planning (card 36): `--set` overrides every values file, so the tag goes in a values file before the variant's, else the upstream variants would have run our image; `set-routing.sh` only reads the tag and never asks for sudo; `values: null` in an experiment file now means the self-built picker, `baseline*.yaml` included.
- Two stops on the way, neither in a result: a `set-routing.sh` stopped while it waited (2026-11-10 00:38) left the `vllm-pool` release `pending-upgrade`, and Helm refused every later upgrade ("another operation is in progress") until `make down` removed it; a first `make experiment` stopped at its Ready check (`[] are Ready, the profile has 2 replicas`) while the sim pods were still in their 140 s cold start after a `kubectl rollout restart` at 17:26:17 (what ran it was not seen; only `infra/restart-vllm.sh` does).

---

### 2026-11-08 · Gate 2 · green
Command: `wsl --shutdown` · `make down` · `make up` · `vmstat -t 10` beside the run · `make experiment NAME=baseline` (round-robin 13:33-14:10, default 14:15-14:52, hash b0cd8658ff58) · `make experiment-compare CSVS=experiments/results/baseline-b0cd8658ff58.csv STALL_SECONDS=5`, laptop idle. Then the same fresh start, `vmstat -t 10` and `nvidia-smi -l 5` beside it, `make experiment NAME=baseline-reversed` (default 18:36-19:13, round-robin 19:18-19:55, hash 694f06470e98) · `make experiment-compare` on both CSVs, laptop idle
Result:
- **The baseline regenerates from one command, in both orders.** All four variants 35 of 35 runs, 278 calls in the numbers (309 replayed), 0 failed; CSV, meta and graph written.
  | | 13:33 round-robin (first) | 13:33 default (second) | 18:36 default (first) | 18:36 round-robin (second) | P2.5 round-robin | P2.5 default |
  |---|---|---|---|---|---|---|
  | total run time, s | 1,512.2 | 1,370.2 | 1,125.4 | 1,158.5 | 1,255.0 and 1,174.2 | 1,096.0 and 1,076.7 |
  | median run, s | 37.28 | 34.55 | 27.68 | 29.32 | 27.89 and 28.38 | 27.15 and 27.53 |
  | total TTFT, s | 393.7 | 342.6 | 182.5 | 252.6 | 289.0 and 245.4 | 154.4 and 137.3 |
  | total generation, s | 1,118.0 | 1,027.1 | 942.4 | 905.4 | 965.4 and 928.2 | 941.1 and 938.8 |
  | generation, ms per token | 142.8 | 144.4 | 141.2 | 139.6 | 147.7 and 143.5 | 146.0 and 149.0 |
  | prefix-cache hit rate | 0.727 | 0.794 | 0.815 | 0.737 | 0.719 and 0.727 | 0.836 and 0.816 |
  | later steps moved, of 243 | 161 | 43 | 32 | 161 | 161 and 164 | 27 and 31 |
  | calls over the KV limit | 31 | 15 | 14 | 24 | 32 and 28 | 7 and 12 |
  | clock jumps | 0 | 0 | 0 | 0 | 67 and 70 | 69 and 70 |
- **Default is ahead in both orders, by much less than the first order said.** Default took 142.0 s (9.4%) less total run time than round-robin at 13:33 and 33.1 s (2.9%) less at 18:36. Over both orders it is 87.5 s (6.6%) less; P2.5's two orders gave 10.6%. Default was faster in 20 of 35 runs, per-run median difference -0.50 s. Without the 2 runs that favour default most the gain is 0.7%, and without the 5 most it turns to 2.1% against default, so most of it is a few runs, as in P2.5.
- **The first-token part always favours default; the generation part follows the order.** A picker cannot change the tokens generated, so a generation difference between variants is the host or the place in the order.
  | default minus round-robin, s | 11-03, round-robin first | 11-03, default first | 11-08 13:33, round-robin first | 11-08 18:36, default first |
  |---|---|---|---|---|
  | total run time | -159.0 | -97.5 | -142.0 | -33.1 |
  | of which TTFT | -134.6 | -108.1 | -51.1 | -70.1 |
  | of which generation | -24.3 | +10.6 | -90.9 | +37.0 |

  The variant that ran second generated faster in all four chains (24.3, 10.6, 90.9 and 37.0 s). Four chains are too few to call that a rule, and an earlier P2.5 attempt went the other way (second 14.5% slower, in `baseline-reversed.yaml`'s header).
- **Simulator (decided by the user, 2026-11-08):** counts as validated with a stated limit. P2.9's call-duration and run-completion medians are within 15% of real pods at 1 and 2 pods (TTFT p50 at 1 pod misses, 22.8%); its p95s read 18-91% low, because a real pod waits for KV blocks. P5.2 labels simulated p95 figures optimistic and shows them next to the real 1↔2 numbers. PLAN.md's Gate 2 line and P5.2 row say so.
- `vmstat`: almost no swapping in either variant (median 2 KB/s in, 0 out; one sample over 1 MB/s; 361-624 MiB swapped, free memory never under 91 MiB). File: `experiments/results/baseline-vmstat-2026-11-08.txt`. The 18:36 run: the same (median 1-2 KB/s in, 0 out; at most 574 MiB swapped, free memory never under 96 MiB, CPU 93% idle at the median). File: `experiments/results/baseline-reversed-vmstat-2026-11-08.txt`.
- GPU at 18:36, sampled every 5 s: when not idle, clock median 1,980-1,987 MHz, 32-33 W, 54 °C median and 69 °C at most, the same as 2026-11-03 (1,980-1,991 MHz, 31-34 W, 55-58 °C, sampled every 30 s). The power-cap bit is set in 4 of 1,073 samples. File: `experiments/results/baseline-reversed-gpu-2026-11-08.csv`. Armoury Crate was in Performance mode, the same as for P2.5 (the user's report).
Notes:
- **The 13:33 run was 20-29% slower in total than P2.5's (2026-11-03); the 18:36 run was not.** At 13:33 total run time is up 20.5-28.8% on round-robin and 25.0-27.3% on default, with medians 7-9 s higher, while the median ms per token is the same. Total generation is up 9-20% and total TTFT 36-150%. At 18:36, on the same code and the same day, default's total run time is 2.7-4.5% above P2.5's and round-robin's 1.3-7.7% below, with generation at P2.5's level, so the code did not cause the slowdown.
- **Where the 13:33 slowdown sits, and what is not known.** Calls running alone were as fast as ever at 13:33 (132-137 ms per token). Calls overlapping the other pod took a median 257.5 ms per token on round-robin and 182.7 on default, against 152.7-165.2 at 18:36 and 156.3-163.9 on 2026-11-03. These are from a one-off script over the jsonl files, not in the repo. Why GPU sharing between the pods got worse at 13:33 is not known: that run had no GPU log, and the 18:36 log shows a healthy GPU in a run that was not slow. Swap and CPU are ruled out.
- **So comparing variants within one run is not enough.** Absolute times are not comparable between days, and a bad stretch can hit one variant of one run: the 9.4% from the 13:33 run alone overstated default's gain. P5 runs each comparison in both orders, repeated, with a GPU log beside it, and reports first-token and generation time apart (PLAN.md, Phase 5).
- The red try before this one differed in two ways at once (laptop in use, VM full and swapping), so this run does not tell which of them caused the 120 s timeouts.

---

### 2026-11-08 · Gate 2, first baseline try · red
Command: `make experiment NAME=baseline` (2026-11-08 11:24 to 12:45, hash b0cd8658ff58, after a note line in `experiments/baseline.yaml` gave it a new hash); a first attempt stopped at its Ready check (`[] are Ready, the profile has 2 replicas`) while the pods were still restarting from an interrupted run.
Result:
- round-robin: 26 of 35 runs finished, 212 calls, 9 failed; run time median 52.62 s; generation 146.6 ms per token. default: 17 of 35 runs finished, 157 calls, 18 failed; median 52.36 s; 150.2 ms per token. P2.5's run of the same load: 35 of 35, no call failed, medians 27-28 s.
- Every failure is a `TimeoutError` (`agent.llm_timeout_seconds` 120); a run stops at its first failed call. They come at the same times in both variants, about 175-300 s and 890-1320 s into the replay, where its load peaks.
- vLLM's own 10 s stats in those stretches: 1 request running at about 1 token/s on each pod, against about 7 at 146 ms per token.
Notes:
- The laptop was in use during the run (the user, 2026-11-08). The WSL VM is at its 10 GB cap (`.wslconfig`): 1.4 GB available and swapping 1-2 MB/s in and out with the cluster idle after the run. Which of the two slowed vLLM is not known.
- Files moved to `experiments/results/gate2-baseline-laptop-in-use/`, as P2.5's first run was. Decided with the user: run again after `wsl --shutdown` and `make up`, with the laptop idle and `vmstat` logged beside it.

---

### 2026-11-08 · P2.12 · green
Command: `kubectl scale deployment/vllm --replicas=1` · `make vllm-deploy PROFILE=real` (before and after the fix) · `make test` · `make lint`
Result:
- Before: `Error: UPGRADE FAILED: conflict occurred while applying object default/vllm apps/v1, Kind=Deployment: Apply failed with 1 conflict: conflict with "kubectl" with subresource "scale" using apps/v1: .spec.replicas`, the failure that ended P2.8c's `make calibrate`.
- After adding `--force-conflicts` to `helm upgrade` in `vllm-deploy` and `sim-deploy`: `Release "vllm" has been upgraded`, revision 3, rollout finished with 2 pods Running (the kept one 23 min old, the new one 2 min).
- `make test` 1431 + 22 passed (the root count includes P2.10a's app tests), `make lint` green.
Notes:
- `make sim-deploy` got the same flag and was not run; it needs a sim cluster.

---

### 2026-11-08 · P2.10b · green
Command: `make test` · `make lint` · `make down` · `make up` · `make app-forward` · curl register / login on `localhost:8081` · `kubectl delete pod -l app.kubernetes.io/name=app` · `make reset-app`
Result:
- `make test` passed (training 22 of 22), `make lint` green, on the tree with P2.10a merged (35e1fa4).
- `make up` (real) found `thesis/app:c286d44790b3` already in k3s from an earlier deploy, created the ConfigMap, Deployment and Service, and left the claim `app-data` (Bound, local-path, 1Gi) `unchanged`. `make down` deleted the app's Deployment, Service and ConfigMap and not the claim.
- `a@b.c` was registered before `make down` (the claim was 14 min old at `make up`). After `make down`, `make up` and a deleted pod: register 409 (the user is still there), login 200 with `set-cookie: session=…; HttpOnly; Max-Age=86400; Path=/; SameSite=strict; Secure`.
- `make reset-app`: removed the file and rolled out a new pod. Then login 401, register 201.
Notes:
- Every pod restart drops `make app-forward`, so the first curl after one prints `000` (no connection) until the forward is started again; this happened twice, once after the pod delete and once after `make reset-app`.
- The app does not use the GPU; on PROFILE=sim it is not deployed (as the agent is not).

---

### 2026-11-07 · P2.9 · red
Command: `make test` · `make lint` · `rm experiments/results/validate-sim-5593507542a4-real-1pod.jsonl` · `make experiment NAME=validate-sim` (2026-11-07 16:07 to 19:05)
Result:
- The second run, after P2.8c's recalibration (282c22d), under a note in `experiments/validate-sim.yaml` (hash 5593507542a4). Its first try stopped after real-1pod: the sim install hit `conflict with "kubectl" with subresource "scale" using apps/v1: .spec.replicas`, because helm 4's `uninstall --wait` had returned while the old Deployment was still being deleted. `LiveCluster.deploy` now waits for it (`kubectl wait --for=delete`); the run's real-1pod file was deleted and all four variants ran again, every profile switch going through.
- 309 calls per variant; the numbers leave out the first 5 runs. real-1pod 35 of 35 runs, 278 calls, 0 failed; sim-1pod the same; real-2pods 34 of 35 runs, 271 calls, 1 failed; sim-2pods 35 of 35, 278 calls, 0 failed. Files: `experiments/results/validate-sim-5593507542a4{.csv,.meta.json,-<variant>.jsonl}`, `experiments/graphs/validate-sim-5593507542a4.png`, `sim/validation-5593507542a4.csv`.
- **1 pod: 2 of 7 metrics within 0.15, a miss** (first run 4 of 7).
  | metric | real | sim | error | |
  |---|---|---|---|---|
  | TTFT p50, ms | 408 | 315 | 0.228 | miss |
  | TTFT p95, ms | 8,627 | 749 | 0.913 | miss |
  | call duration p50, ms | 2,704 | 2,319 | 0.142 | within |
  | call duration p95, ms | 16,755 | 11,746 | 0.299 | miss |
  | run completion p50, s | 29.2 | 28.5 | 0.025 | within |
  | run completion p95, s | 104.2 | 69.1 | 0.337 | miss |
  | prefix-cache hit rate | 0.764 | 0.891 | 0.167 | miss |
- **2 pods: 4 of 7 within, a miss** (first run 1 of 7).
  | metric | real | sim | error | |
  |---|---|---|---|---|
  | TTFT p50, ms | 376 | 322 | 0.144 | within |
  | TTFT p95, ms | 1,530 | 568 | 0.629 | miss |
  | call duration p50, ms | 2,340 | 2,322 | 0.008 | within |
  | call duration p95, ms | 13,469 | 10,997 | 0.184 | miss |
  | run completion p50, s | 28.4 | 28.1 | 0.010 | within |
  | run completion p95, s | 94.0 | 69.2 | 0.264 | miss |
  | prefix-cache hit rate | 0.840 | 0.889 | 0.058 | within |
- Generation, ms per token: real-1pod 140.3, sim-1pod 154.6, real-2pods 155.1, sim-2pods 154.7. Warm-up calls, ms to first token: 339.2, 329.8, 390.4, 330.0; a real pod's first warm-up call took 3.6 s (1 pod), 3.9 and 16.4 s (2 pods).
- Over the real KV limit of 4,384 tokens per pod: real-1pod 80 calls, TTFT p50 2.65 s, p95 14.01 s; sim-1pod 74 calls, p50 0.31 s, p95 2.06 s. Under it: real-1pod 198 calls, 0.35 / 0.60 s; sim-1pod 204, 0.32 / 0.67 s. On 2 pods 11 real and 3 simulated calls were over it (real p95 9.69 s).
- The picker on 2 pods: real moved 28 of 235 later steps (share that switched pod 0.30, picks 142 + 159), sim 10 of 243 (0.26, 133 + 176).
- The failed call: `bfcl-561-22` step 4 on real-2pods, a 3,358-token prompt, recorded with no reply (no duration, TTFT or pod), so its run stopped there. Why is not in the replay's file; real-2pods' largest gap deviation, 1,097 ms, is that variant's alone (the others 1-3 ms). Clock jumps per variant: 70, 68, 70, 69.
Notes:
- **The medians now match, the tails do not.** The recalibration moved simulated generation from 191.7 to 154.6 ms per token, 10% above real's 140.3 at 1 pod and equal to real's 155.1 at 2. Call-duration and run-completion p50 are within at both counts, TTFT p50 at 2 pods. Every p95 misses at both counts, by 18-91%, with sim low.
- **The tail misses are the KV waiting, which no recalibration changes.** At 1 pod 29% of real calls (80 of 278) were over the KV limit, and on a real pod they wait for free blocks: TTFT p95 14.0 s over the limit, against 2.1 s on sim, whose 2 request slots wait less. Under the limit the two agree (p50 0.35 against 0.32 s). That also lifts real's TTFT p50 over all calls (0.408 against 0.315 s) and makes the slow runs slower (run p95 104 against 69 s). On 2 pods only 11 calls were over the limit, so its tails miss by less. This is the count-based waiting `sim/calibration.md` lists. In the first run the slower simulated generation hid it at the 1-pod p95s (two passes by errors cancelling, P2.9a); with generation close, the tail error shows.
- **The hit rate misses at 1 pod by 0.017 over the tolerance** (0.891 against 0.764), the 1.9x simulated cache (512 blocks against 274) evicting later, as stated in P2.7. At 2 pods, with less pressure on each cache, it is within.
- **The host moved again between nights, both ways.** Real 1-pod generation was 123.1 ms per token in P2.9a and 140.3 tonight, 14% apart under the same file and load; P2.8c's table on P2.9a's night gave 154.2. So both the night and the kind of call move per-token time, by about the tolerance each.
- **P2.9a's "2 real pods are slower than 1" did not hold tonight.** Real 2-pod generation was 155.1 ms per token (P2.9a 239.5, P2.8a's 2-pod table 311.4) and the run median 28.4 s against 29.2 on 1 pod (P2.9a 45.9 against 25.8). How much two pods sharing the GPU slow each other varies 2x between nights, cause not known. P4.5's real 1↔2 validation should run more than once.
- **What this means for P4/P5 (not decided here).** A simulated pod gives median call and run times within 15% of a real one at 1 and 2 pods, and tails 18-34% low on call duration and run completion, 63-91% low on TTFT. Autoscaling results on sim that use p95 latency will look better than real pods would. The PLAN risk row's answer is to report the error openly; whether Gate 2's "simulator validated" holds on medians alone is the user's call.
- Reported, not changed: `make calibrate`'s final redeploy fails the same way after a 1-pod file (P2.8c); it needs its own task.

---

### 2026-11-07 · P2.8c · green
Command: `make down` · `make up` · `rm sim/calibration-5553d79b34d7-lora-1pod.csv sim/calibration-5553d79b34d7-lora-1pod.meta.json` · `make calibrate` (2026-11-07 01:33-03:29) · `make test` · `make lint`
Result:
- `make calibrate` redid the deleted file only, under the same hash 5553d79b34d7 and profile sha256 (c5ad930c…): 48 of 48 cells, one pod (vllm-5c9565db76-rmdd7), clock drift −2.5% (P2.8a's file −3.0%), warm-up TTFTs 15,729 and 486 ms. Then the step that puts real back at 2 pods failed: `helm upgrade` refused with `conflict with "kubectl" with subresource "scale" using apps/v1: .spec.replicas`, after the table was written. The first table stays in git (638d336).
- `make test`: 1,392 Python tests and 22 training tests passed. `make lint`: every hook passed (golangci-lint had no files).
- Remapped by `sim/calibrator/mapping.py`, rules unchanged; `sim/tests/test_calibration_mapping.py` holds `config/sim.yaml` to the new table.
  | value | from | P2.8a table | P2.8c table |
  |---|---|---|---|
  | prefill_overhead | intercept of the concurrency-1 TTFT line | 343ms (343.4) | 298ms (298.5) |
  | prefill_time_per_token | slope of that line | 137us (0.1374) | 146us (0.1461) |
  | inter_token_latency | median per-token p50 at concurrency 1 | 191ms (190.6) | 154ms (154.2) |
  | time_factor_under_load | per-token at 2 over at 1, never under 1 | 1.0 (0.77) | 1.0 (0.99) |
  | startup_duration | cold starts, less the line's warm TTFT | 140s (126 + 14.3 − 0.48) | 140s (126 + 14.3 − 0.45) |
- Per-token p50, ms: concurrency 1, 147-186 (P2.8a 140-198, its first 9 cells 187-198); concurrency 2, 4, 8, medians 152.9, 157.2, 155.7 (146-164 per cell; P2.8a 135-166). The concurrency-1 line misses a cell by up to 95 ms (P2.8a 146). TTFT p50 within 10% of P2.8a's in 32 of 48 cells (−24% to +27%); at concurrency 1 the slow stretch's cells are 15-24% lower, which lowers the line's intercept.
Notes:
- **The slow stretch did not come back.** P2.8a's first 9 cells were a one-off; this table is flat across concurrency and in time. So the token gap drops 19% and the load ratio becomes 0.99, close to the 1.0 the mapping kept.
- **It contradicts P2.9a's explanation.** P2.9a's real 1-pod replay ended at 22:09 and generated at 123.1 ms per token; this table, the same night from 01:33, gives 154.2 by the same formula (time after the first token over the tokens after it). So "the host was faster tonight" does not hold: a replay's calls generate faster than the table's 64-token calls on the same host. Cause not known (the replay's replies are longer and carry the agent's tool calls; not checked). The simulated replies will likely still run ~25% slower than a real replay's, so P2.9's rerun may miss call-duration and run-completion p50 again. That is reported, as decided, not corrected here.
- **The failed redeploy (reported, outside the card).** `make calibrate` sets the pod count with `kubectl scale`, which then owns `.spec.replicas`; Helm 4 upgrades by server-side apply and refuses to change a field another manager owns. This file left 1 pod and real wants 2. P2.8a's last file ended at 2, the same value, so it did not hit this (inferred). The fix is in `sim/calibrator/calibrate.py` or the Makefile's `vllm-deploy`, needs its own task before the next `make calibrate`. `make experiment` uninstalls the release before it deploys, so P2.9's rerun is not affected. The cluster was left with release `vllm` failed at revision 3 and 1 Ready pod.

---

### 2026-11-07 · P2.9a · red
Command: `make test` · `make lint` · `make experiment NAME=validate-sim` (2026-11-06 21:31 to 2026-11-07 00:24; the three chained after a 30-min wait, output in the user's terminal log)
Result:
- `make test`: 1,392 Python tests and 22 training tests passed. `make lint`: every hook passed.
- Four replays of pattern `baseline` at seed 6 on the converted trace (`convert-apb-ca5fc26bbb1d-cd81f326aece.jsonl`), 309 calls each, none failed. The numbers leave out the first 5 runs (35 runs, 278 calls). Each variant started on a fresh deploy of its profile's vLLM release, in pairs: real-1pod 21:31-22:09, sim-1pod 22:15-22:53, real-2pods 23:00-23:39, sim-2pods 23:45-00:24. Files: `experiments/results/validate-sim-128acd3c5a3b{.csv,.meta.json,-<variant>.jsonl}`, `experiments/graphs/validate-sim-128acd3c5a3b.png`, `sim/validation-128acd3c5a3b.csv`.
- **1 pod: 4 of 7 metrics within 0.15, a miss.**
  | metric | real | sim | error | |
  |---|---|---|---|---|
  | TTFT p50, ms | 375 | 362 | 0.035 | within |
  | TTFT p95, ms | 6,695 | 2,506 | 0.626 | miss |
  | call duration p50, ms | 2,318 | 2,849 | 0.229 | miss |
  | call duration p95, ms | 15,600 | 14,560 | 0.067 | within |
  | run completion p50, s | 25.8 | 36.8 | 0.430 | miss |
  | run completion p95, s | 84.5 | 85.4 | 0.011 | within |
  | prefix-cache hit rate | 0.784 | 0.890 | 0.136 | within |
- **2 pods: 1 of 7 within.**
  | metric | real | sim | error | |
  |---|---|---|---|---|
  | TTFT p50, ms | 580 | 362 | 0.376 | miss |
  | TTFT p95, ms | 1,196 | 593 | 0.504 | miss |
  | call duration p50, ms | 3,591 | 2,848 | 0.207 | miss |
  | call duration p95, ms | 19,734 | 13,588 | 0.311 | miss |
  | run completion p50, s | 45.9 | 34.4 | 0.251 | miss |
  | run completion p95, s | 122.4 | 85.4 | 0.302 | miss |
  | prefix-cache hit rate | 0.815 | 0.894 | 0.096 | within |
- Generation, ms per token: real-1pod 123.1, sim-1pod 191.7, real-2pods 239.5, sim-2pods 191.7. Warm-up calls after the first, ms to first token: 306, 374, 446, 376. A real pod's first warm-up call took 3.4 s (1 pod), 20.0 s and 4.2 s (2 pods); a simulated pod's 0.38-0.39 s.
- Over the real KV limit of 4,384 tokens per pod: real-1pod 72 calls, TTFT p50 2.25 s, p95 16.43 s; sim-1pod 86 calls, p50 0.36 s, p95 7.09 s. Under it: real-1pod 206 calls, 0.31 / 0.59 s; sim-1pod 192, 0.36 / 0.62 s. On 2 pods 9 real and 4 simulated calls were over it.
- The picker on 2 pods: real moved 42 of 243 later steps (share of picks that switched pod 0.39, picks 182 + 127), sim 1 (0.28, 125 + 184).
- Clock jumps per variant: 52, 68, 42, 68.
Notes:
- **Why 1 pod misses.** Simulated replies take 191.7 ms per token against real's 123.1 tonight, 56% more, which gives the call-duration p50 (+23%) and run-completion p50 (+43%) misses. TTFT p95 is 63% low on sim: a real pod past its KV cache makes calls wait for free blocks (72 calls, p95 16.4 s), while the simulator's 2 request slots wait less. That is the count-based waiting `sim/calibration.md` lists, and a recalibration cannot change it. The hit rate is 0.11 higher on sim, as its 1.9x cache predicts, and stays within.
- **Two of the four 1-pod passes are errors cancelling.** Call-duration p95 (0.067) and run-completion p95 (0.011) match because simulated calls generate more slowly while real ones wait longer for KV blocks. They are not evidence that the simulator is accurate at the tail.
- **The host was faster tonight than in the calibration.** Real per-token time was 12-17% below the P2.8a table's later lora 1-pod cells (123.1 against 140-148 ms) and 23% below its 2-pod median (239.5 against 311.4), and below P2.5's 143.5-149. So the host's speed between nights moves by about the tolerance, and a recalibration measures one night's host. Cause not known; `make experiment` does not check the power plan as `make calibrate` does.
- **On the laptop, 2 real pods are slower than 1** at this load: run median 45.9 s against 25.8 s, generation 239.5 against 123.1 ms per token, as the two pods share the one GPU. P4.5's real 1↔2 validation will see scaling up make runs slower. The simulator, a pod with its own GPU by decision (P2.8b), gives 2 pods the 1-pod speed, so the 2-pod misses are that stated limitation.
- The picker moved 42 later steps on real 2 pods and 1 on sim. Inferred, not checked: its queue and KV scorers see less load on simulated pods (a 1.9x cache, no KV-token waiting), so experiments on sim may move runs less than real would. For P3.
- On sim, "over the KV limit" marks a call that would wait for KV blocks on a real pod; the simulator does not wait there (TTFT p50 0.36 s either way).
- Next, decided 2026-11-07: recalibrate once as a new task P2.8c (delete `sim/calibration-5553d79b34d7-lora-1pod.csv` and its `.meta.json`, `make calibrate`, remap `config/sim.yaml`), then run all four variants again, with a note in `experiments/validate-sim.yaml` so the rerun gets its own hash. A second 1-pod miss is reported with its cause.

---

### 2026-11-06 · P2.8b · green
Command: `make test` · `make lint` · `make down` · `make up PROFILE=sim` · `kubectl get deployment vllm -o jsonpath='{.spec.template.spec.containers[0].args}'`
Result:
- `make test`: 1,352 Python tests and 22 training tests passed. The first `make lint` failed on five lines over ruff's 100 characters in the new mapping and its tests; rewrapped, then green.
- config/sim.yaml's simulator section now comes from `sim/calibration-5553d79b34d7-lora-1pod.csv` and `sim/cold-start-5553d79b34d7-lora.csv` through `sim/calibrator/mapping.py`, and `sim/tests/test_calibration_mapping.py` fails if the profile and the table differ. The mapping and its limitations are in `sim/calibration.md`.
  | | before (P2.7's placeholders) | now | from |
  |---|---|---|---|
  | prefill_overhead | 340ms | 343ms | least-squares line, TTFT p50 of the 12 concurrency-1 cells against uncached tokens |
  | prefill_time_per_token | 1190us | 137us | the same line |
  | inter_token_latency | 146ms | 191ms | median per-token p50 of those cells (190.6) |
  | time_factor_under_load | 1.0 | 1.0 | concurrency 2 over 1 is 146.1 / 190.6 = 0.77, raised to 1 |
  | max_num_seqs | 4 | 2 | 4,384 KV tokens over the converted trace's 2,195-token median prompt |
  | kv_cache_blocks | 1024 | 512 | max_num_seqs x 256 (P2.7's rule) |
  | startup_duration | 115s | 140s | median created → Ready alone 126 s + first TTFT 14.3 s − warm 0.48 s |
- Sim pods: both Running and Ready at 2 min 26 s after the install (140 s simulated start plus the container's). The deployment's args carry every new value; helm renders 1.0 as `--time-factor-under-load=1`, which the simulator takes.
Notes:
- Decided 2026-11-06: the adapter's table as it stands (real serves the adapter; no rerun of the lora 1-pod file), one pod alone (GPU sharing is the laptop's limitation), max_num_seqs 2, and the slow first call folded into startup_duration. Not corrected: the clock's 3-4% drift, since simulated pods sleep on the VM clock that timed the real ones. No std-devs: v1.0.0 caps them at 30% of the mean, and the tails are 10-50x the p50s.
- The cost of keeping the table: lora's first 9 cells (187-198 ms per token, unexplained, P2.8a) are the concurrency-1 cells the line and the token gap come from. Simulated replies run ~30% slower per token than the table's later cells and P2.5 (140-149 ms), and the line misses a cell by up to 146 ms. P2.9's 1-pod comparison shows how far that moves a replay.
- llm-d-inference-sim v1.0.0 (pkg/simulator/latencies.go, read 2026-11-06): one load factor scales TTFT and token gaps alike, linear from 1 running to max_num_seqs. Real TTFT under load grows by an added amount (plain, fully cached 256 tokens: 122 → 160 ms at concurrency 2), which the simulator does not give.
- Reported, not changed (outside the card): config/sim.yaml's replay section still prices 256 uncached tokens at "about 0.3 s at P2.2b's 1.19 ms per token", now ~35 ms; experiments/calibrate.yaml still calls 4 the simulator's max_num_seqs, and an edit there would change the calibration's hash.

---

### 2026-11-06 · P2.8a · green
Command: `make test` · `make lint` · `make down` · `make up` · `make calibrate` (2026-11-05 23:00 to 2026-11-06 08:44) · `make calibrate` again · `journalctl -b 0 -q -S "2026-11-05 23:00" -U "2026-11-06 08:45" -g "Clock change detected" | wc -l`
Result:
- `make test`, `make lint`: passed (1,342 Python tests).
- Files, all under hash 5553d79b34d7: `sim/calibration-5553d79b34d7-{lora,plain}-{1pod,2pods}.csv` with 48, 96, 48, 96 rows and `sim/cold-start-5553d79b34d7-{lora,plain}.csv` with 11 rows each, each with its .meta.json. No call failed. Real redeployed with 2 pods at the end (adapter thesis-5554fcf81b09 served); the second `make calibrate` printed `every file is finished (6)`.
- Time taken: lora 1 pod 1 h 58 min, 2 pods 3 h 56 min, cold starts 25 min; plain 49 min, 1 h 9 min, 22 min. Between lora's cold starts (ended 05:20) and plain's first file (started 06:22) the run waited about an hour at a sudo prompt (see the notes).
- **The adapter makes generation 2.4-3.9x slower.** Per-token time, the median of the cells' p50s (ms; 48 cells on 1 pod, 96 pod-cells on 2):
  | | 1 pod | 2 pods at once |
  |---|---|---|
  | lora | 150.4 (see the note on its first cells) | 311.4 |
  | plain | 62.1 (60.6-64.1 across concurrency) | 80.6 (78.1-86.8) |
  TTFT at concurrency 1, uncached, from 256 to 3,584 tokens: lora 392 → 852 ms, plain 202 → 621 ms; a least-squares line gives lora 354 ms + 0.141 ms/token, plain 180 ms + 0.124 ms/token. The per-token cost of a prompt differs by 14%, the fixed part by 174 ms, so lora's TTFT on a short prompt is about 2x plain's.
- **Two pods on one GPU:** plain's per-token time rises ~30% (29-36% by concurrency; 62 → 81 ms); lora's doubles (150 → 311 ms), and lora's TTFT p95 at concurrency 1 sits at 1.4-2.1 s in 23 of the 24 pod-cells against a p50 of ~0.3-0.5 s (1.8 s at 3,584 uncached).
- **Prefix cache:** a full repeat at concurrency 1 cuts TTFT to 122-140 ms on plain (from 202-621) and 300-393 ms on lora (from 392-852). cached_tokens is floor((P-1)/16) x 16: the last token is never served from cache, so these block-aligned prompts lose their whole last block (240 of 256, 3,568 of 3,584), as P2.3 found; partial caches 176 / 752 / 1,520 / 2,672.
- **Waiting for KV blocks, not slots:** once concurrency x prompt passes the 4,384-token cache, calls run in rounds of as many as fit, and uncached TTFT grows by about one call's length per round ahead. On 1 pod, 2 x 3,584, 4 x 2,048 and 8 x 1,024 (one round ahead) each give a p50 of ~10.2-10.6 s on lora and ~4.8-5.0 s on plain; 8 x 2,048 and 4 x 3,584 (about three) give 30-31 s on lora; 8 x 3,584 (seven, one call at a time) gives 66 s on lora and 30 s on plain. Per-token time stays as without waiting.
- Past that limit cached_tokens' p50 is 0 (720 at 2 x 3,584), yet at the first level past it the full and partial cells keep a TTFT p50 of 0.8-1.3 s on lora and 0.6-0.9 s on plain, with p95 at the waiting level. The unmeasured primer seems to do the waiting; why the measured call then reports no cached tokens is not explained.
- **Cold start** (created → Ready and Ready → first answer in s, wall clock; first TTFT in s, monotonic):
  | | created → Ready | Ready → first answer | first TTFT |
  |---|---|---|---|
  | lora alone (5) | 122-141 | 28.2-30.6 | 13.7-15.0 |
  | lora both (3 x 2) | 124-143 | 40.8-52.4 | 19.4-27.0 |
  | plain alone (5) | 122-126 | 16.1-22.6 | 9.5-13.4 |
  | plain both (3 x 2) | 128-137 | 20.5-25.9 | 11.1-11.9 |
  Ready → first answer is up to the end of the first warm-up reply: kubectl's rollout wait, the port-forward, two check calls, the first TTFT and the reply's 63 later tokens (lora alone: ~14 s TTFT + ~12 s of tokens + ~2 s of the rest). All but two pods were warm after their second call; one lora pod of a "both" start took 3 calls, one 4. Only the first call's TTFT and the count are kept, so how the later calls fell is not in the files.
- Clock: the VM's monotonic clock ran 3.0-4.4% slow against Windows' over each file (meta `drift`, uncertainty under 0.03%), more than P2.5's 2%. The wall clock was stepped 1,046 times during the run, every ~33 s, so cells have up to 14 clock jumps each, and only 5 of the 192 cells (all plain) have none.
Notes:
- Not corrected, as decided: the TTFT and per-token times, the cold starts' first TTFT included, are on the monotonic clock and read ~3-4% low. The cold starts' first two columns are wall clock on both ends (Kubernetes and time.time), which the steps keep within ~1.3 s.
- With the jumps that regular, the per-cell clock_jumps column flags nothing; the drift in each meta is what to correct by, if P2.8b does.
- The first cell at each new concurrency (256 tokens, uncached) has slow calls: TTFT p95 3.6-11.4 s on lora and 2.7-8.2 s on plain on 1 pod, up to 16.5 and 11.9 s on 2, where the cell's p50 is 0.2-0.6 s. With nearest rank, a slow p95 of 20 calls means at least 2 slow calls. On 2 pods it shows only on the pod that is new in that file (lora 569v9, plain 586cw), not on the one that already ran the 1-pod file, which fits vLLM compiling kernels for a batch size it has not run yet (--enforce-eager); a guess, not checked. It also raises lora's per-token p50 in the c=2 cell (166 against 140-145 beside it).
- lora on 1 pod: per-token p50 is 187-198 ms over its first 9 cells (concurrency 1, up to 2,048 tokens), then 172, then 140-144 from cell 11 on, still at concurrency 1, and 135-166 for the rest. A step in time, not an effect of concurrency (on 2 pods concurrency 1 is flat at ~310). Not explained. lora's TTFT line and its 375-393 ms full-repeat values above come from the slow stretch.
- The sudo prompt: `make vllm-deploy` checked for the image with `sudo k3s crictl inspecti`. The switch to real-plain asked for the password once sudo had forgotten it, and the run waited about an hour (above). The check now reads the node's status.images by digest, with no sudo (Makefile); the final redeploy of this run already used it and did not ask (helm revision 4 at 08:41:57, pods Ready 08:44).
- From the fresh-eyes review (subagent, 2026-11-06): the numbers above were recomputed from the files; findings fixed here were wording and counts. Left as is: an image named without a digest would make vllm-deploy pull with sudo on every deploy, and a failing `kubectl get nodes` reads as "image missing"; the pinned image has a digest, and helm fails right after on a down cluster. Every call goes through kubectl port-forward, a few ms on TTFTs of 120 ms and more.
- For P2.8b: whether to calibrate on lora or plain; the KV-block waiting, two pods on one GPU and the first slow call, which the simulator cannot express as such; whether to correct for the drift; what the p95s map to.

---

### 2026-11-05 · P2.7 · green
Command: `make test` · `make lint` · `make down` · `make up PROFILE=sim` · `kubectl get pods -l app.kubernetes.io/name=vllm` · `make replay TRACE=experiments/results/traces/record-demo-e1044feb534c-d86ed436c5b2-5554fcf81b09.jsonl PATTERN=steady PROFILE=sim OUT=experiments/results/replays/sim-steady-1.jsonl` · a `jq` count of its lines · `kubectl logs deployment/inference-gateway --tail=5` · `kubectl top pods -l app.kubernetes.io/name=vllm`. Before them, one `docker run` of the pinned image with the chart's flags (removed after).
Result:
- `make test`: 1,263 + 22 passed. `make lint`: passed.
- `make up PROFILE=sim`: two sim pods Ready about 2 min after they started (simulator.startup_duration 115 s plus the probe period), no vLLM pod, no agent. The gateway, the InferencePool and the picker installed unchanged on them.
- Replay: 48 calls, 0 failed, all 48 answered. 44 have cached_tokens above 0; the 4 without are the first call of each task type, on a cold pod. Each line names its pod from the x-inference-pod header, which reaches the replayer through agentgateway: 37 calls on r8ghq, 11 on qhp8h (contracts on one pod, the other types on the other, as P2.3 saw on real pods). The access log has the sim pods' IPs as endpoints and the D1 headers.
- The simulator kept its configuration: time to first token is 340 ms + 1.19 ms x uncached prompt tokens, plus 5-12 ms for most calls (p50 8, p90 12, max 187); later tokens 146.6 ms each (146.4-153.9). Later steps on the same pod cache the previous prompt less 2-16 tokens, a cut to vLLM's 16-token block, as on real pods (9-22 there, whose chat template adds 12 tokens to the simulator's 5). First steps after another run of the type cache exactly replay.shared_prefix_tokens.by_type.
- Grafana (the user's screenshot, 21:46, last 15 min): the vLLM pods dashboard lists both sim pods, vllm-76866d457b-qhp8h and -r8ghq, in all three panels. The queue stayed at 0 (at most 2 calls in flight against max_num_seqs 4); KV-cache usage rose to about 7% of the 1024 blocks on r8ghq; r8ghq's prefix-cache hit rate read about 80-95% at the end of the replay. qhp8h's lines are not visible at this scale (11 calls, outside or under the window). Only the replay's last minutes fall inside the window.
- Per sim pod after the replay: 31-33 MiB and 87-88 millicores while idle (`kubectl top`); 13.5 MiB in the Docker run.
- Docker run of the image: /health/ready 503 until --startup-duration, /health 200 at once; cached_tokens 0 then 96 on a 105-token prompt with no render sidecar; another model name answers 404; the vllm:* metrics the dashboard reads exist, each with a model_name label.
Notes:
- Decided in plan mode (card 30): image v1.0.0 by digest (v1.1.0 was 2 days old); a new chart infra/charts/sim, named and labelled like the vllm chart, release vllm, so make down needs no change and moving between profiles needs make down first; the replayer reads x-inference-pod when a reply has no system_fingerprint.
- **KV cache 1024 blocks, not the real 274: a stated limitation.** A full cache makes v1.0.0 answer HTTP 500 (pkg/kvcache/block_cache.go), where real vLLM makes the call wait, and 61.5% of the converted trace's prompts are over 2,000 tokens, so two of them would fill 274 blocks. 1024 is max_num_seqs 4 x 256 blocks, so a call never fails that way; a test fails if it gets too small. The cost: 3.7x the real cache, so blocks are evicted later and hit rates can read higher than on real pods. P2.9 measures it.
- Cached share 0.801 here against 0.874 in P2.3's final real replay at the same seed. Not a like-for-like comparison: that real replay ran on pods already warmed by earlier replays of the same prompts (7 of its later steps cached more than their previous prompt), while these sim pods were new. P2.9 compares the two from equal starts.
- The values in config/sim.yaml's simulator section are earlier measurements, not a calibration: P2.8 replaces them. The simulator cannot express the 26-29 s first call on a pod that served nothing (P2.4), waiting by tokens rather than request count, or two pods sharing one GPU. P2.8 decides how to handle each.
- Not set: the simulator's waiting queue per pod, at v1.0.0's default of 1000 (docs/configuration.md); a request beyond it is refused, which real vLLM would not do. P2.7's loads stay far below it; a burst experiment must too.
- From the fresh-eyes review (subagent, 2026-11-05, nothing blocking): the sim chart, unlike the vllm one, keeps Kubernetes' service variables (VLLM_PORT), which the simulator does not read; it pulls its small image on the first rollout instead of before it.
- The host's clock jumped 27 times between make up (21:20) and the analysis, the replay included (`journalctl -b 0 -q -o short-iso --since "2026-11-05 21:20" | grep -c "Clock change detected"`). The timings above match the configuration to a few ms, so the replay looks unaffected.

---

### 2026-11-03 · P2.5 · green
Command: the spike (read-only, findings in `docs/task-cards/28-P2.5-baseline-experiment.md`) · `make experiment NAME=baseline-check` · `make experiment NAME=baseline` (twice, the
first run's results moved to `experiments/results/first-baseline-laptop-in-use/`) · `make experiment NAME=baseline-reversed` · `make experiment-compare CSVS="experiments/results/baseline-2069d38644d6.csv experiments/results/baseline-reversed-899a3bf28f10.csv" STALL_SECONDS=5` · `kubectl get configmap vllm-pool-epp -o jsonpath='{.data.default-plugins\.yaml}'` · `nvidia-smi --query-gpu=timestamp,temperature.gpu,utilization.gpu,clocks.gr,power.draw,clocks_throttle_reasons.active --format=csv -l 30` beside them
Result:
- On this one load, the default picker took 10.6% less total run time than near round-robin with the order cancelled (12.7% and 8.3% per chain). The two runs in the largest stall carry 60% of that gain: without them it is 4.7%.
  Each variant replays the same 40 runs, 309 calls, at 0.02 runs/s, seed 6. The numbers leave out the first 5 runs (35 runs, 278 calls, 243 later steps), except the picks, switch share, gap deviation and jumps, which cover all 309 calls. No call failed, and each CSV has 556 rows on every run.
  | | 1: round-robin | 1: default | 2: default | 2: round-robin |
  |---|---|---|---|---|
  | ran, 2026-11-03 | 16:18-16:56 | 17:01-17:39 | 17:43-18:22 | 18:26-19:05 |
  | total run time, s | 1,255.0 | 1,096.0 | 1,076.7 | 1,174.2 |
  | median run, s | 27.89 | 27.15 | 27.53 | 28.38 |
  | p95 run, s | 97.3 | 75.8 | 77.2 | 81.9 |
  | slowest run, s | 99.3 | 97.9 | 91.3 | 94.0 |
  | prefix-cache hit rate | 0.719 | 0.836 | 0.816 | 0.727 |
  | uncached prompt tokens | 171,380 | 100,164 | 111,876 | 166,532 |
  | later steps moved, of 243 | 161 | 27 | 31 | 164 |
  | share of picks that switched pod | 0.740 | 0.321 | 0.289 | 0.740 |
  | picks per pod | 156 + 153 | 129 + 180 | 153 + 156 | 153 + 156 |
  | total TTFT, s | 289.0 | 154.4 | 137.3 | 245.4 |
  | total generation, s | 965.4 | 941.1 | 938.8 | 928.2 |
  | calls over the KV limit | 32 | 7 | 12 | 28 |
  | their total TTFT, s | 173.2 | 32.5 | 22.9 | 139.2 |
  | calls under the limit | 246 | 271 | 266 | 250 |
  | their total TTFT, s | 115.9 | 121.8 | 114.4 | 106.3 |
  | their TTFT p50 / p95, s | 0.37 / 0.94 | 0.36 / 0.81 | 0.36 / 0.84 | 0.36 / 0.82 |
  | generation, ms per token | 147.7 | 146.0 | 149.0 | 143.5 |
  | warm-up calls, ms to first token (they skip the picker) | 371.2 | 369.2 | 343.1 | 389.4 |
  | largest gap deviation, ms | 12 | 3 | 10 | 2 |
  | clock jumps | 67 | 69 | 70 | 70 |
- Averaged over both orders, total run time is 1,214.6 s against 1,086.3 s, 128.2 s less on default. Paired by run, default was faster in 29 of 35 runs in chain 1 and 21 of 35 in chain 2, and in 27 of 35 on the two chains' averages.
- Graphs: `experiments/graphs/baseline-2069d38644d6.png`, `experiments/graphs/baseline-reversed-899a3bf28f10.png`, redrawn from their CSVs after a variant's colour stopped depending on run order. GPU log: `experiments/results/baseline-gpu-2026-11-03.csv`.
- Where they come from: `make experiment`'s report gives the table's medians, hit rates, moved counts, picks, switch share, generation, warm-up, gap deviation, jumps and the under-limit p50 and p95. The `ran` row is the `.meta.json`'s times. `make experiment-compare` above gives the totals, paired counts, two-chain average, leaving out the top runs, one variant between chains and the stall lists, from the CSVs alone. Everything else here comes from one-off reads of the CSVs, replay files, Prometheus, the journal and `nvidia-smi`, so it is exploratory: the p95 and slowest run, the stall timings, the queue numbers, the clock numbers and the GPU figures.
- `make test` and `make lint` on the user's run after the fixes: root 1208 passed, training 22 passed, every lint hook passed (golangci-lint skipped, no `gateway/` yet). `make experiment-compare` printed the numbers above. `bash infra/set-routing.sh real` with the probe's new headers: `default is serving, on try 1`.
Notes:
- **The first run's slowdown came from the host, not from routing or order.** That run (hash 2069d38644d6, kept as the "before") made default look slower: 1,221.8 s for round-robin against 1,286.6 s, default slower in 28 of 35 paired runs. But its default variant generated at 175.1 ms per token, against 152.3 in its own round-robin variant.
  The user was using the laptop, on Armoury Crate's Turbo plan with sleep at 10 min. On Performance with the laptop mostly left alone, the four variants span 143.5-149.0 ms per token, and second place is not slower: round-robin 147.7 first and 143.5 second, default 149.0 first and 146.0 second. This rests on generation speed. The warm-up calls agree in the first run (407.6 against 354.6 ms), but they already span 343.1-389.4 ms in the quiet chains, so they are weak evidence.
  "Mostly": the user ran a few `journalctl` counts during the chains and ended IntelliJ at a time they no longer remember, possibly during chain 1's variants. Crossing the order cancels steady drift, not a one-off disturbance. Chain 1's round-robin has the largest total and generation time (though chain 2's default has the slowest ms per token), and about half of round-robin's 80.8 s between chains is first-token stalls (43.6 s), which could come from different picks as well as from IntelliJ. So 12.7% and 8.3% stand side by side, unexplained.
- **Where the 128.2 s went.** Total TTFT is 121.4 s of it and generation 6.9 s. Calls over the KV limit account for 128.4 s (156.2 s against 27.8 s), and calls under the limit go the other way by 7.0 s (111.1 s against 118.1 s, over more calls on default). Under the limit, TTFT per call is about equal, at 0.47 and 0.43 s
  against 0.45 and 0.43 s, although default sends about 38,000 fewer uncached tokens there (129,862 against 91,826; about 63,000 over all calls).
- **A few stalls carry it.** Calls of 5 s or more to first token, all of them over the limit: 10 and 7 on round-robin, summing to 121.8 and 91.3 s, against 2 and 1 on default, 20.7 and 6.8 s. The largest is the same event in all three round-robin variants: `tau2_airline-764-7` step 3 takes 34-35 s over a 211-token reply on a pod, and `bfcl-615-6` (step 6, 10 or 9) lands behind it and gets its first token 579-769 ms after that reply ends.
  `gaia_dev-310-8` waits too: in chains 1 and 2 step 3, 940 tokens, for 27-30 s, first token alongside `bfcl-615-6`'s; in the first run step 5, 1,748 tokens, for 26.9 s, first token 3.84 s after the reply ended, with its step 3 on the other pod at 472 ms. `bfcl-615-6` alone is the p95 of 97.3 s in chain 1.
  Prometheus over those windows (5 s steps, one-off, retention 10 d) shows that pod with 1 request running, 1 then 2 waiting and KV usage 0.44-0.48. `bfcl-615-6`'s whole prompt is 59-63% of the pod's KV capacity, so it would fit only once the reply ends, cached tokens or not (only 344 of its tokens were uncached in chain 1). Step 3's 940 tokens would fit, and on default that call ran beside the same long reply in 450-558 ms, so in the chains it looks like waiting behind a queued call. All of this is inferred: vLLM's scheduling log was not read.
  Requests waiting, across both pods, in samples of 5 s (first run, chain 1, chain 2): round-robin 26, 38, 27 at up to 2; default 7, 5, 2 at up to 1. One preemption in each round-robin variant, none on default.
- **What this experiment can't separate.** Default's profile has three scorers: queue 2, KV-cache utilization 2, prefix-cache 3 (the live ConfigMap, command above, and the chart is pinned by digest). Near round-robin has none. So the gain may come from keeping tasks on their pods, from seeing load, or from both. `bfcl-615-6` had no move on default in all three runs, which fits keeping but is one case.
- **Limits of the size.** Every chain used one seed, so identical arrivals: the stall repeating in three runs is not independent evidence, and another seed may not contain it. The same variant differs between chains by 19.3 s on default and 80.8 s on round-robin. Without the 5 runs that favour default most, the gain is 2.6%.
  Whether a typical run gains is not settled. The median paired difference is 1.28 s in chain 1 and 0.23 s in chain 2 (29 and 21 of 35 runs favouring default), and 0.96 s on the average of both (27 of 35). Two runs of one variant differ per run by a median size of 1.42 and 1.24 s, and round-robin shifted by a median of 1.12 s between chains. P5 runs three repetitions; varying the seed there is an open question for that card.
- **What this means for the thesis (P3.3, P3.7, P3.8):** generation is 77-87% of the time spent in calls, the P2.2b risk again, and picks seem to change it little (the review measured 12-24 ms per token more for a call generating beside another on its pod; not rechecked). What moved here is stalls on a full pod. P3's experiments should report stalls, the queue and the KV split as well as hit rate, and need a variant that separates prefix affinity from load, such as a prefix-only profile. Not decided here.
- **The VM's kernel clock ran slow during the chains, so their durations read about 2% low on average.** Measured with the cluster idle at 20:00, against Windows' clock: CLOCK_MONOTONIC behind by 2.17%, 2.27% and 2.30% after 2, 4 and 6 minutes, with the VM's wall clock within 0.7 s of Windows'. Again after a WSL restart, at 22:43 with vLLM starting up: 2.41%, 1.94% and 1.84%, with 15 jumps in the boot's first 8 minutes.
  Wall clock minus monotonic across each replay is a staircase of forward steps, with no backward step over 0.3 s: 1.57%, 1.68%, 2.11%, 2.24% across the chains, and by 10-minute window 0.8-1.6% in chain 1 and 1.5-2.0% in chain 2, so the rate was not steady and rose. This measures the monotonic clock's error only if the wall clock was right, which was checked against Windows only after the chains. The first run differs: its round-robin variant is flat apart from one 8.65 s step at 14:51:35, right after its standby, and a 0.5 s step, and its default variant is flat until 15:29:38 and then runs at about 1.1%. So its 15% slowdown, from 15:10, came before the clock drift and is not this.
  The replayer's times are monotonic on purpose (P2.2a), so the chains' durations and ms per token are low by this average, not by a known scale on each call, and some of "the chains are faster than the first run" is this. The order cancels it for the comparison: 1.905% on round-robin and 1.895% on default. P2.8's calibration would inherit it, so it must be handled there.
  **The clock jumps look like an effect of this.** `timedatectl timesync-status` shows `systemd-timesyncd` at its minimum poll of 32 s, and jumps come about every 33 s. The smallest step per replay is 0.39-0.63 s, around timesyncd's 0.4 s limit between slewing and stepping (the review read that in upstream source, not the installed version). So it appears timesyncd steps the wall clock back into line, leaving the monotonic clock behind; a smaller offset, like the +386 ms sampled, would be slewed. The stepper's identity is inferred, and why the kernel clock runs slow, and only in some stretches, is not known: for P2.8. Stretches on that boot: 101 an hour from 23:39 to 06:28, 1-2 an hour until 15:29, then 96-109 an hour until it ended. They resumed straight after the WSL restart at 22:40, on clocksource `tsc`. IntelliJ was not needed to keep them going, as they went on after it was ended, though the 15:29 onset is unexplained.
- The picker labelled round-robin is near round-robin, as decided in the spike: live switch share 0.740, 0.740 and 0.727 against strict round-robin's 1, a coin toss's 0.5 and the standalone copy's 0.78. Hit rate and moved counts repeat closely across all three runs of each variant (round-robin 0.719-0.727, 157-164 moved; default 0.816-0.836, 27-31 moved). Default's picks per pod do not: 129 + 180 in two runs and 153 + 156 in one.
- Host during the two chains: Performance (`27fa6203-3987-4dcc-918d-748559d549ec`), sleep and screen-off on AC at never, read back with `powercfg.exe` at the end. This is the ID `versions.md` already names. Armoury Crate listed Turbo in that place during the first run and Performance after the user chose it, so the mode needs checking before a run. No check does this yet; it would suit P2.8. A Modern Standby of 10 s at 14:50:51 fell in the first run's round-robin variant.
  GPU: 59-62 °C at most per variant and about 14-15 W at median while busy, with no rising trend (means about 46-52 °C). `nvidia-smi -q` shows 0 µs of hardware thermal and power-brake slowdown. The event mask read `0x400` in 46 of the 306 samples during the variants, spread evenly and not decoded.
- Largest gap deviations were 2-12 ms, inside `replay.gap_tolerance_ms`'s 50. They were 64 ms in the first run and 65 ms in P2.4's replay, so P2.4's open point looks like load on the host: left as it is.
- Warm-up holds up. A pod's first call took 4,146 / 18,089, 4,396 / 19,595, 17,235 / 3,265 and 17,468 / 3,984 ms, then 278-490 ms. One pod is always near 4 s and the other near 18 s. set-routing's probe is itself a first call on one pod, which may be why: not verified. The 12-14 s stall under the limit seen in `baseline-check` did not repeat; the largest under the limit in these runs is 4.6 s. `baseline.yaml`'s comment says the discarded runs take about 4 min; at seed 6, run 6 starts at 175 s. Left, since an edit changes the file's hash.
- `results.py` gives P2.4's split on its committed replays (28/81/13/11 and 13/99/16/7, moved 41 of 133, hit 0.759). Medians here are nearest rank, a value that was measured, so with an even count they read lower than an interpolated one (18.4 s against the log's 21.9 s on 16 calls).
- `generation_ms_per_token` and the warm-up time joined the report after the first run, so a host change shows without a one-off script. `experiments/baseline-reversed.yaml` is `baseline.yaml` with the variants swapped, which a test holds; its comment says the first run was 14.5% slower where the medians give 15%, left since an edit changes its hash. 58 bugs planted one at a time were all caught, on a copy, before the reviews' fixes; the first pass missed 2, which gave the tests for hyphenated run IDs and for passing on the KV capacity.
- **Two fresh-eyes reviews (subagents) recomputed the table and the compare numbers from the data, all correct, and found this entry's earlier versions wrong in places, all fixed above:** it said default "has no capacity rule", which the repo contradicts; it called the stall two calls colliding, missing the long reply; it read 1 s per run first as a gain and then as no gain; and it missed the clock gap, then overstated what explained it.
  Code fixed, with tests first: the default picker was not restored if the restart before a default variant failed, or if switching back failed once; a failed restore after the last variant lost the CSV and meta, which are now written and reported first; `profile_sha256` was computed after the long run and is now taken at the start; a variant's colour followed run order; `set-routing.sh`'s probe sent no D1 headers. The card's done-when `rm` also matched `baseline-reversed-*` and the GPU log, so it now names the hash. `make experiment-compare` is new, so these numbers regenerate from the repo (rule 9), and the second review's bugs in it are fixed: a call with no cached count lost its times, a variant with no finished run crashed the report, totals did not say how many runs they cover, and files of one name could not be told apart. None of this changes a row.
  Report-only settings moved to the new `config/report.yaml`, decided with the user, so rule 6 holds without changing `config/real.yaml`, which the results are stamped with: the fewest tokens for a speed, the runs left out, and the five layout numbers the review named. CLAUDE.md's layout lists only the three profiles under `config/`. Still outside it: `STALL_SECONDS`, a required make argument recorded in the command above; the 2 variants compared, which the code assumes; the graph's colours, sizes and font sizes, as named style. No third review ran, by the user's choice, so the second round's fixes and this move have had tests but no review.
  Left as they are: `make experiment-graph` on a same-named CSV replaces its PNG, which regenerates from the CSV; a variant's colour holds for a fixed set of variants, not if one is added between them; `check_ready` does not prove the cluster runs the profile the file names (`sim` also has 2 replicas of that model), and the meta has no git SHA; a variant that fails still loses the earlier variants' meta, though their replay lines stay; if the retry of the switch back also fails, the picker is left as it was and the run ends with that error.
- Reported, not changed: `CLAUDE.md`'s command list lacks `make experiment-graph`, `make convert`, `make record` and `make replay-compare`, and `.gitignore` lacks `*.partial`.

### 2026-11-03 · P2.4 · green
Command: the spike (read-only, findings in `docs/task-cards/27-P2.4-agentprocessbench.md`) · `make convert EXPERIMENT=experiments/convert-apb.yaml` ·
`make replay TRACE=<converted> PATTERN=steady-long SEED=6` · `make test` · `make lint`
Result:
- Trace: `experiments/results/traces/convert-apb-ca5fc26bbb1d-cd81f326aece.jsonl`, with `.meta.json` beside it. 879 of AgentProcessBench's 1,000
  runs, 6,318 of its 8,259 calls, all valid trace.v1, largest call 4,095 of 4,096 tokens, no prompt shrinks, every later gap 2 ms, median 6 calls per run, 513
  runs of 5 or more, 257 of 10 or more, longest 37. Dropped 99 runs as too large and 22 for a long reply:
  | task_type | factor | runs kept of | too large | long reply | calls | median first prompt | median last prompt | expected_steps | shared prefix |
  |---|---|---|---|---|---|---|---|---|---|
  | hotpotqa | 0.716 | 220 of 250 | 25 | 5 | 545 | 221 | 1,184 | 2 | 199 |
  | gaia_dev | 0.262 | 217 of 250 | 25 | 8 | 1,092 | 208 | 1,045 | 4 | 190 |
  | tau2_airline | 0.352 | 73 of 85 | 8 | 4 | 713 | 1,673 | 2,604 | 9 | 1,649 |
  | tau2_retail | 0.358 | 75 of 85 | 8 | 2 | 817 | 1,657 | 2,937 | 10 | 1,628 |
  | tau2_telecom | 0.282 | 72 of 80 | 8 | 0 | 919 | 1,906 | 2,592 | 12 | 1,887 |
  | bfcl | 0.476 | 222 of 250 | 25 | 3 | 2,232 | 2,945 | 3,331 | 9 | 227 |
- expected_steps of the P2.2b trace: csv 2, contracts 3, support 3, arithmetic 2. The dataset's medians of all runs and of the runs labelled good
  differ by at most 1 step. The medians rest on few independent runs: about 200 distinct tasks with 5 samples each, about 17 distinct demo runs.
- Replay at seed 6 on the real profile (`...ca5fc26bbb1d-cd81f326aece-steady-long-6.jsonl`): 153 calls, 0 failed, every call's tokens as planned, 17.4 min, no clock
  jumps (the journal's last was 12:27:45, the replay ran 12:32-12:49), no `.partial` left. Duration p50 5.4 s, p95 46.7 s, slowest 87.0 s against the 120 s
  deadline, a first call with a 199-token reply. TTFT p50 0.65 s, p95 18.2 s, max 53.4 s. 237 ms per generated token, median. Cached share 0.759. Calls in flight
  on the monotonic rebuild: mean 1.68, at most 5. vLLM's own counters over the window agree: 304,112 prompt tokens, 230,944 cached, 77 and 76 requests per pod.
  Largest gap deviation 65 ms, over `replay.gap_tolerance_ms`'s 50: two calls of bfcl-624-13 at 40 and 65 ms, every other within 24, p95 2. `make replay-compare`
  is not in this card's done-when, but it would refuse this file, so P2.5 should look at the tolerance under this load.
- `make test` and `make lint` passed on the user's run; root 1063 passed, 0 skipped, on Claude's. 80 of 83 bugs planted one at a time were caught, on a copy; the 3 left
  give the same output on this dataset (the clamp below put back, reading with `splitlines`, the greeting matched only at position 1).
Notes:
- **The first conversion counted bfcl wrongly, and the tests could not see it; a fresh-eyes review did.** bfcl's tool definitions have another shape than the other
  subsets', which the converter took as needing wrapping. In fact its system message already lists every tool, in 250 of 250 runs and in no other subset, so passing them
  counted each tool twice: 6,986 tokens against 4,003 at bfcl-500's first prompt. Also, all 1,105 mid-run system messages are bfcl's `<state_info>` snapshots, and
  246 of its 250 runs end on one, so they look like the benchmark's record and not something the model read: inferred from the data, not stated by the dataset. Both
  are out, decided with the user. So bfcl's factor went 0.271 -> 0.476, expected_steps 10 -> 9, shared prefix 129 -> 227, 225 -> 222 runs, reply p50 8 -> 14. The other
  five types did not change. The first trace is in `~/.cache/thesis/agentprocessbench/superseded/`, not in git; its replay, `...79f134ab29df-cd81f326aece-steady-long-6.jsonl`,
  stays as the "before". The rule that a prompt takes the length of the one before it if it would shrink is gone too: it changed nothing in the trace, and a test now
  checks the committed trace instead.
- **What dropping costs: the long runs.** Runs are dropped by size, and the largest are mostly the longest. The user chose to keep 0.9 and state this:
  | | runs | calls | runs of 15+ calls | of 30+ calls | longest | gaia_dev's factor |
  |---|---|---|---|---|---|---|
  | dataset | 1,000 | 8,259 | 116 | 30 | 94 | |
  | this trace, keep_share 0.9 | 879 | 6,318 | 66 | 8 | 37 | 0.262 |
  | not built, 0.95 | 936 | 7,139 | 85 | 16 | 56 | 0.144 |
  | not built, 0.98 | 973 | 7,820 | 104 | 24 | 89 | 0.111 |
  The card's goal was long runs, and P3.8's and P4.1's "close to finishing" should be read with this in mind. Taken literally, 1,431 of 8,259 calls and 314 whole
  runs fit 4096 (28 of 5+ calls, none of tau2's or bfcl's), so scaling stays the choice.
- **What scaling keeps, exactly.** A call's prompt:reply ratio, a run's steps and the shape of its growth. Not the uncached tokens per reply token, which rise (by up to
  29% by type, on the first trace's counts), since the chat template's 9 tokens and the block remainder do not scale.
- **The default picker splits runs under concurrent load, which P2.2b could not show one run at a time.** 9 of the 19 runs with more than one call used both pods, and 41 of
  the 133 later steps moved. A step that stayed cached 0.927 of its prompt and one that moved 0.548. P3.3 has something to beat. tau2_airline and bfcl have 33 of the 41
  moves. Time to first token by what the step's pod was doing when it arrived:
  | step | pod | pod idle: calls, p50 | pod busy: calls, p50, max |
  |---|---|---|---|
  | stayed | h7xzw | 25, 0.50 s | 22, 0.90 s, 49.9 s |
  | stayed | s67zx | 34, 0.54 s | 11, 1.00 s, 30.0 s |
  | moved | h7xzw | 12, 0.53 s | 9, 3.12 s, 53.4 s |
  | moved | s67zx | 12, 0.62 s | 8, 5.33 s, 18.6 s |
- **But most of that difference goes with the pod's KV limit, not with the move, so it does not answer P2.2b's risk that cache hits save little time.** Splitting calls by
  the tokens on their pod up to their first token (their own plus every overlapping call's) against 274 x 16 = 4,384 tokens per pod, in both replays:
  | | first trace, pods 10 h old | this replay, new pods |
  |---|---|---|
  | under the limit, moved | 0.46 s, n=13 | 0.58 s, n=28 |
  | under the limit, stayed | 0.43 s, n=99 | 0.59 s, n=81 |
  | over the limit, moved | 21.9 s, n=16 | 6.24 s, n=13 |
  | over the limit, stayed | 4.26 s, n=7 | 4.40 s, n=11 |
  Under the limit a move costs almost nothing visible, although its median uncached tokens are 424 against 68. That supports the risk rather than answering it. Over the
  limit calls are far slower either way, and moved against stayed swings from 5x to 1.4x on too few calls to say. The split is an estimate from the replay file, and capacity
  is not proven as the mechanism: 8 of this replay's 11 first tokens over 10 s are over the limit, but 7 of the 25 calls over it took under 2 s, there was 1 preemption, and
  KV usage peaked at 0.989 and 0.791 at 5 s samples (the first replay: 0 preemptions, peak 0.88). **P2.5's `make experiment` must report calls over and under the limit apart**, or P3.3
  could read a capacity effect as a cache effect.
- **The first call on a new pod is slow.** These pods had served 0 requests (Prometheus), since the conversion only tokenizes. The first call on each took 26.5 s and 28.7 s to
  its first token with 1,658 and 1,906 uncached tokens, with nothing else on that pod, against 4.8 s for 2,828 uncached later in the run. The other under-limit stall over 10 s,
  18.2 s, arrived during the second of them. Cause not measured. So a pod that is Ready is not yet fast, which P2.7/P2.8's cold start and P4.2's warm-up need, and this replay's
  latencies cannot be compared with the first replay's, whose pods were warm. All 11 stalls fall in minutes 0-5.2 of the 17, when the most calls were in flight.
- **For P2.7-P2.9: where a first token's time goes is not settled.** Of 445 s of TTFT in vLLM's counters, 225 s is queue time, all with reason `capacity`. Inference minus decode
  is 199 s for 73,168 uncached tokens, 2.77 and 2.67 ms each on the two pods, so the first replay's one slow pod (6.0 against 1.03 ms) did not repeat and was no property of a pod.
  Calls alone on both pods fit TTFT = 479 ms + 0.933 ms x uncached (n=35, r=0.66, without the two first calls), against 328 ms + 0.291 ms (n=59, r=0.63) in the first replay and
  P2.2b's 1.19 ms. A slope that moves 3x between replays gives no prefill figure, so P2.8 has to measure one. P2.2b's fit gave 20.1 min of durations against the 29.1 measured, so
  a simulator with only prefill and per-token time (D4) may miss P2.9's 10-15% here. Two pods share one GPU, at 3,879 of 4,096 MiB after the replay: a lead only.
- **0.02 is not the same load as steady.** The plan said it would be, by P2.2b's fit of ~49 s a run. It measured 1.68 calls in flight against steady's 0.70, and 87 s of calls per
  run. It finished, with the slowest call at 87 s of the 120 s deadline, but P2.5 should choose its rates from measurements, and bursts may start failing calls.
- **For P2.5, P3, P5:** 20 of 879 runs are few. Seeds 1-12 of `steady-long` give 81-167 calls and, by P2.2b's fit, 0.48-1.88 runs at once (seed 6: 1.18 by the fit). Seed 1 draws 1 tau2
  run of 20, a 2.4% chance: the sampling is unbiased, 5.15 of 20 on average over seeds 1-40. The done-when's seed comes from a stated rule, the first seed with 4-6 runs from each of
  hotpotqa, gaia_dev, tau2 and bfcl: seed 6, with 6, 4, 6, 4 and a 30-call run. So it is not a random draw. Use more runs, or several seeds. The profile's default stays seed 1, which no
  replay of this trace has run.
- A stated limitation of the shared prefix: bfcl's 227 is the minimum over all pairs of kept runs. The median pair shares 227 and the 90th percentile 1,842, so a replay gives some pairs
  less to share than the dataset did. tau2_telecom's runs hold tool calls on the user's side, about 1% of the tokens (factor 0.282, or 0.292
  without them): left in, since the model reads them.
- Later steps that stayed follow P2.3's rule, cached == floor((previous prompt - 9) / 16) * 16, on 87 of 92. 5 lost 16-704 tokens more, so a pod does evict a run's history here. P3.3's
  check on a replay needs previous prompt - 24 (the 9 and a block's 15), not P2.2b's - 19, which holds for real agent runs.
- The spike's numbers: it predicted 874 runs and 6,287 calls, on counts that left out 13 runs and only estimated prompts over 60k characters. Its rank was also one too high, the code's is
  the nearest rank.
- These breakdowns come from one-off scripts over the replay file and Prometheus, not in the repo, so they are exploratory. P2.5's `make experiment` is what regenerates numbers for the thesis.
- For P3.8: half of a type's runs go past its median by definition, so remaining work must not go negative. Reported, not changed: CLAUDE.md's command list lacks `make convert`, `make record`
  and `make replay-compare`.

### 2026-11-02 · P2.3 · green
Command: `make replay TRACE=<P2.2b trace> PATTERN=steady`, twice (second with `OUT=`), first and again on the final code ·
`make replay-compare PATTERN=steady` · `make replay ... PATTERN=steady-fan-out`, before and after the first review's fixes ·
`grep -c parallel_group` on its output · `journalctl` counted for `Clock change detected` ·
`kubectl logs deployment/inference-gateway` counted for `"parallel-group"` · pods per task type with jq · `make test` · `make lint`
Result:
- Trace: `experiments/results/traces/record-demo-e1044feb534c-d86ed436c5b2-5554fcf81b09.jsonl`, profile real, seed 1,
  `replay.shared_prefix_tokens.all_types` 0. Outputs in `experiments/results/replays/`.
- On the final code (`...-steady-1-final.jsonl`, `...-steady-1-final-second.jsonl`): `make replay` steady 48 calls, 0 failed, both
  times. `make replay-compare PATTERN=steady`: `same sequence, 48 calls, the plan's calls, tokens as in the trace, a reply and TTFT
  on every call, all gaps in tolerance. Not checked: arrival times, prompt text, pods`; max gap deviation 1 ms and 1 ms against a
  tolerance of 50 ms. No clock jumps during either (695 lines in the journal before and after). Slowest call 34.2 and 41.0 s against
  the 120 s deadline. No `.partial` file left behind. `make test`: 933 passed, training 22 passed. `make lint` passed. These
  pods had already run this seed's fan-out, so the text is not fresh: cached share 0.874 and 0.908.
- The older steady replays (`...-steady-1.jsonl`, `...-steady-1-second.jsonl`): 48 calls, 0 failed, both times, before the fresh-eyes
  reviews' fixes, so without the new stream reading or the deadline. The final compare passes them too, max gap deviation 9 ms and 2 ms.
- `make replay` steady-fan-out: 15 calls, 0 failed. 6 lines with a `parallel_group`, 6 access-log lines with `parallel-group`
  (3 groups of 2 calls). Largest gap deviation 24 ms, on cold pods.
- The same pattern again after the review's fixes, proving the new reading path through the real gateway
  (`...-steady-fan-out-1-after-review.jsonl`): 15 calls, 0 failed, 6 and 6, largest gap deviation 1 ms, every type on the pod
  it had before (csv and arithmetic on lzx5v, support on mrwpq). The same seed on warm pods, so a check of the code, not a load:
  cached share 0.988 against 0.741 on the first run, and the picker already knew this text, so it is not a third placement.
- Before its first call, each `make replay` counted every planned prompt of its pattern on vLLM's `/tokenize`, all matching the
  trace. A one-off script did the same for all three patterns, so burst's prompts are checked too, but no replay has run burst.
Notes:
- The first done-when passed but sent all 111 calls to one pod, while P2.2b's recording split by type. llm-d-router v0.11.0
  (`tokenizer/estimate.go`, read in the source) hashes a request's tools first, then its messages, so real runs of different
  types share nothing in the picker's view. Replays send no tools and shared their first 192 words, so the pod that saw them
  first won every prefix score. With `all_types` 0 each type stays on one pod and both pods serve, as in the recording:
  | task_type | steady, older two | fan-out, on new pods after a restart | steady, final two, same pods as fan-out |
  |---|---|---|---|
  | csv | g8fs5 (16 calls) | lzx5v (9) | lzx5v (16) |
  | contracts | g8fs5 (11) | not in this pattern | mrwpq (11) |
  | arithmetic | g8fs5 (10) | lzx5v (3) | lzx5v (10) |
  | support | b75wv (11) | mrwpq (3) | mrwpq (11) |
  The split is partly chance: it comes from a few independent placements, and gives 37 and 11 calls on the older steady replays and
  26 and 22 on the final ones, where the recording had 40 and 38. Ties between idle pods can still put everything on one pod.
  The limitation this leaves: inside vLLM real runs of different types share 192-256 tokens and replays share none, up to
  256 more uncached tokens, about 0.3 s, on the first call after a pod switches type.
- **Two pods sharing one GPU: the slowdown of 2-3 times was mostly not the pods. The same load at the same seed, rerun with no clock
  jumps, shows about 1.1 times.** Time per generated token, (duration - TTFT) / (completion tokens - 1), on the monotonic clock,
  leaving out calls with a TTFT over 4 s:
  | replay | other pod busy >= 75% of the call, median ms (calls) | other pod busy < 10%, median ms (calls) | ratio | clock jumps per hour | mean calls in flight |
  |---|---|---|---|---|---|
  | steady, first | 682 (13) | 244 (22) | 2.8 | about 100 | 1.67 |
  | steady, second | 467 (19) | 218 (21) | 2.1 | about 100 | 1.47 |
  | fan-out, cold pods | 440 (6) | 227 (2) | 1.9 | about 100 | 1.98 |
  | fan-out, after the review | 209 (9) | 199 (3) | 1.05 | 0 | 0.90 |
  | steady, final | 191 (5) | 173 (36) | 1.10 | 0 | 0.71 |
  | steady, final, second | 207 (7) | 183 (35) | 1.13 | 0 | 0.69 |
  The older and the final steady replays have the same arrivals. Older against final: calls with nothing else running 245, 217
  against 170, 179 ms per token; call p50 12.4, 10.8 against 7.1, 7.3 s; p95 70.1, 57.4 against 23.5, 21.4 s; the 142-token support
  call 97.3, 105.7 against 34.2, 41.0 s. No other pod can slow a call with nothing else running, so something on the host was slowing
  everything while the clock jumped, and those older times read low too, since that clock ran slow. What it was is unknown, and the
  jumps may be a symptom. This is the likeliest reading, not a proven one: the split between the pods changed as well (37 and 11
  calls against 26 and 22), and a slower host makes calls overlap more, so the two effects feed each other. The 1.1 times that remains
  rests on 5 and 7 calls, and these replays barely test sharing, with at most 2 calls in flight, so heavy sharing is still unmeasured.
  All of this is exploratory, with no script in the repo. An earlier version of this note called the direction real and it was raised
  as a thesis risk; that is withdrawn. P2.8's measurement replaces it, should count the jumps and use only runs without them, and
  should run at 1 pod and under real overload. If a slowdown shows there, round-robin in P2.5 may lose for that reason rather than for
  cache misses, and the simulator (P2.7, P2.9), which treats pods as independent, would differ from real pods at 2. The plan already
  allows for this: autoscaling experiments run on the simulator, P2.9's main check is 1 real pod against 1 simulated, P2.8 measures
  one pod against both, and P4.5 accepts a difference that is explained. For P2.5: at 0.7 calls in flight steady is a light load, so
  it may not separate routing policies at this rate.
- WSL2's wall and monotonic clocks disagree by an amount that changes (found by the reviews, one-off checks, no script in the
  repo). An earlier version of this note said the monotonic clock is about 8% slow and comparisons stay fair; that is wrong:
  | run | wall time between a run's calls / what was measured | `Clock change detected` lines per hour in the journal |
  |---|---|---|
  | recording, 11-02 14:39 | 1.042 | 54 |
  | four replays, 11-02 19:21-23:46 | 1.069-1.087 | about 100 |
  | after-review replay, 11-03 07:59 | 1.000 | 0 |
  | final steady replays, 11-03 08:52 and 09:02 | 1.000 | 0 |
  With no jumps `ts_start` keeps to the plan's arrivals within 0.075 s; with them it is up to 42 s off. The jumps, about 2.5 s each,
  stopped at 06:28:43 on 11-03, with no known cause. In one 60 s test while they ran, Windows measured
  66.05 s, the WSL wall clock 66.51 s and the monotonic clock 60.32 s, so the monotonic clock looks like the slow one, on that one
  test. Durations from different runs can therefore be on different scales: by 3-4% between the recording and the older replays,
  by 7-9% between those and the newest. One correction factor will not do, so P2.8 must count the jumps during each calibration run
  (`journalctl -b 0 -q -o short-iso | grep "Clock change detected"`) and not calibrate across a change. The rule against `ts_start`
  holds for short spans, where a jump swamps the call. Kubernetes and Prometheus timestamps, on the wall clock, will not line up
  with durations from the monotonic clock while the jumps last.
- The 120 s deadline can decide results under overload. It holds the whole call, as a real agent's non-streaming call is held, and
  the older steady replays' slowest calls took 97.3 and 105.7 s before it existed. support's 142-token step ran there at 684-735 ms
  per token and would fail above about 845; on the final replays it ran at 239-286 ms and took 34.2 and 41.0 s. So at this load the
  deadline matters only on a slowed host, but under overload long task types fail first, and P3.4's and P4.4's counts of completed
  runs lean toward the short ones unless they report failures per task type.
- Cache reuse matches the prediction: on the first replay of each `all_types` setting,
  cached == floor((previous prompt - 9) / 16) * 16 on 28 of 28 later steps. First steps cached each type's `by_type` value
  once warm (csv 752, contracts 736, support 800, arithmetic 336). This corrects P2.2b's note below: a one-message prompt loses
  9 template tokens at its end against the agent's 4, so the replay's shared prefix is 5 tokens shorter per step, not 4 longer.
  Cached counts then differ by 0 or 16 tokens, about 19 ms by P2.2b's fit.
- A second replay with the same seed finds the first one's text: 7 of 28 later steps cached above that bound, up to 1264 of 1277
  tokens, and the cached share rose from 0.797 to 0.897. Its match with the recording's 0.896 is a coincidence. On fresh text
  replays reuse less than the recording: first steps 0.763 against 0.879, later steps 0.814 against 0.907, and overall 0.855 against
  0.929 without each type's first call. Neither gap is a fault in the prompts. First steps are mostly the cold calls: without each
  type's first call they are 0.955 against 0.973, and the raw gap comes from the same 4 cold calls falling among 20 runs rather
  than 34. Later steps lose the repeats: on 22 of the recording's 44 later steps a run found an earlier run's repeat of the same
  question (P2.2b's note below). On a run's own previous step alone the recording would reach 0.823, or 0.818 with a replay's 9
  template tokens, against the replay's 0.814. Replayed runs each have their own text, so they cannot reproduce that, and hit rates
  in P2.5 and P3.3 will sit below the recording's.
- Repetitions need another seed or fresh pods (P2.5, P5), and so does another pattern after this one: run IDs and text depend only
  on the seed, the position and the run the order picks, so at one seed the patterns start with the same runs, and burst after
  steady on warm pods would inflate its cache hits. Another seed also changes the load, since so few runs leave it a say: steady's
  runs start 27.6 s apart at seed 1 and 15.1-24.3 s at seeds 2-5, up to 1.8 times the load.
- TTFT partly measures the warm-up P2.2b found: the first calls took 35.5 and 49.4 s to first token, both on g8fs5, while b75wv,
  already warm, took 1.2 s; after the restart 38.9 and 33.6 s; the median is 0.8 s. Warm-up does not explain all of it: the second
  replay has a 34.0 s TTFT on g8fs5 when it was warm. The slow calls stay slow after the first token too (94 s for 20 tokens). With
  no clock jumps these shrink: the final replays' largest are 12.4 s, two calls together on warm mrwpq, unexplained, and 1.0 s. P2.5
  and P2.8 need warm-up on every pod, and P2.8 should look for slow calls on warm pods.
- Replays with everything on one pod generated faster than the recording: 181 ms per token (fit on 48 warm calls, R2 0.990)
  against 226.5. The cause is open, and the host's state clouds it: the recording ran at 54 clock jumps per hour. The final two-pod
  replays fit 210 and 226 ms (R2 0.82 and 0.90), near the recording, and the surviving one-pod fan-out fits 192, so by fit two pods
  look slower. By median per token they do not: 179 and 190 against that fan-out's 187. Replays also send no tools or seed, and they
  stream. The fit on the two older steady replays is poor (R2 0.26-0.46), which the slowed host above would explain.
- Parallel branches have identical prompts, so one can reuse the other's prefill: cached 912 against 768, 1056 against 912, 400 against 352.
- Gaps are 2 ms at the median, so as P2.2b expected the gap check mostly measures timer jitter. On this trace it cannot even tell a
  replay with no gaps from a correct one, since every recorded gap is within the tolerance of 0. Until P2.4's traces have longer
  gaps, D9 is proven only by the fake-clock tests.
- Two fresh-eyes reviews ran. The second's fixes were not reviewed again, by the user's choice, against `docs/REVIEW_PROMPT.md`'s
  rule; they were checked by 24 planted bugs and the final steady replays. P2.3 went in as three commits, about 3,500 changed lines
  against PLAN's rough limit of 200 per task.
- What a passing `make replay-compare` means: two different replays with the plan's calls, the trace's tokens, a reply and TTFT on
  every call, and gaps in tolerance. It does not check arrival times, prompt text or pods, so a rate or shared prefix changed in the
  profile since the replays ran still passes: the old `all_types` 192 fan-out passes under `all_types` 0.
- Reported, not changed: `.gitignore` is outside this card, so a leftover `.partial` file shows up as untracked. A failed call's
  reason goes only to stdout, as trace.v1 has no field for it, so P3.4 must save stdout or change the schema to tell a 503 from a
  timeout. A replay's file name has no profile or config hash, so P2.9's comparison needs `OUT=`. Its only position in time is
  `ts_start`, on the wall clock. A second replay running at the same time is not refused: the output file is safe, the load doubles.
  Whether llm-d-router releases its in-flight count when a client cancels a call at the deadline is open, for P3.4 on the cluster.
  Progress lines are plain text rather than D12's JSON, like `make record`'s: a command's progress, not a component's log.
  CLAUDE.md's command list lacks `make replay-compare` and `make record`. On the simulator lines have no pod until P2.7 reads
  `x-inference-pod` in `loadgen/`, which card 30 does not list.
- Lost files: WSL shut down at 19:57, during the first fan-out replay after the fix. Pasting that command block again, its plain
  `mv` renamed the two finished steady replays over the original `-all-types-192` ones, which the block had moved aside on its first
  paste. The steady files were moved back with `mv -n` and are the ones reported here; the original steady replays are gone. Their
  numbers above come from an analysis made before that. Only the original fan-out survives, as
  `...-steady-fan-out-1-all-types-192.jsonl`: 15 of 15 calls on one pod.

### 2026-11-02 · P2.2b · green
Command: `make up PROFILE=real` · `make record EXPERIMENT=experiments/record-demo.yaml` · `wc -l`, a trace.v1 check with
jsonschema, jq and `GET /runs/{id}` over the trace · `make test` · `make lint`
Result:
- Trace: `experiments/results/traces/record-demo-e1044feb534c-d86ed436c5b2-5554fcf81b09.jsonl`, agent image
  `thesis/agent:d86ed436c5b2`, adapter `5554fcf81b09`, auto mode, 13.5 min from the first call to the last reply.
- `make record`: 34 runs, 0 failed, all 34 with more than one step, 78 lines, 78 steps in `GET /runs/{id}`:
  | task_type | runs | lines | runs of 2 steps | runs of 3 steps | prompt tokens | completion tokens |
  |---|---|---|---|---|---|---|
  | csv | 10 | 22 | 8 | 2 | 777-1067 | 18-50 |
  | contracts | 8 | 20 | 4 | 4 | 772-1286 | 31-50 |
  | support | 8 | 20 | 4 | 4 | 818-1277 | 14-142 |
  | arithmetic | 8 | 16 | 8 | 0 | 358-409 | 10-26 |
- Checks outside the recorder: `wc -l` 78; 78 of 78 lines valid trace.v1; 78 lines carry every P2.2a field; no step 1
  with a gap; the sum of steps over the 34 runs' `GET /runs/{id}` is 78; pods `vllm-5c9565db76-rn28q` and `-z8jbl`, the
  two Running pods.
- `make test`: 743 passed, training 22 passed. `make lint` passed, the trace included. These are Claude's runs on the
  final tree, after the review's fixes (tests, write_trace's mode, a comment); the user's own make test and make lint
  passed on the tree before those fixes (734 + 22 on Claude's run of that tree). The fixes touch neither the experiment
  file nor the agent's build context: its hash and tag, recomputed, still give the trace's name.
Notes:
- Tool time is almost nothing: gaps have a median of 2 ms and a maximum of 21 ms, 0.134 s against 748 s of calls (0.018%).
  The tools are deterministic Python (D10) and gap_before_ms also holds the step's Redis save. So D9's gaps change little
  on these traces: a run sends its next call as soon as the last one ends, the heaviest load a run of this length can
  make. P2.3's replay.gap_tolerance_ms will mostly measure jitter. Whether P2.4's AgentProcessBench traces have longer
  gaps is still to be seen.
- The default picker kept all 34 runs on one pod (44 of 44 later steps), with calls split 40 / 38 between the pods. One
  run at a time is the easy case, so P3.3 has to show its gain under concurrent load (P2.5, P3.7), not on this.
- Correction to P2.2a's bound (card 24, "step 2's cached_tokens > step 1's prompt_tokens - 16"): on the same pod a later
  step's cached count can be up to 19 tokens below the previous prompt. 4 of the 44 later steps fall 16-19 below. Every
  count is a multiple of 16, as the KV block predicts, and Qwen3's chat template ends a generation prompt with
  `<think>\n\n</think>\n\n`, 4 tokens on vLLM's /tokenize, which the next step's history does not hold. So the shared
  prefix ends 4 tokens before the prompt does, and 15 more can sit in a partly filled block: 4 + 15 = 19. The 22 rows that
  reused only the previous step fall 4-19 below, exactly that range, and cached == floor((previous - 4) / 16) * 16 holds
  on all 22. P3.3's affinity check should be cached >= previous prompt - 19. P2.3's synthetic prompts extend each step
  strictly, so their shared prefix is 4 tokens longer per step than the agent's: 0 or 16 cached tokens at the block's
  resolution.
- The other 22 later steps cached more than the whole previous prompt (26-357 tokens more), since the same question had
  just run on that pod with the other seed. So a trace's cached_tokens also depend on the recording's order.
- The seeds add almost no variety: 16 of the 17 questions have identical token counts on both seeds. P2.3 is unaffected,
  since its prompts are seeded per run, but P2.4's expected-steps per type rest on about 17 different runs, not 34.
- Time: 13.5 min against the 9 min estimated from the held-out medians, which is in record-demo.yaml's comment. That file
  stays as recorded, since editing it would change the hash in the trace's name; the Makefile comment says 13 min.
- A cache hit saves little time here, since generation takes most of it. A least-squares fit over the 76 lines without
  each pod's first call: duration = 340 ms + 1.19 ms x uncached prompt tokens + 226.5 ms x completion tokens, R2 0.976.
  So generation is about 661 s of the 748 s, and had nothing been cached the fit adds about 69 s (9.2%). This is one run
  at a time with no contention, and a fit, not a measurement of prefill: P2.8 measures cached against uncached directly.
  It means the routing experiments may show hit-rate gains well above their latency gains; P3.3's done-when asserts hit
  rate only, and P2.5's graph has both.
- The first call on each pod is slow even long after the pod started: 34.1 s and 36.8 s, on pods up for about 89 min and
  with 0 cached tokens, against a median of 9.3 s (maximum 13.7 s) for the other step 1 calls of the csv and contracts
  runs. P2.2a saw the same on a fresh pod (25.7 s). It is not prefill: the two calls sit 28.3 s and 24.2 s above the fit
  above. The cause is not established. The pod's only line from the first call is vLLM's warning about per-LoRA
  tokenizers (input_processor.py, 13:39:57 on vllm-5c9565db76-z8jbl), which fits one-time work on the adapter but does
  not prove it. So Ready does not mean fast: P2.8 should time this apart from the model load (D4), and experiments need
  warm-up runs on every pod.
- For P2.3: replay.shared_prefix_tokens (card 26) cannot be one number. Step 1's cached count after another question of
  the same type: csv 752, contracts 736, support 800, arithmetic 336. Across types (only two samples, since other changes
  of type moved to the other pod): contracts to support 256, csv to arithmetic 192. The prompt holds the tools a run's
  files bring, so the prefix is shared by type. The shortest step 1 prompt is 358 tokens.
- For P3.8: 10 lines send x-step 3 with x-expected-steps 2, since every call still carries agent.expected_steps_default.
  Remaining work Σ(expected-steps − step) can go negative for such a run; P2.4's per-type values make it rarer, not
  impossible.
- pytest's importlib mode registers the directory loadgen/ as the module loadgen, which hid an inner package of that name
  (ModuleNotFoundError), so the package is loadgen/load_generator (card 25).
- From the fresh-eyes review: an exclude for check-json was removed before the commit. It rested on Claude misreading
  identify's output: .jsonl has no json tag, so check-json never reads a trace. main and the order of the status and
  Redis reads had no tests; both have them now, each seen catching a deliberate bug (41 of 41 in all). write_trace opens
  with mode x, so a second make record cannot replace the trace after the check at the start. A test checks every
  committed trace against trace.v1. The second review docs/REVIEW_PROMPT.md asks for after fixes was skipped by the
  user's choice, since the fixes were small.
- Reported, not changed: vLLM's default fingerprint vllm-0.31.0-<hash8> would still pass as a pod name; P2.7's simulator
  has to set one. The experiment's hash covers its YAML only, not the attached files, and the trace's name does not cover
  config/real.yaml (system prompt, sampling): after a profile change the refusal says to delete the trace, and recording
  again reuses its name, as go_no_go's results do. A trace holds no run status: this one has no failed runs, but a later
  recording's failed runs could not be told apart from the trace alone; P2.4 decides (the user, 2026-11-02). CLAUDE.md's
  command list lacks make record.

### 2026-11-02 · P2.2a · green
Command: `make test` · `make lint` · `make up PROFILE=real` · `make smoke` ·
`kubectl exec deployment/redis -- redis-cli GET thesis:run:<run-id>:calls`, checked with jq
Result:
- `make test`: 664 passed, training 22 passed. `make lint` passed.
- `make up PROFILE=real`: vLLM with the three new flags (helm revision 5), pods vllm-5c9565db76-6bq8s and -kb852 Ready
  about 4 min after the upgrade; agent image `thesis/agent:cdaa1178225d`.
- `make smoke`: exit 0. `run-26776955616d` ("What is 7 times 8?", seed 7) done in 33 s, 2 steps, both on
  10.42.0.79:8000; prometheus skipped the two old Failed pods (P2.11).
- `thesis:run:run-26776955616d:calls`:
  ```
  {"step":1,"ts_start":1793606515407,"duration_ms":25708,"gap_before_ms":0,"expected_steps":2,"prompt_tokens":358,"completion_tokens":21,"cached_tokens":0,"pod":"vllm-5c9565db76-6bq8s"}
  {"step":2,"ts_start":1793606543527,"duration_ms":4181,"gap_before_ms":11,"expected_steps":2,"prompt_tokens":398,"completion_tokens":10,"cached_tokens":352,"pod":"vllm-5c9565db76-6bq8s"}
  ```
- jq check: steps 1..n, every field on every step, gap_before_ms 0 on step 1: true. Both steps on
  vllm-5c9565db76-6bq8s, one of the two Running pods, at 10.42.0.79 (the Gateway's endpoint). Step 2 cached 352 of
  398 prompt tokens, more than step 1's 358 - 16 (the prompt up to its last, partly filled block). Step 1 cached 0 on
  the fresh pod: with --enable-prompt-tokens-details a miss reads 0.
Notes:
- Taken over 2026-11-02 by the ~/thesis session from the worktree ~/thesis-p2.2a (its diff applied as a patch).
  experiments/finetune_data.py's scripted LLM broke on ChatReply's new fields; they default to None (card 24). A
  fresh-eyes review led to the same-pod cache check, tests for a wall clock set back, null fields and wrong-typed
  cached_tokens / usage / system_fingerprint, a generic _optional, and app.py on the loop's clock (card 24).
- Step 1 took 25.7 s (the Gateway's log: 25636 ms), step 2 4.2 s: the first request on a pod that had just started.
  Likely also why the P2.11 smoke runs took 45 s and 33 s right after pods started, against 8-10 s warm; cause not
  measured. P2.8's cold start should time the first request apart from readiness.
- The two clocks disagreed for real: step 2's ts_start is 28,120 ms after step 1's, but step 1's duration plus the gap
  is 25,719 ms. The Gateway agrees with the monotonic side (step 1 took 25636 ms; by its log times step 2 started about
  18 ms after step 1 ended), and its step 1 start (end time minus duration) is 2.47 s after the agent's ts_start: the
  wall clock moved about 2.4 s more than the monotonic clock during step 1, either a WSL2 clock correction or a paused
  VM (not told apart). Durations and gaps were unaffected, as the new test expects. P2.2b and P2.3 time replays from
  duration_ms and gap_before_ms, never from differences of ts_start.

### 2026-11-02 · P2.11 · green
Command: `make lint` · `make test` · `make vllm-deploy PROFILE=slip` (two edits of a copy of config/real.yaml) ·
`make vllm-deploy PROFILE=real` · `make smoke` with a bare test pod labelled vllm that exits at once
Result:
- Name-only edit (`model.lora.name` thesis-b03ea3894e7c, path and sha256 at `5554fcf81b09`): "vllm-deploy:
  model.lora.name thesis-b03ea3894e7c does not end with 5554fcf81b09, the start of model.lora.sha256", make Error 1,
  no helm output.
- Path edit (name back, path `~/.cache/thesis/finetune/adapters/b03ea3894e7c`): "vllm-deploy: model.lora.path
  /home/kosto/.cache/thesis/finetune/adapters/b03ea3894e7c does not end with 5554fcf81b09, the start of
  model.lora.sha256", make Error 1, no helm output.
- `make vllm-deploy PROFILE=real`: no refusal, helm revision 4, rolled out at once; vllm-fb5697bb5-4mj28 and -6nlrk
  Running, 29 min old, 0 restarts.
- First `make smoke`, exit 0 (the test pod's phase was read right after `kubectl run` and printed Pending):
  ```
  ok pods: vllm 2/2 inference-gateway 1/1 vllm-pool-epp 1/1 redis 1/1 agent 1/1
  ok agent: run run-4636541bb246 (What is 7 times 8?, seed 7) done in 45 s, answer: 7 times 8 is 56.
  ok gateway: 2 lines with run-id run-4636541bb246, steps [1,2], endpoints ["10.42.0.74:8000"]
  ok picker: 2 picks by vllm-pool-epp in the run's window, for 2 steps
  ok redis: thesis:run:run-4636541bb246 status done, step 2
  ok prometheus: vllm:num_requests_running has a sample for ["vllm-fb5697bb5-4mj28","vllm-fb5697bb5-6nlrk"]; not Running, skipped: ["smoke-failed-pod","vllm-fb5697bb5-dpnp6","vllm-fb5697bb5-rj8m2"]
  ```
- The two skipped vLLM pods: phase Failed, reason UnexpectedAdmissionError, 8 h old (STATUS Unknown in kubectl get
  pods). Pods in that state made `make smoke` fail its prometheus check until they were deleted by hand (2026-10-28
  after a reboot, 2026-11-01 after make down + up, P2.1b).
- Rerun with the card's wait line: `kubectl wait pod/smoke-failed-pod --for=jsonpath='{.status.phase}'=Failed
  --timeout=60s` -> "condition met"; `make smoke` exit 0, `run-da8104172257` done in 10 s, 2 steps on
  10.42.0.74:8000, the same pods, gateway, picker, redis and prometheus ok lines (skipped: smoke-failed-pod, -dpnp6,
  -rj8m2).
- `make lint` passed. `make test`: 630 passed, training 22 passed.
Notes:
- The card's phase line was `kubectl get pod ... -o jsonpath='{.status.phase}'`; pasted together with the next lines
  it read the phase too early, so it now waits for Failed (rerun above).
- The model.lora checks moved before the image pull, so a refused config pulls and deploys nothing.
- The first smoke run took 45 s, the rerun 10 s (P2.1b: 8 s); cause not measured.
- pre-commit's trailing-whitespace and end-of-file-fixer skip experiments/results/ from now on; the space lint
  removed from P2.1b's baseline CSV stays removed.

### 2026-11-02 · P2.1b · green
Command: `make test` · `make lint` · `make finetune-data` · `make heldout` (baseline) · `make finetune` ·
`make heldout BASELINE=experiments/results/finetune-heldout-091b52c4a457-323935f068c4-b03ea3894e7c.csv` ·
`make go-no-go EXPERIMENT=experiments/real-go-no-go.yaml` · `make smoke`
Result:
- Data (hash `091b52c4a457`): 12 kinds, 100 training and 14 held-out questions each; 5,200 training examples
  (4.94 M tokens, longest 1533, longest reply 157), 168 held-out questions, 336 runs per pass.
- Baseline: the held-out pass on the P1.7 adapter `b03ea3894e7c`, which config/real.yaml served (card 23): required
  118/168, auto 124/168 (`finetune-heldout-091b52c4a457-323935f068c4-b03ea3894e7c.csv`, 92 min of run time).
- `make finetune`: adapter `5554fcf81b09` (sha256 `5554fcf8…f54629b1`), run `b3db3c532641`, 650 steps, 9826 s of
  training (163.8 min in all, 15.12 s/step), loss 0.8163 -> 2.316e-05 (mean 0.01589), peak 1884 MiB.
- Held-out on `5554fcf81b09` (`finetune-heldout-091b52c4a457-323935f068c4-5554fcf81b09.csv`, 86 min of run time):
  required 118 -> 167/168, 49 fixed, 0 broken, McNemar p = 3.55e-15; auto 124 -> 167/168, 43 fixed, 0 broken,
  p = 2.27e-13. Without off-topic: required 118 -> 153/154 (p = 5.82e-11), auto 124 -> 153/154 (p = 3.73e-09).
  Every kind 14/14 in both modes except clause-text, 13/14. Baseline -> now (required, auto): policy 2, 8 -> 14, 14;
  clause-diff 6, 4 -> 14, 14; clause-text 4, 9 -> 13, 13; reply 11, 8 -> 14, 14; order-status 12, 12 -> 14, 14;
  compare 13, 13 -> 14, 14; off-topic 0, 0 -> 14, 14; summary, group-total, group-mean, two-step, arithmetic 14/14
  before and after.
- Real go/no-go on agent `thesis/agent:323935f068c4` with `5554fcf81b09`
  (`real-go-no-go-2b9641086502-323935f068c4-5554fcf81b09.csv`): required 10/10, auto 10/10, 0 invalid calls;
  "go: auto reaches 9/10; config/real.yaml keeps agent.tool_choice auto".
- `make smoke`: `run-015af7c3e5e4` ("What is 7 times 8?", seed 7) done in 8 s, 2 steps, both on 10.42.0.43:8000;
  pods, agent, gateway, picker, redis and prometheus ok.
- `make lint` passed. `make test`: 628 passed; training 22 collected, every one a dot (the summary line is not in
  the pasted output).
Notes:
- The one held-out miss is `heldout-clause-text-0128` in both modes ("Quote the governing law clause of
  lease-2025.txt."): get_policy(lease-2025, "governing law") instead of extract_clauses, so the quoted clause ("This
  contract is governed by the law of Norway.") is right but the expected call is missing (`run-d828cde1c2f0`
  required, `run-5a78ad53f2b9` auto). Many baseline clause-text misses were the same: get_policy is offered on every
  run with a text file (P2.1a-2), so it reads a contract's sections too. Not changed.
- Review finding: order-status is scored by the status word alone, so a contradictory answer passes. One did, in the
  baseline: `heldout-order-status-0090` (required), shipped order 5512 answered "has been shipped; … the order was
  delivered on the same day", scored correct. The baseline is really 117/168 in required (order-status 11/14) and
  the adapter fixed 50; the error favours the baseline, so the result stands. No adapter answer has it. Matching is
  also not on whole words ("5 working days" is in "15 working days"); no row was hit. Both are tightened at the P4.8
  retrain (user's choice), since changing the scorer now rewrites heldout.jsonl and needs both passes again.
- Review fixes, no data change (train.jsonl and heldout.jsonl regenerate byte for byte): replies() refuses a
  calls_per_reply that does not add up to the calls; is_correct()'s docstring says contains questions skip
  wrong_if_matches; a test comment says the name prefixes, not the years, keep document IDs apart.
- The "before" for the go/no-go, committed by the user's choice:
  `real-go-no-go-2b9641086502-323935f068c4-b03ea3894e7c.csv` (2026-11-01), the old adapter on the P2.1 agent:
  required 8/10 (2 invalid calls), auto 10/10. It ran because
  config/real.yaml first got only the new model.lora.name, with path and sha256 still at `b03ea3894e7c`, so vLLM
  served the old weights under the new name; a second deploy before the full edit gave the same 8/10 and 10/10.
  Follow-up: make vllm-deploy refuses a name or path that does not end with the sha256's first 12 digits (infra card
  after P2.1b).
- go_no_go.py's last line follows the profile now (decided 2026-11-02, card 23): a tie keeps the profile's
  agent.tool_choice, so real keeps auto at 10/10 in both modes; the no-go line no longer names the FINKI server.
- Kept mode on real: auto, agent.tool_choice unchanged. model.lora stays in config/real.yaml until P2.8, which
  measures with and without it. The adapter is stale again after P4.8 and is retrained then (card 23, option a).
- The `make up PROFILE=real` of 2026-11-01 19:20 stopped after vllm-deploy (no gateway, agent or Redis; the cause was
  not kept). WSL restarts then left 6 vLLM pods Failed at GPU admission, deleted by hand before `make smoke`.
  Follow-up: smoke checks only Running pods (infra card).

### 2026-11-01 · P2.1a-3 · go by the user's decision at 8/10 (card's bar: 9/10)
Command: `make test` · `make lint` · `make agent-deploy PROFILE=demo` · `make go-no-go` · UI questions through
`make agent-forward` + `make ui PROFILE=demo`
Result:
- `make test`: 599 passed, training 22 passed. `make lint` passed.
- A first go/no-go ran on the P2.1a-2 image (`c096322c2fdf`) with this card's prompt in the ConfigMap, since the agent
  was not redeployed: required 8/10, auto 6/10. Not this card's result; its CSV
  (`demo-go-no-go-1f9b63bc24ca-c096322c2fdf.csv`) is not committed.
- Go/no-go on agent `thesis/agent:323935f068c4` (`experiments/results/demo-go-no-go-1f9b63bc24ca-323935f068c4.csv`):
  required 8/10 correct, 0 invalid calls; auto 8/10 correct, 0 invalid calls. P1.6c had required 10/10, auto 8/10.
- All four misses are two-step, both seeds, both modes; summary, group-total, group-mean and compare are 16/16.
  Required names Widget with a wrong revenue ($2,224.00, expected $15,116.50). Auto answers $15,116.50 but is scored
  wrong, so it lacks the scorer's group_by(product, units, sum) call: the right number by another route. The runs'
  calls were not opened.
- UI on the same image: "what is 8 to the power of 3?" -> calculator("8*8*8"), 512, 2 steps. "what is the square root
  of 128?" -> sqrt(128) (pattern refused), 128**0.5 (evaluator refused), then 128**0.5 again at every step, answered
  by the repeat guard each time, until agent.max_steps: failed.
Notes:
- The user called it a go at 8/10 in required (the kept mode, D10), below card 22's 9/10. Recorded as such.
- The calculator plays no part in two-step (CSV tools only). Since P1.6c the prompt gained the support and contracts
  clauses and the new calculator clause, and the repeat guard came in (P2.1a-2); which of them cost two-step is not
  measured. P4.7 measures the scenarios after P4.8.
- Follow-up, not changed: a repeat of a call whose result was an error gets "its result is above; use that result",
  and repeats do not count toward agent.max_invalid_calls, so such a run ends only at agent.max_steps. Counting
  repeats as invalid, or another message when the earlier result was an error, would end it sooner.
- Card 22's two checks on `323935f068c4` (POST /runs, seed 7): "what is 2x2x2?" (`run-45b690d5a295`) ->
  calculator("2x2x2"), "The result of 2x2x2 is 8."; "what is 7 times 8 plus 3?" (`run-32732b43488e`) ->
  calculator("7*8+3"), "59". One calculator call each. Earlier, on the old image, the UI showed multiply(2, 2) -> 4.
- `make smoke` on `323935f068c4`: passed (exit 0).

### 2026-11-01 · P2.1a-2 · green (fourth demo run, after two red and one stuck)
Command: `make test` · `make lint` · `make agent-deploy PROFILE=demo` · `make agent-forward` · a POST /runs with
`agent/tests/fixtures/orders.csv` (type csv) and `policies.txt` (type text), seed 7, "Order 1042 arrived damaged,
what can the customer do?" · GET /runs/{id}, after each change below
Result:
- `make test`: 554 passed, training 22 passed. `make lint` passed.
- Run 1 (`run-b9df47bce692`, every tool offered, support clause after the CSV clause): failed, 3 invalid calls,
  group_by(orders, by status, value "damaged", row_count) three times. "damaged" is no column; the runtime's check
  rejected it with the allowed columns and the model repeated it unchanged.
- Run 2 (`run-7cbd121d0b5a`, prompt reworded: support clause first, "For other questions about the attached CSV
  files"): the same three calls, word for word. The prompt was live: the contracts question on it
  (`run-1861021aaa96`) went straight to diff_clauses and was done in 2 steps (4 before), answer correct. Rule 8:
  stopped, cause brought to the user.
- Fix (user's choice): a CSV with an order_id column gets no CSV tools until P4.8.
- Run 3 (`run-e33d8fe3cf2c`): get_order(1042), get_policy(damaged items), draft_reply, then draft_reply again with
  the same arguments at every step; stopped reading at step 6, the reply right each time.
- Fix (user's choice, both together): draft_reply's reply under "summary" and its description saying the reply is
  the final answer; loop.py answers a call identical to an earlier one in the run with a tool error pointing to the
  final answer instead of running it again.
- Run 4 (`run-8a35b723d2b3`): done in 6 steps: get_order, get_policy, draft_reply, calculator(divide, 14, 24),
  draft_reply (answered by the repeat guard), final_answer. Answer: "Dear Marko Ilievski, about your order 1042
  (item: Office chair, status: delivered, ordered_on: 2026-10-10, delivered_on: 2026-10-15, amount: 189.00): our
  Damaged items policy says: "An item that arrived damaged can be returned or replaced free of charge within 14 days
  of delivery. Send a photo of the damage with the request." Counted from the delivery on 2026-10-15, the 14 days end
  on 2026-10-29."
Notes:
- The repeat guard ended the run: the summary key and description alone did not stop the second draft_reply
  (step 5). Since both changes went in together, run 4 cannot say whether the summary key helped at all.
- calculator(divide, 14, 24) means nothing: the calculator is still offered on runs with files; P2.1a-3 removes it.
- Required mode does not keep argument values inside their enums: "damaged" was generated in demo mode
  (tool_choice required). vLLM v0.31.0 constrains required mode with the hermes structural tag (P1.7 step 1 notes),
  and the P1.7 baseline already had 24 invalid calls in required mode. D10's "a malformed call is impossible" holds
  for the call's format, not for its values; the runtime's check is what catches them. Reported, not changed.
- What the 1.7B does with a question is decided by which tools a file brings more than by the prompt's order. P4.8's
  scenario step replaces the order_id rule.

### 2026-11-01 · P2.1a-1 · green
Command: `make test` · `make lint` · `make up PROFILE=demo` · `make agent-forward` · a POST /runs with the two fixture
contracts (`agent/tests/fixtures/contract-2025.txt`, `contract-2026.txt`, `type: text`, seed 7) and "What changed
in the termination clause between the two contracts?" · GET /runs/{id}
Result:
- `make test`: 523 passed, training 22 passed (run as two halves: with the demo cluster up, the full target was
  killed with exit 137, out of memory). `make lint` passed.
- First run (`run-7204dbeaf8df`), done in 4 steps: read_document(contract-2025), read_document(contract-2026),
  diff_clauses(contract-2025, contract-2026, termination), final_answer. Answer: "The termination clause has 1 change
  between contract-2025 and contract-2026." The right tools, but the model copied diff_clauses' summary, which only
  counted the changes; the 30 -> 60 days was in the result's changes list and not in the answer.
- Fix (with the user): diff_clauses returns no changes list; its summary holds every shown change.
- Second run (`run-1d65bce23438`, agent `thesis/agent:57ce6de40346`), done in the same 4 steps. Answer: "The
  termination clause changed from contract-2025 to contract-2026: "this agreement with 30 days' written notice."
  became "this agreement with 60 days' written notice."."
Notes: the 1.7B read the two contracts in two steps both times, not with two calls in one reply; the runtime runs
several calls of one reply as one step (unit test), and the parallel LLM calls P3.6 needs come from the replayer's
fan-out (P2.3). The answer copies the tool's sentence word for word, as with compare in P1.6c: a tool's summary is
what the demo model answers with, so it has to carry the facts. Whether the model gets the clause right across
questions is P4.7's measure. The P1.7 adapter on the real profile is stale from here (tools and prompt changed);
P2.1b retrains it.

### 2026-10-31 · P1.7 step 3 · green
Command: `make test` · `make lint` · `make down` · `make finetune` · `make up PROFILE=real` ·
`make heldout BASELINE=experiments/results/finetune-heldout-d384c6bd2721-99df636ae969.csv` ·
`make go-no-go EXPERIMENT=experiments/real-go-no-go.yaml`; on 2026-11-01 `make smoke` · `make down` · `make finetune`
(the resume check)
Result:
- `make finetune` (experiments/finetune-train.yaml, run `13105c818230`, data `6e3ac3eda752`): 3196 examples, 400
  optimizer steps (2 epochs x 200), 7246 s of training (2 h 01 min, 18.1 s per step), 125.7 min with loading and
  tokenizing. Loss 1.044 at step 1, 0.03 by epoch 0.15, under 1e-3 from epoch 0.55, 2.832e-05 at the end; mean 0.0224.
  Peak reserved by torch 1652 MiB. Adapter `~/.cache/thesis/finetune/adapters/b03ea3894e7c`, sha256
  `b03ea3894e7c…b9ef`. Loss per log step in `~/.cache/thesis/finetune/runs/13105c818230/loss.jsonl`.
- `make test`: 468 passed, training 22 passed. `make lint` passed.
- Held-out with the adapter (agent `thesis/agent:f1dd57208cf9`, CSV
  `experiments/results/finetune-heldout-6e3ac3eda752-f1dd57208cf9-b03ea3894e7c.csv`), against the baseline:

  | kind | required | auto |
  |---|---|---|
  | summary | 13 -> 14/14 | 13 -> 14/14 |
  | group-total | 11 -> 14/14 | 8 -> 14/14 |
  | group-mean | 7 -> 14/14 | 7 -> 14/14 |
  | compare | 2 -> 14/14 | 2 -> 14/14 |
  | two-step | 0 -> 13/14 | 0 -> 14/14 |
  | arithmetic | 0 -> 14/14 | 0 -> 14/14 |
  | off-topic | 0 -> 14/14 | 0 -> 14/14 |
  | all | 33 -> 97/98 | 30 -> 98/98 |
  | without off-topic | 33 -> 83/84 | 30 -> 84/84 |

  Paired by question: required 64 fixed, 0 broken, McNemar p = 1.08e-19 (without off-topic 50 fixed, p = 1.78e-15);
  auto 68 fixed, 0 broken, p = 6.78e-21 (54 fixed, p = 1.11e-16). Invalid calls 24 -> 1 (required), 15 -> 0 (auto).
- Real go/no-go with the adapter (`experiments/results/real-go-no-go-2b9641086502-f1dd57208cf9-b03ea3894e7c.csv`):
  required 10/10, auto 10/10, 0 invalid calls, against 4/10 and 4/10 for the plain 0.6B and 10/10, 8/10 for the
  demo's 1.7B (P1.6 rerun). Auto two-step, which the 1.7B gets wrong in both seeds, is right in both.
- `make smoke` on the adapter: exits 0; run `run-e34304c21a56` ("What is 7 times 8?") done in 54 s, answer "7 times 8
  is 56.", 2 gateway lines and 2 picks for steps [1,2], both on 10.42.0.13:8000.
- Resume check, `make finetune` again on the finished run: "resuming from .../runs/13105c818230/checkpoint-400", 0
  steps trained, loss 1.044 -> 2.832e-05 read back from the checkpoint, adapter
  `~/.cache/thesis/finetune/adapters/b03ea3894e7c` with the same sha256, peak 1666 MiB.
Notes:
- vLLM applies the adapter's weights, which step 1 could not show: the answers changed on 64-68 of 98 questions.
- The one miss, required heldout-two-step-0061: the model found the route with the highest total weight, then
  divided that total by 4 itself ("15040.23 / 4 = 3760.06") instead of calling group_by with mean; the pass's only
  invalid call was in that run.
- Kept mode: auto. The card's rule (decided 2026-10-30 with the user) is the mode the adapter does best in: auto 98/98
  against required 97/98 on held-out, 10/10 each on the go/no-go. config/real.yaml already has auto, so it does not
  change. go-no-go printed "config/real.yaml keeps agent.tool_choice required": its decide() is the demo's rule
  (required on a tie, D10), and it names the profile's file without reading the profile's mode. Reported, not fixed.
- Runs take about twice as long on the adapter at the same number of steps: held-out median 8.1 -> 16.1 s (required)
  and 7.0 -> 11.1 s (auto); go/no-go 11.6 -> 18.1 s and 6.0 -> 15.1 s; mean steps per run 2.46/1.88 -> 2.28/2.28.
  Each LLM call is slower with --enable-lora; not measured per call. This matters for P2.8, which calibrates the
  simulator on the real profile. Decided 2026-11-01 with the user: model.lora stays in config/real.yaml until P2.8,
  which measures time to first token and time per output token with and without the adapter, then picks the profile
  to calibrate on.
- The smoke run took 54 s for 2 steps, against 14 s on the plain 0.6B (P1.5) and the held-out median of 11-16 s; one
  run, cause not measured.
- The resume check is not the card's Ctrl+C mid-run (decided 2026-11-01 with the user: that needs a new run
  directory and another 2 h). It shows that a run with checkpoints resumes from the newest one and that the same
  weights publish to the same adapter directory; resuming mid-epoch is covered only by transformers' Trainer.
- Training took 2 h, not the planned 1.5 h: 1.2 s per example against the spike's ~1 s estimate. The loss went from
  7.9e-05 at epoch 0.85 to 2.8e-05 at the end; with no epoch-1 adapter kept, whether it helped is not known.
- The held-out set shares the generator's phrasings; the go/no-go's hand-written questions on sales.csv are the test
  of unseen wording, and they are 20/20.
- The adapter is tied to today's system prompt, tool definitions and result format: P1.6f and P2.1 change them, and
  then make finetune-data and make finetune have to run again.

### 2026-10-30 · P1.7 step 2 · green (baselines in)
Command: `make up` · `make heldout` (data hash `d384c6bd2721`) · `make test` · `make lint` · `make finetune-data`
(data hash `6e3ac3eda752`) · `sha256sum ~/.cache/thesis/finetune/data/*/heldout.jsonl` ·
`make go-no-go EXPERIMENT=experiments/real-go-no-go.yaml` (on 2026-10-29, same agent `thesis/agent:99df636ae969`)
Result:
- `make finetune-data` (experiments/finetune-data.yaml, data hash `6e3ac3eda752`): 3196 training examples from 100
  trajectories per kind and mode (summary, group-total, group-mean, compare 200 examples each; two-step 300; arithmetic
  398; off-topic 100), 98 held-out questions (14 per kind). sha256 of train.jsonl + heldout.jsonl
  `a00a8e7650e4…03ae`. `render.py`: 2,856,844 tokens in all, length p50 926, p95 1156, max 1297; reply max 54 tokens;
  0 over model.max_model_len 4096.
- heldout.jsonl is byte-identical under `d384c6bd2721` and `6e3ac3eda752` (sha256 `f919af5aab35…7995`): the held-out
  split has its own seed, so the baseline scored on `d384c6bd2721` holds for the data step 3 trains on.
- Held-out baseline, plain Qwen3-0.6B-GPTQ-Int8, real profile, CSV
  `experiments/results/finetune-heldout-d384c6bd2721-99df636ae969.csv`, 196 rows:

  | kind | required | auto |
  |---|---|---|
  | summary | 13/14 | 13/14 |
  | group-total | 11/14 | 8/14 |
  | group-mean | 7/14 | 7/14 |
  | compare | 2/14 | 2/14 |
  | two-step | 0/14 | 0/14 |
  | arithmetic | 0/14 | 0/14 |
  | off-topic | 0/14 | 0/14 |
  | all | 33/98 | 30/98 |

- Real go/no-go baseline (`experiments/results/real-go-no-go-2b9641086502-99df636ae969.csv`): required 4/10 correct,
  13 invalid calls; auto 4/10 correct, 7 invalid calls.
- `make test`: 449 passed, training 9 passed. `make lint`: mypy failed on test_heldout.py's FailingLLM
  (`raise self._failure` after a branch mypy cannot narrow); it now raises an exception first and a response's status
  error after, and a success status fails the test.
Notes:
- The zeros are the model, not the scorer (required rows read back): arithmetic answers a wrong number, in 11 of 14
  runs after a single calculator call for a 2-4 operation question (e.g. 3.17 for 209); two-step answers the first
  step's group or value, not the second; off-topic answers the question itself (14 of 14 runs one step, no tool), as
  expected: the fixed sentence is only in the training data. Compare mostly subtracts the wrong totals or answers in
  prose.
- Training cut from 400 to 100 questions per kind on 2026-10-30, with the user, after this baseline started: ~3,200
  examples at p50 926 tokens, ~45 min per epoch at step 1's speed.
- Held-out cut from 100 to 14 per kind on 2026-10-30, with the user: 1400 runs took 4-6 h per pass, and the set is
  scored twice. ±10 points per mode at 95% still shows a clear gain; per kind (±26) it is only a hint. Step 3 compares
  against this baseline with BASELINE=<csv>, paired by question (McNemar).
- The first 1400-run baseline (data hash `0b29e29f172e`) stopped twice: Windows sleep on 2026-10-29 at 287 runs (a
  re-run on a cluster that wasn't ready wrote over its CSV; heldout.py now appends and resumes), and at 321 runs on
  heldout-compare-0322's 400 (now a wrong run: only a 5xx or no connection stops the run). Its rows are dropped. Partial
  required-mode scores at 100 per kind: summary 60/100, group-total 73/100, group-mean 66/100, compare 6/21.
- An earlier `make heldout` killed before its first row left a 0-byte CSV, which the next run refused (no header).
  result_csv now flushes the header when it creates the file (test_result_csv_has_the_header_on_disk_before_the_first_row).

### 2026-10-29 · P1.7 step 1, second run · green (go for step 2)
Command: `make finetune-spike` · `make lora-check` · `make lint`, cluster down; after the first run's two changes
(logits for the reply only, lora-check comparing base and adapter), decided with the user on 2026-10-28
Result:
- Tokenizer files the same as in the first run. 796 MiB of the GPU used, 3300 MiB free before loading.
- Length 2048: torch peak 1782 MiB, whole GPU 2612 MiB, 1.50 s/step. Length 4096: torch peak 2118 MiB, whole GPU
  2948 MiB, 3.26 s/step. Both fit, with 1182 MiB left at 4096. LoRA rank 16: 10,092,544 trainable parameters.
- Spike adapter: `~/.cache/thesis/finetune/spike-adapter`, sha256 `fae2e213e325…7106`.
- `make lora-check` OK. GPU memory used: 1923 MiB without the adapter, 1954 MiB with it, 31 MiB more (21 MiB in the
  first run); two real pods with the adapter stay inside the ~160 MiB they leave free.
- "What is 7 times 8?" with the agent's calculator tool, temperature 0: base and adapter both called
  calculator(multiply, 7, 8), in auto mode and in required mode. In required mode the content is "" and the call
  comes back parsed by the hermes parser, which shows the model writes `<tool_call>` tags there too, as the vLLM code
  says (first run's notes). Step 2 trains both modes on the same turn format.
- `make lint`: `mypy-training` failed on `loss.backward()`, which torch leaves without type annotations; replaced by
  the annotated `torch.autograd.backward(loss)`, the same call. `make lint` then passed, `mypy (strict, training)`
  included.
Notes:
- Go for step 2: training fits at max_model_len, vLLM v0.31.0 serves a LoRA adapter on the GPTQ-Int8 0.6B for 21-31
  MiB, and the template vLLM serves is the base model's.
- Not shown: that vLLM applies the adapter's weights. The answers were identical, and the spike's loss was 0.000 from
  the first step (the last 64 tokens of a repeated text are predictable), so its adapter barely moved from zero.
  Step 3's held-out run on the trained adapter shows it; identical answers there would point to this.
- Speed for step 2's training size: ~1.5 s per 2048-token example and 3.3 s per 4096-token one, at batch size 1. The
  real examples' lengths come from step 2's generator.
- The spike took longer than its 1-hour box, over two sessions: the downloads (~6.5 GB) and the rerun after the
  first run's failure.

### 2026-10-28 · P1.7 step 1, first run · red (training does not fit as measured)
Command: `make down` · `uv sync --locked --project training` · `make finetune-spike` · `make lora-check`
Result:
- Tokenizer: `tokenizer.json` (sha256 `aeb13307…dae4`) and `tokenizer_config.json`, which holds the chat template
  (`d5d09f07…8101`), are the same for Qwen/Qwen3-0.6B `c1899de2` and Qwen3-0.6B-GPTQ-Int8 `d3f20e7e`.
- LoRA rank 16 on all 7 projections: 10,092,544 trainable parameters. 796 MiB of the GPU used before loading.
- Length 2048: torch reserved 5940 MiB at peak, more than the 4096 MiB GPU, so it ran out of shared system memory
  (WSL's sysmem fallback); 2.29 s/step. Length 4096: 10688 MiB reserved, an OOM warning, 22.48 s/step. Neither fits.
- Cause: the logits over the whole vocabulary. The failed allocation was 2,489,319,424 bytes = 4096 tokens x 151,936
  x 4 bytes, the fp32 logits of one sample; at 2048 they are 1187 MiB, plus their bf16 copy and both gradients.
- `make lora-check`: vLLM v0.31.0 loads the spike's adapter on the GPTQ-Int8 model and answers as `thesis-spike`.
  GPU memory used 1891 MiB without the adapter and 1912 MiB with it: 21 MiB per pod, well inside the ~160 MiB two real
  pods leave. Auto mode answered "The result is 56." without a tool call, so the check failed before required mode.
- `make lint`: `mypy-training` failed on `enable_input_require_grads` (untyped).
Notes:
- vLLM v0.31.0 code, read in the pinned image: the hermes parser has `structural_tag_model = "hermes"`
  (`tool_parsers/hermes_tool_parser.py:35`), which sets `supports_required_and_named = False`
  (`tool_parsers/abstract_tool_parser.py:67-70`), so required mode is constrained by a hermes structural tag
  (`parser/abstract_parser.py:519-549`) and parsed like auto (`:384`). The model writes `<tool_call>` tags in both
  modes, not a JSON list. Not yet seen in a response: lora-check stopped before its required-mode call.
- The spike's adapter is not neutral: 10 steps at lr 1e-4 on repeated text. Expecting the base model's tool call from
  it was the check's mistake; the request alone does not show whether base or adapter skipped the tool.
- `enable_input_require_grads` removed: transformers 5.19 checkpoints non-reentrantly by default
  (`modeling_utils.py:3137`), which does not need it.
- The spike measured "fits" only by printing numbers; peak reserved above the free VRAM should be a failure.

### 2026-10-28 · P1.6 rerun for Gate 1 · green (go)
Command: `make agent-deploy PROFILE=demo` · `kubectl delete pod -l app.kubernetes.io/name=vllm
--field-selector=status.phase=Failed` · `make go-no-go`
Result:
- `make go-no-go`: 20 rows in `experiments/results/demo-go-no-go-1f9b63bc24ca-99df636ae969.csv` (agent
  `thesis/agent:99df636ae969`). required 10/10 correct, 0 invalid calls; auto 8/10 correct, 1 invalid call. Go;
  config/demo.yaml keeps agent.tool_choice required.
- All 20 answers are word for word the ones of P1.6c (`0d822ba16e8e`), auto two-step wrong in both seeds as there.
Notes:
- The tag is not P1.6c's: P1.4b-1 added the events endpoint (app.py, config.py, events_poll_seconds). loop.py,
  tools.py, csv_tools.py, llm.py and the system prompt are unchanged since P1.6c, so the model got the same requests;
  this run ties the result to the code Gate 1 is tagged on.
- The first `make smoke` after the deploy failed at prometheus: `vllm-9d9d6db6f-778ld` was left in phase Failed
  (UnexpectedAdmissionError) after k3s restarted, the second time this happened. Open: a card so a restart costs no
  manual delete.

### 2026-10-28 · P1.6d + P1.6e · red (no-go, both undone)
Command: `make up PROFILE=demo` · `make go-no-go`, twice: with P1.6d and P1.6e, then with P1.6d alone
Result:
- P1.6d + P1.6e (agent `thesis/agent:a7184f58c573`, prompt with the off-topic sentence): required 7/10, auto 7/10,
  0 invalid calls. No-go.
- P1.6d alone (same agent, sentence taken out as card 15e says): required 8/10, auto 6/10, 0 invalid calls. No-go.
  `demo-go-no-go-1f9b63bc24ca-a7184f58c573.csv` is on branch `wip/p1.6d-calculator-expression` with the code that
  made it; the first run's CSV had the same name and was overwritten.
- group-total ("total revenue of the North region"): 1/4 in the first run, 0/4 in the second, against 4/4 in P1.6c.
  In every run read from Redis the model called group_by(region, revenue, sum), got North's 14351.1, then called
  calculator("14351.1 + 11341.8 + 10622.2 + 9551.0") and answered 45,866.10.
- two-step, auto: 0/2 in both runs, as in P1.6c. The answer reads right ("Widget ... 15116.5"), but the model
  counted rows per product (all tie at 12) and compared only Widget and Gadget, so Widget is a guess and the
  scorer's expected group_by(product, units, sum) call is missing. required two-step lost one seed in the first run
  (Gizmo, the most revenue, named as the most units).
Notes:
- The whole-expression calculator is the cause, not the off-topic sentence: without the sentence group-total still
  fails every run. With one operation per call (P1.6c) the 1.7B never added the groups; an expression invites it.
- Rule 8: two no-gos with this calculator, so P1.6d and P1.6e are undone and Gate 1 stands on P1.6c (required
  10/10). Decided with the user: next, P1.6f offers the calculator only on runs without files, on a green gate, and
  starts from the saved branch. The 0.6B keeps answering 2x2x2 with 4 until then.
- go_no_go.py names its result after the experiment file and the agent image tag, not the profile, so a run with
  only a prompt change overwrites the previous result. Reported, not fixed (outside these cards).

### 2026-10-28 · P1.5 · green
Command: on the demo profile `make smoke` · `kubectl scale deployment/agent --replicas=0` · `make smoke` ·
`kubectl scale deployment/agent --replicas=1` · `make smoke` · `make agent-check`; then `make down && make up` (real)
· `make smoke` · `make agent-check`
Result:
- Demo (one Qwen3-1.7B pod, agent `thesis/agent:0d822ba16e8e`, tool_choice required), first run:
  ```
  ok pods: vllm 1/1 inference-gateway 1/1 vllm-pool-epp 1/1 redis 1/1 agent 1/1
  ok agent: run run-5b9078ffd703 (What is 7 times 8?, seed 7) done in 4 s, answer: 56
  ok gateway: 2 lines with run-id run-5b9078ffd703, steps [1,2], endpoints ["10.42.0.12:8000"]
  ok picker: 2 picks by vllm-pool-epp in the run's window, for 2 steps
  ok redis: thesis:run:run-5b9078ffd703 status done, step 2
  ok prometheus: vllm:num_requests_running has a sample for ["vllm-9d9d6db6f-x6thv"]
  ```
- Agent scaled to 0: `FAIL pods: agent: all of at least 1 pod Ready expected, 0 of 0 Ready`, exit 1.
- Agent back at 1: six ok lines again, run `run-deefd9f23c4d`, 4 s, same steps and pod.
- `make agent-check` OK on demo (run `run-380acb21befb`: calculator multiply(7,8), then final_answer "56") with the
  shared calls from `infra/checks/agent_calls.sh`.
- Real, smoke run right after `make up` exit 0 (two Qwen3-0.6B pods, same agent image):
  ```
  ok pods: vllm 2/2 inference-gateway 1/1 vllm-pool-epp 1/1 redis 1/1 agent 1/1
  ok agent: run run-ffd2dab2050d (What is 7 times 8?, seed 7) done in 14 s, answer: The result is 56.
  ok gateway: 2 lines with run-id run-ffd2dab2050d, steps [1,2], endpoints ["10.42.0.13:8000"]
  ok picker: 2 picks by vllm-pool-epp in the run's window, for 2 steps
  ok redis: thesis:run:run-ffd2dab2050d status done, step 2
  ok prometheus: vllm:num_requests_running has a sample for ["vllm-5fff45f674-4687g","vllm-5fff45f674-d5rrf"]
  ```
- `make agent-check` OK on real (run `run-a5ad24db34bf`, 2 steps on 10.42.0.13, text answer "The result is 56.").
Notes:
- Both D10 modes pass the same check: required ends with final_answer ("56"), auto answers in text. Both take 2 steps,
  so expected-steps 2 holds in both.
- The real smoke ran 12 s after the agent pod started and right after the vLLM pods loaded: the run took 14 s against
  4 s on the warm demo cluster, as in P1.3b's first run on fresh pods (26.8 s). It went to the agent pod's IP, so the
  Service lag seen in P1.6c could not hit it.
- The picker check is linked to the run by time only: the EPP's "Request handled" line has its own x-request-id but
  no run-id, and the access log does not carry that id.
- The pods check compares each Deployment's Ready pods with its own `spec.replicas`, not with the profile in
  `config/`: that works on any profile without a PROFILE argument and stays right once KEDA sets the vllm count, but a
  vllm Deployment scaled down by hand would pass.
- After the review, every failure path prints its "FAIL <layer>" line (vllm pod list, a run state that is not JSON,
  EPP log read and parse reported apart); the passing output above is unchanged.
- The cluster is on the real profile again.

### 2026-10-28 · P1.6c · green (go)
Command: `make test` · `make lint` · `make agent-deploy PROFILE=demo` · `make go-no-go`
Result:
- `make go-no-go`: 20 rows in `experiments/results/demo-go-no-go-1f9b63bc24ca-0d822ba16e8e.csv` (experiment file
  `1f9b63bc24ca`, agent `thesis/agent:0d822ba16e8e`). required 10/10 correct, 0 invalid calls; auto 8/10 correct,
  1 invalid call (compare seed 2, corrected on the retry). Decision: go; config/demo.yaml keeps agent.tool_choice
  required.
- Against P1.6b (required 6/10, auto 7/10), same questions and seeds:
  - compare: required 0/2 -> 2/2, auto 1/2 -> 2/2. required copies the new summary sentence word for word ("North's
    sum of revenue (14351.1) is 3728.9 higher than South's (10622.2), 35.1% more."); auto words it itself, with the
    right direction.
  - two-step: required 0/2 -> 2/2: it now sums units per product ("Widget ... 617.0 units ... 15116.5"). auto
    0/2 -> 0/2: both runs name Gizmo with Widget's 617 units and Gizmo's revenue, so the products from the two
    group_by results get mixed up.
  - summary, group-total, group-mean: 12/12 as before. Numbers come rounded ("17.83", not "17.833333333333332").
- required takes 3-6 steps and 6-14 s per run, auto 2-5 steps and 3-24 s.
Notes:
- The tools changed, not the model or the prompt: compare returns higher, lower, a non-negative difference,
  percent_more and a summary sentence; agg count is now row_count; CSV tool numbers are rounded to
  agent.result_decimals (2).
- Three reruns failed before this one, none of them on the model:
  - The first crashed in the switch to auto with a connect timeout. The auto pod was Ready, but the node's Service
    rules still led to the deleted required pod more than 10 s after it was gone (k3s API stalls, as in P0.7, P1.1,
    P1.2). Second failure of reaching the restarted agent through the Service, so per rule 8 it stopped there; decided
    with the user: go_no_go.py sends the runs to the one Ready agent pod's IP.
  - The same run scored both required compare answers wrong: wrong_if_matches read the "35.1% more" after South's
    value as a claim about South. It now needs the comparative's "than" within two words. That sentence is a test.
  - The next one stopped at the first switch: ready_pod_ip compared whole condition dicts, and real conditions carry
    timestamps too, so no pod was Ready. The test pods now carry them.
- Result files now carry the agent image tag (`<experiment>-<yaml hash>-<agent tag>.csv`), so P1.6b's
  `demo-go-no-go-9440b109d5fa.csv` belongs to agent `c61bb199c383`.
- The demo should use required: auto's remaining failure is a two-step question, the kind of multi-call question the
  demo needs most. Open for P2: auto stays the mode of the real and sim profiles (D10), where traffic shape matters
  more than answers.

### 2026-10-28 · P1.6b · red (no-go)
Command: `make down && make up PROFILE=demo` · `make test` · `make go-no-go`, run three times (see notes)
Result:
- `make up PROFILE=demo` exit 0: `thesis/agent:c61bb199c383` imported in 8.3 s; redis and agent Running 1/1 next to
  one vLLM pod (Qwen3-1.7B-GPTQ-Int8).
- `make test`: 311 passed, 32 of them the new scorer tests.
- Final scorer, `experiments/results/demo-go-no-go-9440b109d5fa.csv`, 20 rows: required 6/10 correct, 0 invalid
  calls; auto 7/10 correct, 1 invalid call (group-mean seed 1, corrected on the retry). Decision: no-go.
  config/demo.yaml keeps agent.tool_choice required.
- Per question, both modes and seeds together: summary 4/4, group-total 4/4, group-mean 4/4, compare 1/4,
  two-step 0/4.
- required takes 3-6 steps and 6-15 s per run, auto 2-4 steps and 3-13 s: in required mode the model opens with
  csv_summary on most questions and needs one more call for final_answer.
Notes:
- First run, scored as planned (a number in the answer within 1%, the expected tool ran): required 10/10,
  auto 9/10, "go". The run histories in Redis showed it passed wrong runs:
  - compare: all 4 runs called `compare(left=North, right=South)`, got `difference: -3728.9`, and 3 answered
    "North made $3,728.90 less than South". The scorer read numbers without their sign.
  - two-step: all 4 runs ranked the products with `group_by(agg=count)`. Every product has 12 rows, so the top
    product was a guess: Widget 3 times (right by luck, one of them also saying Widget sold "a total of 12" units,
    not 617), Gadget once.
- Scorer strengthened (decided 2026-10-28): `expected_calls` names a call's arguments where the number does not
  prove the call (two-step: group_by by product, value units, agg sum), and `wrong_if_matches` rejects a compare
  answer that says North is lower. Re-scoring the first run's 20 histories from Redis gave 6/10 and 7/10, the
  same as by hand.
- Second run crashed when it switched to auto: its first auto run ended with final_answer, so the old required
  pod answered it. That pod was still terminating after `kubectl rollout status` returned, and the script's pooled
  keep-alive connection still led to it; the next poll was refused when it exited. Fixed in go_no_go.py: the
  switch waits until the old pod is deleted, each mode gets a new HTTP client, and every done run is checked for
  the mode that served it (final_answer only in required). The first run was clean: all 10 required runs ended
  with final_answer, none of the 10 auto runs did.
- Third run, before that fix: the same 20 answers word for word as the first run. With fixed seeds the demo model
  is deterministic here, so a tool change can be compared run for run.
- The failures are in how two tool results read, not in the model: the three single-aggregate kinds are 12/12 in
  both modes. Next (decided 2026-10-28): a card that makes compare name the higher group with a positive
  difference and gives group_by's row count a name that cannot pass for a total, then `make go-no-go` on the
  unchanged experiment. Fine-tuning was considered and dropped: GPTQ weights cannot be trained, QLoRA on the FP16
  1.7B barely fits the ~3.2 GiB of free VRAM, it needs new dependencies and training data, and it does not target
  the two misreadings.
- Answers copy floats as they come ("17.833333333333332"). Not wrong, but worth rounding in the tool results in the
  same card.

### 2026-10-28 · P1.3b · green
Command: `make down && make up` on a fresh cluster (the night left 4 vLLM pods Unknown and 2 never Ready after k3s
restarted), then `make agent-check`
Result:
- `make up` (2026-10-27) exit 0: deploy-agent built `thesis/agent:1027ead9b883` (~220 MB), imported it into k3s in
  9.3 s, and rolled out redis and agent; both Running 1/1 next to the two vLLM pods, the Gateway and the EPP.
- `make agent-check` OK: run `run-bcf08c6a0ef0`, "What is 7 times 8?" seed 7. Step 1 `calculator multiply(7,8)` ->
  56, step 2 "The result is 56.". Access log: `{"step":"1","expected-steps":"2","endpoint":"10.42.0.12:8000"}` and
  step 2 on the same pod. Redis `thesis:run:run-bcf08c6a0ef0`: status done, step 2, expected_steps 2,
  invalid_calls 0, 5 messages.
Notes:
- expected-steps 2 in the access log is the profile's new value, so a ConfigMap change reaches the pod through the
  thesis/config-hash restart (P1.6b switches the D10 mode this way).
- The run took 26.8 s (created_ms to updated_ms), against ~3 s per run on the warm cluster the day before: most likely
  the first requests to freshly loaded pods. RUN_TIMEOUT_SECONDS (300 s) covers it; watch it in P1.5.
- Both steps landed on one pod, as on 2026-10-27: nothing pins a run before P3.3, so this is the default picker's
  prefix-cache scorer matching the shared prompt.

### 2026-10-27 · P1.3b model check · done
Command: `make down && make up` (exit 0; redis and agent Running 1/1 next to both vLLM pods), then `make agent-check`
with the first task "What is 7 times 8 plus 3?" (answer 59), then 10 seeds per variant: the agent loop run from the host
against the Gateway's ClusterIP (scratch script, not in the repo), config/real.yaml unless noted
Result:
- Infrastructure green on the first task: access-log lines `{"step":"1","expected-steps":"3","endpoint":"10.42.0.13:8000"}`
  and step 2 on the same pod; Redis hash `thesis:run:run-58ebd4b24aa6` with status done, step 2, 5 messages. The answer
  was 21, so the check failed.
- Config prompt, seeds 1-10: 0/10. 9 seeds called `multiply(7,3)` and answered 21; seed 5 called `multiply(7,8)` and
  answered 56 without the second operation.
- Prompt telling it to split the question into operations and use the previous result: 0/10. Both calls in one response
  (`multiply(7,8)` and `add(7,3)` in parallel, before 56 is known), answers like "56 and 10".
- `parallel_tool_calls: false` (vLLM v0.31.0 keeps only the first generated call, `tool_calls[:1]`), either prompt: 0/10.
  The model answers right after the first result; no run made a second call.
- "What is 7 times 8?" with the config prompt: 10/10, `multiply(7,8)` then "The result is 56.", 2 calls each.
Notes:
- The 0.6B cannot chain two dependent tool calls with these prompts: it merges the operations, sends them at once with
  the question's numbers, or stops after the first result. CLAUDE.md rule 8 stopped the prompt attempts after two.
- Decision (2026-10-27): the calculator task of make agent-check and make smoke (P1.5) is "What is 7 times 8?", answer 56;
  agent.expected_steps_default is 2 in every profile. It still proves a chain of calls sharing one context through every
  layer. Multi-step quality is measured by P1.6b on the 1.7B demo model.
- For the thesis: real-profile runs recorded on the 0.6B (P2.2) will be short, so long agent traces for the experiments
  come from the converted AgentProcessBench traces (P2.4), not from the 0.6B's own runs.

### 2026-10-27 · P1.2 · green
Command: `make down && make up` · `make gateway-check` · `kubectl top pods -A` · `kubectl top nodes`, one sequence
on a fresh cluster with the final files (16:21 UTC, after the review fixes below)
Result:
- `make up` exit 0: CRDs applied; the three charts pulled by digest (`agentgateway-crds@sha256:dd7f965d…`,
  `agentgateway@sha256:d3edf2b3…`, `llm-d-router-gateway@sha256:63a79a84…`); `agentgateway` (agentgateway-system),
  `inference-gateway` and `vllm-pool-epp` (default) Running next to both vLLM pods.
- `make gateway-check` OK, about a minute after the proxy rolled out (cold Gateway): 21 requests, 9 to
  vllm-5fff45f674-gcsrk and 12 to vllm-5fff45f674-ldld8. The header request's access-log line carries
  `"run-id":"p12-check","step":"1","expected-steps":"1"`, endpoint `10.42.0.13:8000` and `"duration":"95ms"`; no
  `parallel-group`, as the request sent none. `vllm-pool-epp logged 21 choices for 21 requests`.
- `kubectl top` (same run): agentgateway controller 3m / 63Mi, inference-gateway proxy 2m / 50Mi, vllm-pool-epp
  229m / 63Mi; gateway total 176Mi. vLLM pods 226m / 2737Mi and 517m / 2742Mi. Grafana 674Mi, Prometheus 430Mi.
  Node: 1337m CPU (8%), 8854Mi memory (89%).
- The run before the review fixes (16:01 UTC, also cold) passed the same way: 10/11, 66ms, gateway total 169Mi.
Notes:
- The EPP is the busiest pod outside vLLM at idle (177m and 229m CPU in the two runs): its `metrics-data-source` plugin scrapes every pod's `/metrics` on
  a short interval, and `--v=3` logging adds to it. Negligible at 2 pods; in the simulator experiments (P2.7+) the
  scrape cost grows with the pod count, so measure it there instead of assuming it stays small.
- Memory headroom: Grafana and Prometheus together (1.1Gi) use more than the whole gateway stack. If P1.3b
  (agent + Redis) runs short of RAM, they are the first place to look.
- Review fixes between the two runs (fresh-eyes review, 2026-10-27): the access log uses the D12 keys `run-id`, `step`,
  `expected-steps`, `parallel-group`; the check also matches `step` and `expected-steps`; its prompts are one fixed
  short prompt, below the EPP's 64-token prefix-cache block, so only the queue and KV-cache scorers decide; charts
  are installed by digest; comments in `down.sh`, `router-values.yaml` and `gateway_check.sh` corrected.
- The first `make gateway-check` of the day, ~90 s after the proxy rolled out, failed: 3 requests timed out at 60 s, later
  batches took 13 s and 30 s, the last ones 0.1-3 s. The EPP picked every pod in ~10 ms and vLLM showed
  `Running: 0 reqs` throughout, so the time was lost in the proxy between the pick and vLLM. In the same minutes the
  agentgateway controller lost its leader lease 3 times (`Failed to renew lease ... context deadline exceeded`,
  `leader election lost`), and the proxy logged xDS `Connection refused` while the controller restarted: the k3s
  API server stalled again (same family as P0.7 and P1.1). The warm re-run passed, and so did both cold runs above.
  Open: the stall is intermittent, so two cold passes don't rule it out; P1.5 runs right after `make up` and will
  show whether it needs a wait for a warm Gateway.
- The first check also had a bug: the EPP logs OpenTelemetry-style JSON (`body`, `timestamp`), not zap's
  `msg`/`ts`. Fixed in `gateway_check.sh`; the `zap-devel` flag added for it was removed.

### 2026-10-27 · P1.2 spike · done
Command: read the release pages and the tagged source (shallow clones) of gateway-api-inference-extension,
llm-d-router, kgateway, agentgateway and envoyproxy/gateway; `helm show` of the published charts; a ghcr.io manifest
lookup for the EPP image.
Result:
- Since GAIE v1.6.0 (2026-08-17) the full Endpoint Picker lives in `llm-d/llm-d-router`; GAIE keeps only the
  InferencePool API, a conformance-only lightweight EPP (`lwepp`) and the conformance tests.
- llm-d-router v0.11.0 (2026-09-27): built on GAIE v1.5.0. Chart `oci://ghcr.io/llm-d/charts/llm-d-router-gateway`
  v0.11.0 (chart digest `sha256:63a79a842974691be73d44918c7086bcc52d6fee546ff39113517a23c03eeab0`), image
  `ghcr.io/llm-d/llm-d-router-endpoint-picker:v0.11.0`. v1.0.0 (2026-10-16) is 11 days old and fails the
  two-week rule.
- Plugins: a rule is a Go `Scorer` (`Score(ctx, request, pods) map[Endpoint]float64`) registered with
  `plugin.Register(type, stability, factory)` and enabled in a YAML scheduling profile. A custom plugin needs a
  self-built EPP image (as P3.1 planned).
- llm-d-router already ships `sessionaffinity` and `headerlabelaffinity` scorers: related work for chapter 2,
  and P3.3 has to differ from them.
- kgateway removed InferencePool support in v2.3.0 (2026-05-15); only the 2.2 line (GAIE v1.1.0, last release
  2026-07-13) has it. Envoy Gateway v1.9.2 has InferencePool only in an example extension server.
- agentgateway v1.6.0 (2026-10-02): native InferencePool, built and conformance-tested against GAIE v1.6.2,
  `inferenceExtension.enabled` in its chart, controller requests 128Mi.
- The InferencePool v1 fields the router and agentgateway use (`selector`, `targetPorts`, `endpointPickerRef`)
  are the same in the GAIE v1.5.0 and v1.6.2 CRDs.
- Gateway API: v1.6.3 (2026-10-06) is the newest release at least two weeks old.
Notes:
- Decided with the user: llm-d-router v0.11.0 in gateway mode, agentgateway v1.6.0, GAIE CRDs v1.6.2, Gateway API
  CRDs v1.6.3 (standard channel). If the v0.11.0 EPP and agentgateway don't work together, the fallback is
  llm-d-router v1.0.0, made for GAIE v1.6.2, recorded as an exception to the two-week rule.
- RAM was not measured: it needs the install, so it moved into P1.2's done-when.
- PLAN.md's P1.2 row named Envoy Gateway or kgateway; neither supports InferencePool any more (brick wall in
  PLAN.md section 4).

### 2026-10-26 · P1.1 · green
Command: `make up` · `kubectl get pods -n monitoring` · `make service-check` · `make grafana`, dashboard `thesis-vllm`
Result:
- kube-prometheus-stack 92.3.0 installed by `make up` before the vLLM release; 4 pods Running in `monitoring`
  (grafana 3/3, operator, kube-state-metrics, prometheus 2/2).
- `make service-check` OK (12 / 10 requests per pod); the "vLLM pods" dashboard shows both pods in the queue,
  KV-cache and prefix-cache hit rate panels (user checked in the browser).
Notes:
- Operator and kube-state-metrics restarted once at 20:53:30 UTC, while both vLLM pods were loading the model:
  kube-state-metrics logged `Failed to contact API server for /livez`, failed its liveness probe and was
  restarted; the operator exited cleanly on SIGTERM. The k3s API server stopped answering for a moment under the
  model load. Not a failure of this task; watch for it in later `make up` runs (same family as the P0.7
  datastore slowness).

### 2026-10-26 · P1.0 · green
Command: `make down` · `systemctl is-active k3s; nvidia-smi` · `time make up` · `make service-check`
Result:
- `make down`: releases vllm, monitoring, nvidia-device-plugin uninstalled, both namespaces deleted, k3s stopped
  by `k3s-killall.sh`; `inactive`, `nvidia-smi` lists no process (335 MiB used by the desktop).
- `make up` from a stopped k3s: exit 0, **8 min 2 s** wall time. Device plugin back with
  `allocatable nvidia.com/gpu: 2`; model already in the cache (hf only checked 10 files); both vLLM pods
  `1/1 Running` after the rollout (4 min 29 s from install to both Ready).
- `make service-check` OK through the Service, 12 / 10 requests per pod.
Notes:
- The 8 min include the first pull of the monitoring images (P1.1, same run); the vLLM image and the model came
  from k3s's containerd and the HF cache, as `make down` keeps them.
- In k3s both pods became Ready after 4.5 min, slower than the 2-3 min in Docker (P0.3, P0.4): they load at the
  same time from one disk and one GPU.
- The second `make down` (idempotency) was not part of this run.

### 2026-10-26 · P0.7 · green · Gate 0 green
Command: `make k3s` · `make vllm-deploy PROFILE=real` · `kubectl get pods` · `make service-check`
Result:
- `make k3s`: device plugin with time-slicing, node reports `allocatable nvidia.com/gpu: 2`.
- `kubectl get pods`: `vllm-5fff45f674-5qvc7` and `vllm-5fff45f674-csj8f`, both `1/1 Running`, 0 restarts.
- `make service-check` through ClusterIP `10.43.129.213:8000`: chat answer and tool call
  `get_weather({"city": "Ohrid"})` OK; chat requests per pod **9 and 13** (2 from chat-check + 20 spread requests).
- Gate 0: two vLLM pods on the GPU answer through a Service (this entry), prefix caching visible (P0.5).
Notes:
- Getting the image into k3s, attempt 1 (`docker save | k3s ctr images import -`): after 23 min **k3s crashed**
  (`level=fatal msg="Transaction commit failed"`, then systemd restarted it). The 32 GB of image writes starved
  k3s's SQLite datastore on the same disk: 102 "Slow SQL" warnings during the import vs 13 in the two hours
  before; no journal gap long enough for a laptop sleep before the crash. Replaced (user decision) by
  `sudo k3s crictl pull`, k3s pulling the image itself; it was already complete when the deploy ran.
- First rollout: both pods in CrashLoopBackOff, `ValueError: VLLM_PORT 'tcp://10.43.129.213:8000' appears to be
  a URI`. Kubernetes injects `<SERVICE>_PORT` variables for every Service, and for the Service `vllm` that is
  `VLLM_PORT`, which vLLM reads as its own setting. Fixed with `enableServiceLinks: false` in the pod spec.
- `make vllm-deploy` waits with `kubectl rollout status` (prints each pod as it becomes Ready) instead of a silent
  `helm --wait`; the Deployment uses `Recreate`, since a rolling update's third pod could never get a GPU slot.
- Pods mount `~/.cache/huggingface` read-only with `HF_HUB_OFFLINE=1`; the model must be downloaded by
  `make vllm-run` first.
- `service_check.sh` calls the ClusterIP from the host (the host is the node) instead of `kubectl port-forward`,
  which tunnels to one pod (user decision). Readiness delay and the KV size come from `config/` (user decision).

### 2026-10-26 · P0.5 · green
Command: `make vllm-run PROFILE=real` · `make prefix-check`
Result:
- Metric names in vLLM 0.31.0: `vllm:prefix_cache_queries_total`, `vllm:prefix_cache_hits_total` (both in tokens,
  label `engine="0"`), plus `vllm:external_prefix_cache_{queries,hits}_total` (KV connector, 0 here).
- ~1980-token prompt sent twice: hits added by the first request **0**, by the second **1968** (all but the last
  partial 16-token block).
- **TTFT first 0.524 s, second 0.081 s** (6.5× lower). TTFT = total time of a `max_tokens: 1` request.
Notes:
- First run used 150 prompt lines (~3385 tokens, hits 3376, TTFT 0.758 s -> 0.089 s); the script's per-line
  estimate was wrong (22 tokens per line, not 14), so it now uses 90 lines for the card's ~2000 tokens.
- The run marker at the start of the prompt makes every run start uncached, so the check can be rerun.
- The check fails unless the second request adds more hits than the first, not just "hits went up": the first
  request could hit shared chat-template blocks.

### 2026-10-26 · P0.4 · green (attempt 2)
Command: `make vllm-pair` · `make concurrency-check ARGS="--ports 8001 8002 --concurrency 4 --minutes 10"`
Result:
- port 8001: 344 requests, **0 errors**, p50 6.35 s, p95 9.55 s; port 8002: 335 requests, **0 errors**, p50 6.38 s,
  p95 9.43 s (4 in flight per port, max_tokens 128).
- Peak GPU memory 3468 / 4096 MiB (whole GPU, 558 MiB of it the desktop). Peak RAM vllm-1 2.79 GiB, vllm-2 2.92 GiB:
  under the card's ~3 GB, so no `--swap-space` change.
- Both replicas: KV cache 0.47 GiB = 4384 tokens each; healthy after 114 s and 120 s.
Notes:
- Attempt 1 (KV cache sized by `gpu_memory_utilization` 0.42): replica 1 fine (0.62 GiB KV), replica 2 computed
  **-0.79 GiB** and exited. Under WSL vLLM sees only device-wide memory (both replicas log "Initial free memory
  3.22 GiB"), so replica 2 counted replica 1's memory as its own. Fix, suggested by vLLM's own log: a fixed KV
  size, `kv_cache_memory_bytes` in `config/` (480 MiB real/sim, 800 MiB demo) passed as `--kv-cache-memory`.
- With it set, `gpu_memory_utilization` no longer sizes anything; vLLM only checks at startup that this share of
  VRAM is free (`vllm/v1/worker/utils.py`, `request_memory`).
- Replicas start one after the other (`vllm-pair.sh`), so they never profile memory at the same time.
- `concurrency_check.py` uses only the standard library (user decision, no httpx); summary math unit-tested.

### 2026-10-26 · P0.3 · green (demo model changed)
Command: `make vllm-run PROFILE=real` · `make chat-check` · `make vllm-run PROFILE=demo` · `make chat-check`
Result:
- 0.6B: answer "Kubernetes is a system for automating the deployment, scaling, and management of containerized
  applications."; tool call `get_weather({"city": "Ohrid"})`. VRAM 2271 MiB whole GPU, RAM 3.42 GiB.
- **4B AWQ does not fit.** util 0.85: refused at startup (only 3.22 of 4.0 GiB free next to the desktop and the
  CUDA context). util 0.78: weights 2.5 GiB, KV 0.18 GiB, max context **1312 tokens** (4096 needs 0.56 GiB).
- The D8 fallback `Qwen/Qwen3-1.7B` is FP16, 4.06 GB of weights: cannot fit either. Demo model is now
  **Qwen/Qwen3-1.7B-GPTQ-Int8** (user decision): weights 1.92 GiB, KV 0.86 GiB = 8016 tokens at util 0.78,
  chat + tool call OK, VRAM 3213 MiB, RAM 3.85 GiB. After the P0.4 change (fixed 800 MiB KV): 7312 tokens, OK.
- Startup (0.6B, model cached): ~160 s to healthy: 37 s Python imports, 32 s config resolution (HF hub lookup),
  38 s engine process start, 19 s model load (weights 2.7 s), 12 s KV/profiling. 115 s with `HF_HUB_OFFLINE=1`.
  This is the cold start the simulator has to model (D4).
Notes:
- vLLM v0.31.0 (2026-10-05), the newest release at least two weeks old; v0.32.0 was 8 days old. Pinned by digest.
- `max_model_len` 8192 did not fit the 0.6B at util 0.42 (needs 0.88 GiB KV, 0.61 GiB available, max 5728):
  real and sim now use 4096 (user decision).
- Model revisions pinned in `config/` as `model.revision` (user decision), passed as `--revision` and
  `--tokenizer-revision` (without the second, the tokenizer and chat template come from `main`).
- Containers run as the calling user with `HF_HOME=/hf`, so files downloaded into `~/.cache/huggingface` are not
  owned by root. Read-only mount + `HF_HUB_OFFLINE=1` (as the P0.7 pods use it) also tested: chat-check OK.
- Manual step, once per machine: `hf auth login` with a read token (huggingface.co/settings/tokens). Optional:
  without it downloads work, only with lower rate limits. The token lives in `~/.cache/huggingface/token`,
  outside the repo.
- `chat_check.sh` takes a base URL instead of a port (user decision), so P0.7 reuses it against the Service.
- vLLM warnings on this GPU, harmless: pinned memory not available under WSL; FlashInfer top-k sampling needs more
  than 16 SMs, so vLLM falls back.

### 2026-10-26 · P0.6 · green (ladder step 1)
Command: `make k3s && make gpu-check`
Result:
- `make k3s`: k3s v1.36.5+k3s1 installed, nvidia runtime found in the k3s containerd config, RuntimeClass
  `nvidia` applied, device plugin chart 0.20.1 deployed, `node reports allocatable nvidia.com/gpu: 1`.
- `make gpu-check`: plugin variant (`nvidia.com/gpu: 1` limit), pod Succeeded after 6 s (image already pulled):
  `Compute 8.6 CUDA device: [NVIDIA GeForce RTX 3050 Laptop GPU]`, 16384 bodies, 10 iterations in 16.144 ms,
  **3325.434 single-precision GFLOP/s** (P0.2 in Docker: 3321.221, same within noise (one run each)).
Notes:
- **Ladder step 1 worked**: k3s + NVIDIA Container Toolkit + device plugin. The plugin detects WSL2 and reports
  one device `all` backed by `/dev/dxg`, so the node shows exactly one GPU. The no-plugin variant (step 3)
  was not needed and was not run. P0.7 needs 2 GPU slots for 2 pods: time-slicing on top of this, or step 3.
- Proof of step 1 is the allocatable `nvidia.com/gpu: 1`, not nbody alone: the image sets
  `NVIDIA_VISIBLE_DEVICES=all` itself, so with `runtimeClassName: nvidia` it would get the GPU without the plugin.
- The chart's default affinity needs a PCI/NFD node label that never appears under WSL2 (no PCI GPU), so the
  values set `affinity: null`; without it the plugin pod is never scheduled.
- k3s already ships an identical `RuntimeClass nvidia` (packaged addon); ours is applied server-side so the
  cluster does not silently depend on that addon.
- The card's `command: ["nbody", ...]` failed (`exec: "nbody": executable file not found in $PATH`,
  exit 128): in Kubernetes `command` replaces the ENTRYPOINT (`/cuda-samples/sample`, a symlink to
  `/cuda-samples/nbody`), while in P0.2's `docker run` the words after the image were only arguments to it.
  Fixed to `command: ["/cuda-samples/nbody", "-gpu", "-benchmark"]`.
- Departures from the card: (1) the kubeconfig mode is set as `write-kubeconfig-mode: "0644"` in
  `/etc/rancher/k3s/config.yaml` instead of the card's `--write-kubeconfig-mode 644` install flag, so changing
  it does not need a reinstall; (2) Traefik is disabled, which the card did not ask for (P1.2 brings its own
  gateway); ServiceLB kept for LoadBalancer Services.
- k3s pinned to the `stable` channel (v1.36.5), not the newest release (v1.37.1).
- The first pull of the nbody image into k3s's containerd took 1m13s (122 MB): k3s does not share Docker's
  image store.

### 2026-10-25 · P0.2 · green
Command: `make docker-gpu` (twice, `wsl.exe --shutdown` in between) · `docker run --rm --gpus all nvcr.io/nvidia/k8s/cuda-sample:nbody nbody -gpu -benchmark`
Result:
- nbody: `Compute 8.6 CUDA device: [NVIDIA GeForce RTX 3050 Laptop GPU]`, 16384 bodies, 10 iterations in 16.165 ms,
  **3321.221 single-precision GFLOP/s**.
- Image digest: `nvcr.io/nvidia/k8s/cuda-sample@sha256:59261e419d6d48a772aad5bb213f9f1588fcdb042b115ceb7166c89a51f03363`
  (the `nbody` tag is not pinned; the digest records what ran).
- Second `make docker-gpu`: no apt install, no group change, every package at its pin (docker-ce 29.9.2,
  containerd 2.4.2, buildx 0.38.1, Toolkit 1.20.1), runtimes `io.containerd.runc.v2 nvidia runc`.
  Docker was not restarted: started 23:32:28 at WSL boot, `daemon.json` rewritten at 23:37:12 with
  identical content.
- `command -v docker` -> `/usr/bin/docker`; the user is in group `docker` after the WSL restart.
Notes:
- Pins are the newest versions available on 2026-10-25 (user decision), not the two-week rule used for
  the dev tools. No `apt-mark hold` (user decision); rerunning the script moves packages back to their pins.
- Only Engine + buildx; compose and rootless-extras left out (Kubernetes, not Compose).
- Neither Docker's nor NVIDIA's install page lists its key fingerprint. The script pins the fingerprints
  of the keys served over HTTPS on 2026-10-25 (Docker 9DC8...CD88, NVIDIA C95B...ECB0) and stops if they change.
- systemd was already on (`/etc/wsl.conf`), so that step of the script did nothing here.
- Docker Desktop stays installed on Windows with autostart off; its `docker-desktop` distro shares the
  WSL2 VM's memory. The script warns if it is running.
- `wsl --shutdown` only exists on Windows; inside Ubuntu it is `wsl.exe --shutdown`. The script's
  messages say so after the first run hit this.
- `nvidia-ctk` rewrites `daemon.json` on every run and prints INFO lines, and gpg printed keybox messages
  from its temporary home: both made quiet after the second run (`--quiet`). Output-only change, not re-run.

### 2026-10-25 · P0.0 · green
Command: `bash infra/bootstrap.sh` (twice) · `make lint` · `make test`
Result:
- Second bootstrap run installed nothing, printed every version, exit 0: git 2.43.0, make 4.3, jq 1.7,
  yq 4.54.1, Python 3.12.3, uv 0.13.0, Node.js 24.21.0 (npm 11.19.0, bundled), Angular CLI 22.2.2,
  Go 1.27.2, golangci-lint 2.14.0, Helm 4.3.0, k9s 0.51.0, hf 2.2.0. Full list in `versions.md`.
- `make lint`: all hooks pass; golangci-lint, eslint and tsc skipped (no `gateway/` or `ui/` yet), exit 0.
- `make test`: 57 passed (schema tests: valid examples accepted, invalid rejected, one rule per case), exit 0.
Notes:
- Headers keep the `x-` prefix (`x-run-id`, `x-step`, `x-expected-steps`, `x-parallel-group`), as in the
  card. CLAUDE.md still says `run-id`, `step`, ...; it gets aligned in a separate commit.
- `x-step` and `x-expected-steps` are validated as digit strings (`^[1-9][0-9]*$`), not integers as the
  card says: HTTP header values are always strings on the wire. Readers parse them into integers.
- Header names are case-insensitive in HTTP (Go's `net/http` sends `X-Run-Id`), so readers lowercase
  them before validating; written into the schema description after review.
- `types-jsonschema` added beyond the card's tool list, approved: jsonschema ships no type information,
  so `mypy --strict` fails without it.
- `docs/task-cards/05-P0.3-vllm-single.md` is outside the card's files but in this commit: the
  trailing-whitespace hook strips one space from it, and without that `make lint` fails on a fresh clone.
- Fresh-eyes review done in a separate session. Fixed: case-insensitive header names (above) and a test
  docstring that claimed every example file is checked. Left as is: a test that only checks both example
  files exist (the accept/reject tests would fail anyway), and `pre-commit-hooks` pinned by tag `v6.0.0`,
  not by commit hash.
- Open for P1.3: agent calls are non-streaming (D6), so `ttft_ms` in the trace can't be measured by the
  client and has to come from vLLM or the gateway.

### 2026-10-25 · P0.0 prep · green
Command: `df -T ~/thesis` · `nvidia-smi` · `free -h` · `git ls-files --eol` · `ssh -T git@github.com` · `git ls-remote origin` · `curl -s -o /dev/null -w '%{http_code}' https://github.com/Dkostoski30/agent-aware-llm-routing`
Result:
- Repo at `~/thesis` on ext4 in `Ubuntu-24.04`. Line endings all LF, all files mode 100644.
- GPU still visible after the move: RTX 3050 Laptop, driver 621.01, 36 MiB / 4096 MiB used.
- `ssh -T`: "Hi Dkostoski30! You've successfully authenticated".
- `git ls-remote origin`: `refs/heads/master` = `2a781a7`, same as local. Anonymous HTTP returns 404, so the repo is private.
Notes:
- Repo created with `git clone /mnt/c/Users/kosto/Desktop/dipl/thesis ~/thesis`. A plain `cp -r`
  of the kit fails: git object directories are read-only, so `cp` recreates them without write
  permission before writing the objects into them.
- Remote is `git@github.com:Dkostoski30/agent-aware-llm-routing.git`. Auth is an ed25519 SSH key in
  `~/.ssh/id_ed25519`, added to GitHub by hand: one manual step per machine, kept out of the repo
  because it is a secret. No `gh` needed. The GitHub repo already exists, so P0.0 pushes to it
  instead of running `gh repo create`.
- Git identity set in the repo: `Daniel Kostoski <kostoskid66@gmail.com>`.
- Default WSL distro is now `Ubuntu-24.04` (corrects the P0.1 note below).
- `windows/.wslconfig` kept on purpose, although the P0.0 card says to copy the kit without
  `windows/`: it is the repo's only record of the locked memory/swap setting (rule 9).
- `.idea/` is tracked by the Initial commit; untracking it (`.gitignore` + `git rm -r --cached .idea`)
  is part of P0.0.
- `user__n_pass` (plaintext Linux login) exists only in the Windows copy, was never committed, and
  must stay out of the repo.

### 2026-10-24 · P0.1 · green
Command: `wsl -d Ubuntu-24.04 nvidia-smi` · `wsl --version` · `nvidia-smi` (Windows) · `free -h` and `ls -l /dev/dxg` inside WSL · `powercfg /q SCHEME_CURRENT SUB_SLEEP STANDBYIDLE`
Result:
- WSL2 `nvidia-smi`: `NVIDIA GeForce RTX 3050 Laptop GPU`, 127MiB / 4096MiB used, 0% util, no processes. Exit 0.
- Windows `nvidia-smi`: same GPU, driver 621.01, 127MiB used by desktop processes (NVIDIA Overlay, shell, IDE CEF) before anything of ours runs.
- WSL 3.0.3.0, kernel 6.18.54.1-microsoft-standard-WSL2, Ubuntu 24.04.5 LTS, `/dev/dxg` present.
- `.wslconfig` applied: 9.7Gi RAM, 8.0Gi swap.
- No `nvidia*` or `cuda*` package installed inside Ubuntu (as required: the WSL libraries come from the Windows driver).
- Windows power plan Performance, sleep on AC never. C: 140.5 GB free.
Notes:
- Two Ubuntu 24.04 distros exist: `Ubuntu` (24.04.1, user `danielko`) and `Ubuntu-24.04` (24.04.5, user `kosto`). The default distro is `Ubuntu`, so a bare `wsl` lands in the wrong one. All thesis work uses `Ubuntu-24.04`.
- Docker Desktop is installed on Windows (a `docker-desktop` WSL distro exists) and `docker` inside `Ubuntu-24.04` resolves to the Windows shim with WSL integration off. P0.2 has to decide between Docker Desktop integration and a native Docker Engine in the distro.
- Armoury Crate power mode / GPU mode are not machine-checkable; confirmed only by the Windows power plan being Performance.
