"""P6.5's demo video (docs/task-cards/88-P6.5-demo-video.md): its file, its pace and the practical
take as it walks a fake UI with a clock of its own. The fakes are the rehearsal tests' in short,
since pytest imports each test file on its own; the browser layer is tested by a take of its own."""

import itertools
import re
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest
import yaml
from demo_rehearsal import RehearsalError, Round, RoundFailed, Turn, Waiter, load_rehearsal
from demo_video import Pace, infrastructure_take, load_pace, practical_take
from go_no_go import CONTAINS, FIXED_REPLY

EXPERIMENTS = Path(__file__).resolve().parents[1]
VIDEO_PATH = EXPERIMENTS / "demo-video.yaml"
VIDEO = load_rehearsal(VIDEO_PATH)
REHEARSAL_SPEC = yaml.safe_load((EXPERIMENTS / "demo-rehearsal.yaml").read_text())
VIDEO_SPEC = yaml.safe_load(VIDEO_PATH.read_text())
PACE = load_pace(VIDEO_PATH)


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.now += seconds


def _run(answer: str, pick: str, calls: Sequence[tuple[str, dict[str, Any]]]) -> dict[str, Any]:
    """A run as GET /runs/{id} answers it: step 1's pick, then one step per call."""
    steps: list[dict[str, Any]] = [{"content": pick, "tool_calls": []}]
    steps += [
        {"content": None, "tool_calls": [{"name": n, "arguments": a, "result": {"value": 1}}]}
        for n, a in calls
    ]
    return {"status": "done", "answer": answer, "steps": steps, "invalid_calls": 0}


class FakeChatPage:
    """The chat UI: each message's run answers answer_after seconds after it is sent."""

    def __init__(self, clock: Clock, runs: Sequence[dict[str, Any]], answer_after: float = 3):
        self.clock = clock
        self.runs = list(runs)
        self.answer_after = answer_after
        self.shown_faults: list[str] = []
        self.events: list[str] = []
        self.sent: list[tuple[str, list[str]]] = []
        self.chat: list[tuple[int, float]] = []
        self.chat_number = 0

    def faults(self) -> list[str]:
        return self.shown_faults

    def working(self) -> int:
        return 0

    def register(self, email: str, password: str) -> None:
        self.events.append("register")

    def new_chat(self) -> None:
        self.events.append("new chat")
        self.chat = []

    def send(self, text: str, files: Sequence[Path]) -> None:
        self.sent.append((text, [path.name for path in files]))
        if not self.chat:
            self.chat_number += 1
        self.chat.append((len(self.sent) - 1, self.clock.now))

    def answers(self) -> list[str]:
        return [
            self.runs[index]["answer"]
            for index, sent_at in self.chat
            if self.clock.now - sent_at >= self.answer_after
        ]

    def chat_id(self) -> str | None:
        return str(self.chat_number) if self.chat else None

    def fetch(self, path: str) -> Any:
        if path == f"/api/chats/{self.chat_number}":
            messages = []
            for index, _ in self.chat:
                messages += [
                    {"role": "user", "run_id": None},
                    {"role": "assistant", "run_id": f"run-{index}"},
                ]
            return {"messages": messages}
        match = re.fullmatch(r"/api/runs/run-(\d+)", path)
        assert match, path
        return self.runs[int(match.group(1))]

    def screenshot(self, name: str) -> None:
        self.events.append(f"screenshot {name}")


def _right(turn: Turn, pick: str) -> dict[str, Any]:
    """A run the suite scores right for the turn: its expected calls, and an answer with its number,
    its texts or its fixed reply."""
    expected = turn.question.expected
    if expected["kind"] == FIXED_REPLY:
        return _run(expected["reply"], pick=pick, calls=())
    calls = [(call["tool"], call.get("arguments", {})) for call in turn.question.expected_calls]
    if expected["kind"] == CONTAINS:
        return _run(" ".join(expected["texts"]), pick=pick, calls=calls)
    return _run(f"The answer is {turn.expected}.", pick=pick, calls=calls)


def _right_runs() -> list[dict[str, Any]]:
    return [_right(turn, chat.pick) for chat in VIDEO.practical.chats for turn in chat.turns]


class FakeTourPage(FakeChatPage):
    """The chat UI with the tour's other presses, each logged with the clock's time."""

    def _press(self, what: str) -> None:
        self.events.append(f"{what} at {self.clock.now:.0f}")

    def log_out(self) -> None:
        self._press("log out")

    def log_in(self, email: str, password: str) -> None:
        self._press("log in")

    def toggle(self, name: str) -> None:
        self._press(f"toggle {name}")

    def open_chat(self, title: str) -> None:
        self._press(f"open {title}")

    def expand_steps(self) -> None:
        self._press("show steps")

    def show_answer(self, index: int) -> None:
        self.events.append(f"scroll to answer {index + 1}")


def _take(page: FakeTourPage, clock: Clock, pace: Pace = PACE) -> Round:
    waiter = Waiter(page, clock, clock.sleep, 1.0)
    return practical_take(page, VIDEO, pace, waiter, "a@demo-rehearsal.invalid", "pw")


# The file


def test_the_video_file_shares_the_rehearsals_page_checks_and_infrastructure() -> None:
    for key in ("ui_url", "browser_port", "settle_seconds", "raw_errors", "infrastructure"):
        assert VIDEO_SPEC[key] == REHEARSAL_SPEC[key], key


def test_the_take_is_one_round_of_eight_messages_in_four_chats() -> None:
    assert VIDEO.rounds == 1
    assert [
        (chat.pick, [turn.question.id for turn in chat.turns]) for chat in VIDEO.practical.chats
    ] == [
        ("csv", ["group-total", "south-total-follow-up", "compare"]),
        ("contracts", ["termination-diff", "fees-diff"]),
        ("support", ["status-1043", "damaged-reply"]),
        ("out_of_scope", ["poem"]),
    ]


def test_the_pace_is_the_files() -> None:
    video = VIDEO_SPEC["video"]
    expected = Pace(
        typing_ms_per_key=video["typing_ms_per_key"],
        typing_jitter=video["typing_jitter"],
        look_ms=video["look_before_press_ms"],
        glide_ms=video["glide_ms"],
        after_answer_seconds=video["pause_after_answer_seconds"],
        after_press_seconds=video["pause_after_press_seconds"],
        kill_after_seconds=video["kill_after_seconds"],
    )
    assert expected == PACE


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("typing_ms_per_key", 0),
        ("look_before_press_ms", 0),
        ("glide_ms", 0),
        ("pause_after_answer_seconds", 0),
        ("pause_after_press_seconds", -1),
        ("kill_after_seconds", 0),
    ],
)
def test_a_pace_that_does_not_move_forward_is_refused(tmp_path: Path, key: str, value: int) -> None:
    spec = {**VIDEO_SPEC, "video": {**VIDEO_SPEC["video"], key: value}}
    path = tmp_path / "demo-video.yaml"
    path.write_text(yaml.safe_dump(spec))
    with pytest.raises(RehearsalError, match=re.escape(f"video.{key} must be over 0")):
        load_pace(path)


# The take


def test_a_take_that_goes_right_sends_every_message_in_order_and_passes() -> None:
    clock = Clock()
    page = FakeTourPage(clock, _right_runs())
    result = _take(page, clock)
    assert result.failures == []
    texts = [turn.question.text for chat in VIDEO.practical.chats for turn in chat.turns]
    assert [text for text, _ in page.sent] == texts
    assert [step["question"] for step in result.steps] == [
        turn.question.id for chat in VIDEO.practical.chats for turn in chat.turns
    ]


def test_each_chat_starts_from_new_chat_with_its_files_on_its_first_message_only() -> None:
    clock = Clock()
    page = FakeTourPage(clock, _right_runs())
    _take(page, clock)
    assert [event for event in page.events if event == "new chat"] == ["new chat"] * 4
    attached = [bool(files) for _, files in page.sent]
    assert attached == [True, False, False, True, False, True, False, False]


def test_it_pauses_after_each_answer_before_the_next_message() -> None:
    clock = Clock()
    page = FakeTourPage(clock, _right_runs(), answer_after=3)
    sent_at: list[float] = []
    send = page.send

    def timed(text: str, files: Any) -> None:
        sent_at.append(clock.now)
        send(text, files)

    page.send = timed  # type: ignore[method-assign]
    _take(page, clock)
    # Within a chat: the answer after 3 s, then the pause, before the next message is sent.
    assert sent_at[1] - sent_at[0] >= 3 + PACE.after_answer_seconds


def test_after_the_chats_it_tours_the_panel_list_login_and_first_chat() -> None:
    clock = Clock()
    page = FakeTourPage(clock, _right_runs())
    _take(page, clock)
    first = VIDEO.practical.chats[0].turns[0].question.text
    tour = [re.sub(r" at \d+$", "", event) for event in page.events if " at " in event]
    assert tour == [
        "toggle Cluster",
        "toggle Cluster",
        "toggle Chats",
        "toggle Chats",
        "log out",
        "log in",
        f"open {first}",
        "show steps",
    ]


def test_each_press_of_the_tour_is_followed_by_its_pause() -> None:
    clock = Clock()
    page = FakeTourPage(clock, _right_runs())
    _take(page, clock)
    times = [int(event.rsplit(" at ", 1)[1]) for event in page.events if " at " in event]
    gaps = [later - earlier for earlier, later in itertools.pairwise(times)]
    assert all(gap >= PACE.after_press_seconds for gap in gaps)


def test_it_scrolls_to_each_answer_once_it_is_shown() -> None:
    clock = Clock()
    page = FakeTourPage(clock, _right_runs())
    _take(page, clock)
    scrolls = [event for event in page.events if event.startswith("scroll to answer")]
    # Per chat: answers 1-3, 1-2, 1-2, 1.
    assert scrolls == [f"scroll to answer {n}" for n in (1, 2, 3, 1, 2, 1, 2, 1)]


@pytest.mark.parametrize("jitter", [-0.1, 1.0])
def test_a_typing_jitter_outside_0_to_1_is_refused(tmp_path: Path, jitter: float) -> None:
    spec = {**VIDEO_SPEC, "video": {**VIDEO_SPEC["video"], "typing_jitter": jitter}}
    path = tmp_path / "demo-video.yaml"
    path.write_text(yaml.safe_dump(spec))
    with pytest.raises(
        RehearsalError, match=re.escape("video.typing_jitter must be from 0 up to 1")
    ):
        load_pace(path)


def test_it_registers_first_and_photographs_each_answer_and_the_end() -> None:
    clock = Clock()
    page = FakeTourPage(clock, _right_runs())
    _take(page, clock)
    assert page.events[0] == "register"
    shots = [event for event in page.events if event.startswith("screenshot")]
    assert len(shots) == 9
    assert shots[-1] == "screenshot end"


def test_a_wrong_answer_ends_the_take_red_with_a_failure_screenshot() -> None:
    clock = Clock()
    runs = _right_runs()
    runs[2] = {**runs[2], "answer": "I could not compare them."}
    page = FakeTourPage(clock, runs)
    result = _take(page, clock)
    assert result.failures[0].startswith("compare: wrong answer")
    assert page.events[-1] == "screenshot failed"
    assert not any(event.startswith("log out") for event in page.events)


def test_a_fault_shown_during_a_pause_ends_the_take() -> None:
    clock = Clock()
    page = FakeTourPage(clock, _right_runs())

    def fault_later(seconds: float) -> None:
        clock.sleep(seconds)
        if clock.now > 5:
            page.shown_faults = ["1 alert shown"]

    waiter = Waiter(page, clock, fault_later, 1.0)
    result = practical_take(page, VIDEO, PACE, waiter, "a@demo-rehearsal.invalid", "pw")
    assert result.failures == ["the page shows: 1 alert shown"]


def test_a_take_whose_page_is_gone_still_ends_red() -> None:
    clock = Clock()

    class GonePage(FakeTourPage):
        def log_out(self) -> None:
            raise RoundFailed("log out: Target page, context or browser has been closed")

        def screenshot(self, name: str) -> None:
            if name == "failed":
                raise RoundFailed(
                    "screenshot failed: Target page, context or browser has been closed"
                )
            super().screenshot(name)

    result = _take(GonePage(clock, _right_runs()), clock)
    assert result.failures == [
        "log out: Target page, context or browser has been closed",
        "no failure screenshot: screenshot failed: Target page, context or browser has been closed",
    ]


# The infrastructure take


class FakeCluster:
    def __init__(self, clock: Clock, pods: list[str]) -> None:
        self.clock = clock
        self.pods = pods
        self.changes: list[tuple[float, list[str]]] = []

    def ready_pods(self) -> list[str]:
        for at, pods in list(self.changes):
            if self.clock.now >= at:
                self.pods = pods
                self.changes.remove((at, pods))
        return list(self.pods)


class FakePanel:
    """The panel: Start begins a replay; Kill takes the first pod, which the cluster replaces
    replace_seconds later; the panel lists the killed pod panel_lag seconds longer."""

    def __init__(
        self,
        clock: Clock,
        cluster: FakeCluster,
        replace_seconds: float = 150,
        panel_lag: float = 1,
        lost: int = 0,
        kill_taken: bool = True,
    ) -> None:
        self.clock = clock
        self.cluster = cluster
        self.replace_seconds = replace_seconds
        self.panel_lag = panel_lag
        self.lost = lost
        self.kill_taken = kill_taken
        self.shown_faults: list[str] = []
        self.events: list[str] = []
        self.started: float | None = None
        self.killed: tuple[str, float] | None = None

    def faults(self) -> list[str]:
        return self.shown_faults

    def working(self) -> int:
        return 0

    def register(self, email: str, password: str) -> None:
        self.events.append("register")

    def fetch(self, path: str) -> Any:
        assert path == "/api/demo"
        replay = None
        if self.started is not None:
            replay = {
                "started_at": f"t{self.started}",
                "state": "running",
                "runs_total": 20,
                "runs_finished": 3,
                "calls_failed": self.lost,
            }
        last = None
        if self.killed is not None and self.kill_taken:
            last = {"pod": self.killed[0], "at": "x"}
        return {
            "enabled": True,
            "runner": {"replay": replay, "last_kill": last},
            "runner_error": None,
        }

    def start(self, pattern: str) -> None:
        self.events.append(f"start {pattern} at {self.clock.now:.0f}")
        self.started = self.clock.now

    def kill(self) -> str:
        pod = self.cluster.ready_pods()[0]
        self.events.append(f"kill {pod} at {self.clock.now:.0f}")
        self.killed = (pod, self.clock.now)
        rest = [name for name in self.cluster.pods if name != pod]
        self.cluster.pods = rest
        self.cluster.changes.append((self.clock.now + self.replace_seconds, [*rest, "vllm-new"]))
        return pod

    def pods_shown(self) -> list[str]:
        if self.killed is not None and self.clock.now - self.killed[1] < self.panel_lag:
            return [self.killed[0], *self.cluster.pods]
        return list(self.cluster.pods)

    def screenshot(self, name: str) -> None:
        self.events.append(f"screenshot {name}")


def _infra_take(panel: FakePanel, cluster: FakeCluster, clock: Clock) -> Round:
    waiter = Waiter(panel, clock, clock.sleep, 1.0)
    return infrastructure_take(
        panel, cluster, VIDEO, PACE, waiter, "a@demo-rehearsal.invalid", "pw"
    )


def _at(events: list[str], prefix: str) -> float:
    return float(next(e for e in events if e.startswith(prefix)).rsplit(" at ", 1)[1])


def test_an_infrastructure_take_kills_at_its_own_time_and_ends_at_the_replacement() -> None:
    clock = Clock()
    cluster = FakeCluster(clock, ["vllm-a", "vllm-b"])
    panel = FakePanel(clock, cluster, replace_seconds=150)
    result = _infra_take(panel, cluster, clock)
    assert result.failures == []
    started, killed = _at(panel.events, "start"), _at(panel.events, "kill")
    assert killed - started == pytest.approx(PACE.kill_after_seconds, abs=1)
    # It ends at the replacement Ready plus its pause, the replay still running.
    assert clock.now <= killed + 150 + PACE.after_answer_seconds + 2
    assert panel.events[-1] == "screenshot end"


def test_an_infrastructure_take_with_a_call_lost_fails() -> None:
    clock = Clock()
    cluster = FakeCluster(clock, ["vllm-a", "vllm-b"])
    result = _infra_take(FakePanel(clock, cluster, lost=1), cluster, clock)
    assert result.failures == ["1 call lost"]


def test_an_infrastructure_take_whose_kill_was_not_taken_fails() -> None:
    clock = Clock()
    cluster = FakeCluster(clock, ["vllm-a", "vllm-b"])
    result = _infra_take(FakePanel(clock, cluster, kill_taken=False), cluster, clock)
    assert result.failures == ["no kill of vllm-a taken"]


def test_an_infrastructure_take_whose_panel_keeps_the_killed_pod_fails() -> None:
    clock = Clock()
    cluster = FakeCluster(clock, ["vllm-a", "vllm-b"])
    result = _infra_take(FakePanel(clock, cluster, panel_lag=60), cluster, clock)
    gone = VIDEO.infrastructure.pod_gone_seconds
    assert result.failures == [f"the panel without vllm-a not shown after {gone:.0f} s"]


def test_an_infrastructure_take_whose_replacement_never_comes_fails() -> None:
    clock = Clock()
    cluster = FakeCluster(clock, ["vllm-a", "vllm-b"])
    result = _infra_take(FakePanel(clock, cluster, replace_seconds=100_000), cluster, clock)
    ready = VIDEO.infrastructure.ready_timeout_seconds
    assert result.failures == [f"vllm-a's replacement Ready not shown after {ready:.0f} s"]
