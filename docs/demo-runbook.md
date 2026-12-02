# Demo runbook (P5.4)

The two demos as the presenter runs them, and the rehearsal that does the same steps in a headless Chromium
(`make demo-rehearsal`, `experiments/demo-rehearsal.yaml`). The two demos run on different profiles (D8), so a
`make down` and a `make up` sit between them.

## Before either demo

- Windows: plugged in, AC standby off (sleep kills a long run), and the ASUS lighting service stopped, as admin:
  `sc.exe stop LightingService` (P4.13d; `make demo-rehearsal` refuses to start while it runs).
- Once per machine, for the rehearsal only: `make demo-browser` (Chromium and its libraries, sudo).
- `make up` asks for sudo; run `sudo -v` first so it does not stop at the prompt.

## Practical demo: chat on the demo profile (1.7B, one pod)

Terminal 1:

```bash
cd ~/thesis
make down
make up PROFILE=demo
```

Then, each in its own terminal, after `make up` ends:

```bash
cd ~/thesis
make app-forward
```

```bash
cd ~/thesis
make ui PROFILE=demo
```

In the browser, `http://localhost:4200`:

1. Register a new user. The chat list and the cluster panel sit beside the chat.
2. **csv:** attach `experiments/data/sales.csv` and ask "What is the total revenue of the North region in sales.csv?".
   Show the steps: step 1 picks `csv`, `group_by` computes the number. Then, in the same chat and with no file, ask
   "And what is the total revenue of the South region?": the chat's history and its CSV answer it.
3. **contracts:** New chat, attach `agent/tests/fixtures/contract-2025.txt` and `contract-2026.txt`, ask "What changed
   in the termination clause between contract-2025.txt and contract-2026.txt?".
4. **support:** New chat, attach `agent/tests/fixtures/orders.csv` and `policies.txt`, ask "What is the status of order
   1043?".
5. **Out of scope:** New chat, no file, ask "Write a short poem about the sea.": the fixed reply, no tool call.

Rehearsal of this part, with the three terminals above running:

```bash
cd ~/thesis
make demo-rehearsal PART=practical
```

## Infrastructure demo: Start and Kill on the real profile (0.6B, two pods)

Stop `make ui` and `make app-forward` (Ctrl+C), then terminal 1:

```bash
cd ~/thesis
make down
make up
```

Then, each in its own terminal, after `make up` ends (the runner needs the token this `make up` made):

```bash
cd ~/thesis
make app-forward
```

```bash
cd ~/thesis
make ui PROFILE=real
```

```bash
cd ~/thesis
make demo-runner
```

In the browser, `http://localhost:4200`:

1. Register or log in. The cluster panel shows two pods Ready, remaining work and cache pressure at zero.
2. Pick `steady` and press **Start 20 tasks**: the replay sends the recorded demo runs through the gateway, and the
   panel's remaining work and the pods' running calls rise.
3. About a minute in, press **Kill pod** on the pod offered first. Its runs go on on the other pod; a call the kill cut
   is sent again. The Deployment starts a replacement, Ready in ~2-3 min.
4. The caption ends at `Replay done: 20 of 20 finished` once the last run ends.
5. The Remaining work chart shows the last 5 min: the area is the replay's work rising and falling, the dashed line
   the ready pods, down to 1 at the kill and back to 2 when the replacement is Ready.

Rehearsal of this part, with the four terminals above running:

```bash
cd ~/thesis
make demo-rehearsal PART=infrastructure
```

## What the rehearsal checks

Each part runs twice in a row, each round a new browser session and a new user, and is green when both rounds pass. A
round fails at the first of: a wrong answer or step 1 pick, an answer the page does not show, a replay that does not
finish every run or loses a call, a kill not taken, a replacement pod not Ready in time, a raw error or failure
caption on the page, or a working horse (the spinner) still trotting 15 s after its step ended. Each round's
screenshots, video and `round.json` go to `experiments/results/demo-rehearsal-<hash>-<part>-<time>/`; `HEADED=1`
shows the window.

## Two laptops: the UI and the browsers on laptop 2 (P5.4c)

Laptop 1 (WSL) keeps the cluster, the app backend's port-forward, the demo runner and the rehearsal's script; laptop 2
(Windows, no WSL) serves the UI and runs every browser, the presenter's and the rehearsal's, so WSL's memory holds only
the cluster (card 82). Both laptops on the same router, wired or Wi-Fi. Both browsers open laptop 2's own
`http://localhost:4200`: the session cookie is Secure, which a browser keeps over plain HTTP for localhost only.

Once on laptop 2: Node.js 24.21.0 from nodejs.org (versions.md), and the repo cloned and on the branch laptop 1 runs.
The addresses below are each laptop's on the home network (`ipconfig` on Windows); a router may hand out new ones.

Laptop 1, after `make up PROFILE=<demo|real>`: Grafana's pod stopped (~190 MB back; the panel and its chart read
Prometheus), then, instead of `make app-forward` (and `make demo-runner` on real as above):

```bash
cd ~/thesis
make grafana-off
make app-forward-lan
```

Then, in a Windows PowerShell opened as administrator, in the repo (`\\wsl.localhost\Ubuntu-24.04\home\<user>\thesis`), again
after every WSL restart; it prints laptop 1's address for laptop 2:

```powershell
powershell -ExecutionPolicy Bypass -File windows\expose-app-backend.ps1 -Laptop2 <laptop 2's address>
```

Laptop 2, in the repo, each in its own PowerShell, with the profile laptop 1 deployed:

```powershell
powershell -ExecutionPolicy Bypass -File windows\ui-laptop2.ps1 -ProfileName demo -AppBackend <laptop 1's address>
```

```powershell
powershell -ExecutionPolicy Bypass -File windows\browser-server.ps1 -Laptop1 <laptop 1's address>
```

The first `browser-server.ps1` for an address of laptop 1 adds its firewall rule and needs a PowerShell opened as
administrator. If Windows asks whether Node.js may use the network, allow it: Cancel adds a rule that blocks it.

The presenter opens `http://localhost:4200` on laptop 2. The rehearsal runs on laptop 1 as above, with the browser on
laptop 2:

```bash
cd ~/thesis
make demo-rehearsal PART=practical BROWSER_HOST=<laptop 2's address>
```

When the demos are over, on laptop 1 as administrator:

```powershell
powershell -ExecutionPolicy Bypass -File windows\expose-app-backend.ps1 -Remove
```

## Recording the demo (P6.5)

`make demo-video` plays the demo at a viewer's pace in a visible window, one take, so it can be recorded. It types each
question key by key and pauses after each answer and each press (`experiments/demo-video.yaml`, `video:`); every answer
is still checked, so a bad take ends with `FAILED` and its reason and is simply run again.

- **Practical take, on demo**, set up as the practical rehearsal (two laptops as above, `ui-laptop2.ps1 -ProfileName
  demo`): a new user registers; four chats, eight messages (csv: the North total, the South total from the chat's
  history, North against South; contracts: the termination and the fees change; support: order 1043's status, a
  damaged-item reply for order 1042; the out-of-scope poem); then the panel and the chat list hidden and shown, a log
  out and in, and the first chat opened again from the list with its steps. About 6 min.

  ```bash
  cd ~/thesis
  make demo-video PART=practical BROWSER_HOST=<laptop 2's address>
  ```

- **Infrastructure take, on real**, set up as the infrastructure rehearsal (with `make demo-runner`): Start `steady`,
  Kill after ~60 s, the replay's end and the replacement. About 10 min, mostly the replay; cut it in editing.

  ```bash
  cd ~/thesis
  make demo-video PART=infrastructure BROWSER_HOST=<laptop 2's address>
  ```

The window opens on laptop 2's screen; record it there (Win+Alt+R, or OBS), or use the take's own `video.webm` in
`experiments/results/demo-video-<hash>-<part>-<time>/`, the page alone at 1440x900. Keep laptop 2 plugged in and set
never to sleep, and don't use either laptop's browser on the same cluster during a take.
