"""The demo video (P6.5, docs/task-cards/88-P6.5-demo-video.md).

The demo as a person would give it, in a visible window, one take, for a recording, on the UI the
rehearsal drives (make demo-rehearsal, card 78), with the rehearsal's pieces. A pointer drawn on the
page glides to each control, rests, then presses it; every field is typed key by key at a varying
pace (the user, 2026-11-29: the first take "doesn't feel human"):
- practical: a new user registers; each chat of the file starts from New chat, its first message
  with its scenario's files picked through Attach; each answer is scrolled to, read, scored as the
  rehearsal scores it and left on screen for a pause; then the tour shows the rest of the app: the
  cluster panel and the chat list hidden and shown, a log out and a log in, and the first chat
  opened again from the list with its first answer's steps;
- infrastructure: Start, Kill at the take's own time, the killed pod gone from the panel and its
  replacement Ready, with the replay still running; the kill must be taken and no call lost so far.
A take fails at the first wrong answer, fault or stuck spinner, so a bad take says so. Its folder
(results/demo-video-*, ignored by git: footage, not evidence) has the screenshots, take.json and the
session's video.webm at the rehearsal's viewport, the recording.

Usage: demo_video.py VIDEO_YAML --part practical|infrastructure [--browser-host HOST]
"""

import argparse
import json
import random
import re
import secrets
import subprocess
import sys
import time
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from functools import partial
from pathlib import Path
from typing import Any, Protocol

import yaml
from demo_rehearsal import (
    ANSWER,
    EMAIL_DOMAIN,
    INFRASTRUCTURE,
    PARTS,
    PASSWORD_BYTES,
    POLL_SECONDS,
    PRACTICAL,
    VIEWPORT,
    BrowserPage,
    ChatPage,
    Cluster,
    KubectlCluster,
    PanelPage,
    Rehearsal,
    RehearsalError,
    Round,
    RoundFailed,
    Waiter,
    browser_endpoint,
    check_ready,
    check_ui,
    close_round,
    failure_screenshot,
    judge_turn,
    load_rehearsal,
    replaced,
    results_dir,
)
from load_generator.experiment import source_state
from playwright.sync_api import Browser, Locator, Playwright, sync_playwright
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Page as PlaywrightPage

REPO_ROOT = Path(__file__).resolve().parents[1]
# The video section's keys that must be over 0; typing_jitter is a share, from 0 up to 1.
POSITIVE_KEYS = (
    "typing_ms_per_key",
    "look_before_press_ms",
    "glide_ms",
    "pause_after_answer_seconds",
    "pause_after_press_seconds",
    "kill_after_seconds",
)
# The top bar's toggles the tour shows, each hidden and shown again (P3.13b, P3.13c).
TOGGLES = ("Cluster", "Chats")
# Pointer moves per glide: enough for a smooth line at the screen's refresh rate.
GLIDE_STEPS = 30
# A pointer for the video, drawn on every page the take opens: a headed browser driven by Playwright
# shows no cursor of its own. It follows the mouse events Playwright sends and shrinks on a press;
# it takes no clicks, and the page's own elements stay as they are.
POINTER_SCRIPT = """
window.addEventListener('DOMContentLoaded', () => {
  const dot = document.createElement('div');
  Object.assign(dot.style, {
    position: 'fixed', left: '-40px', top: '-40px', width: '18px', height: '18px',
    borderRadius: '50%', background: 'rgba(255,255,255,0.9)', border: '2px solid #0b0f10',
    boxShadow: '0 1px 4px rgba(0,0,0,0.5)', pointerEvents: 'none', zIndex: '2147483647',
    transform: 'translate(-50%, -50%)', transition: 'transform 80ms ease-out',
  });
  document.body.appendChild(dot);
  document.addEventListener('mousemove', (e) => {
    dot.style.left = e.clientX + 'px';
    dot.style.top = e.clientY + 'px';
  }, true);
  document.addEventListener('mousedown', () => {
    dot.style.transform = 'translate(-50%, -50%) scale(0.7)';
  }, true);
  document.addEventListener('mouseup', () => {
    dot.style.transform = 'translate(-50%, -50%)';
  }, true);
});
"""


@dataclass(frozen=True)
class Pace:
    # How long each key takes, and the share it varies by either way.
    typing_ms_per_key: int
    typing_jitter: float
    # A moment before the pointer moves to the next control, then its travel there.
    look_ms: int
    glide_ms: int
    # An answer left on screen before the next message.
    after_answer_seconds: float
    # After each press of the tour, before the next.
    after_press_seconds: float
    # The infrastructure take's Kill, from Start.
    kill_after_seconds: float


def load_pace(path: Path) -> Pace:
    """The file's video section; a pace that does not move forward raises RehearsalError."""
    video = yaml.safe_load(path.read_text())["video"]
    for key in POSITIVE_KEYS:
        if video[key] <= 0:
            raise RehearsalError(f"video.{key} must be over 0")
    if not 0 <= video["typing_jitter"] < 1:
        raise RehearsalError("video.typing_jitter must be from 0 up to 1")
    return Pace(
        typing_ms_per_key=video["typing_ms_per_key"],
        typing_jitter=video["typing_jitter"],
        look_ms=video["look_before_press_ms"],
        glide_ms=video["glide_ms"],
        after_answer_seconds=video["pause_after_answer_seconds"],
        after_press_seconds=video["pause_after_press_seconds"],
        kill_after_seconds=video["kill_after_seconds"],
    )


class TourPage(ChatPage, Protocol):
    """The chat and the presses the tour makes after it; each raises RoundFailed when the UI does
    not let it happen."""

    def log_out(self) -> None: ...

    def log_in(self, email: str, password: str) -> None: ...

    # Presses the top bar's toggle of that name.
    def toggle(self, name: str) -> None: ...

    # Opens the chat of that title from the chat list.
    def open_chat(self, title: str) -> None: ...

    # Shows the first saved answer's steps.
    def expand_steps(self) -> None: ...

    # Scrolls the index-th answer of the open chat into view.
    def show_answer(self, index: int) -> None: ...


def hold(waiter: Waiter, seconds: float, what: str) -> None:
    """A pause for the viewer that still reads the page at every poll, so a fault shown during it
    fails the take as in any other wait."""
    start = waiter.clock()
    waiter.until(
        lambda: True if waiter.clock() - start >= seconds else None, seconds, what, since=start
    )


def _shown(page: ChatPage, index: int) -> str | None:
    answers = page.answers()
    return answers[index] if len(answers) > index else None


def practical_take(
    page: TourPage, rehearsal: Rehearsal, pace: Pace, waiter: Waiter, email: str, password: str
) -> Round:
    """The practical take, stopping at its first failure."""
    practical = rehearsal.practical
    result = Round(PRACTICAL, 1)
    clock = waiter.clock
    try:
        page.register(email, password)
        hold(waiter, pace.after_press_seconds, "the chat list")
        for chat in practical.chats:
            page.new_chat()
            for t, turn in enumerate(chat.turns):
                name = turn.question.id
                page.send(turn.question.text, chat.files if t == 0 else [])
                sent = clock()
                shown = waiter.until(
                    partial(_shown, page, t), practical.run_timeout, f"the answer to {name}"
                )
                seconds = clock() - sent
                page.show_answer(t)
                chat_id = page.chat_id()
                if chat_id is None:
                    raise RoundFailed(f"{name}: the page is not on a chat")
                messages = page.fetch(f"/api/chats/{chat_id}")["messages"]
                run_id = [m for m in messages if m["role"] == "assistant"][t]["run_id"]
                run = page.fetch(f"/api/runs/{run_id}")
                waiter.settle(rehearsal.settle_seconds, f"the answer to {name}")
                page.screenshot(name)
                result.steps.append(
                    {"question": name, "run_id": run_id, "seconds": round(seconds, 1)}
                )
                failures = judge_turn(turn, chat.pick, run, shown, practical.tolerance)
                if failures:
                    result.failures.extend(failures)
                    failure_screenshot(page, result)
                    return result
                hold(waiter, pace.after_answer_seconds, f"the pause after {name}")
        for name in TOGGLES:
            for _ in range(2):
                page.toggle(name)
                hold(waiter, pace.after_press_seconds, f"the pause after {name}")
        page.log_out()
        hold(waiter, pace.after_press_seconds, "the login page")
        page.log_in(email, password)
        hold(waiter, pace.after_press_seconds, "the chat list after logging in")
        page.open_chat(practical.chats[0].turns[0].question.text)
        hold(waiter, pace.after_press_seconds, "the first chat")
        page.expand_steps()
        hold(waiter, pace.after_answer_seconds, "the first answer's steps")
        page.screenshot("end")
    except RoundFailed as failed:
        result.failures.append(str(failed))
        failure_screenshot(page, result)
    return result


def infrastructure_take(
    page: PanelPage,
    cluster: Cluster,
    rehearsal: Rehearsal,
    pace: Pace,
    waiter: Waiter,
    email: str,
    password: str,
) -> Round:
    """The infrastructure take, stopping at its first failure: Start, Kill at the take's time, the
    pod gone from the panel and its replacement Ready, the replay still running (the user,
    2026-11-29: a shorter take; the full replay's 20 of 20 stays the rehearsal's to prove)."""
    infra = rehearsal.infrastructure
    clock = waiter.clock
    result = Round(INFRASTRUCTURE, 1)
    try:
        waiter.until(
            lambda: True if len(cluster.ready_pods()) >= infra.replicas else None,
            infra.ready_timeout_seconds,
            f"{infra.replicas} vLLM pods Ready before the take",
        )
        page.register(email, password)
        hold(waiter, pace.after_press_seconds, "the cluster panel")
        demo = page.fetch("/api/demo")
        if not demo["enabled"] or demo["runner"] is None:
            caption = demo["runner_error"] or f"{infra.profile} has no demo buttons"
            raise RoundFailed(f"the demo buttons cannot be used: {caption}")
        before = (demo["runner"]["replay"] or {}).get("started_at")

        def new_replay() -> bool | None:
            replay = page.fetch("/api/demo")["runner"]["replay"] or {}
            return True if replay.get("started_at") not in (None, before) else None

        page.start(infra.pattern)
        started = clock()
        waiter.until(new_replay, rehearsal.settle_seconds, "the replay started")
        page.screenshot("started")
        hold(waiter, pace.kill_after_seconds - (clock() - started), "the time to kill")
        killed = page.kill()
        killed_at = clock()
        waiter.until(
            lambda: True if killed not in page.pods_shown() else None,
            infra.pod_gone_seconds,
            f"the panel without {killed}",
            since=killed_at,
        )
        page.screenshot("killed")
        waiter.until(
            lambda: True if replaced(cluster.ready_pods(), killed, infra.replicas) else None,
            infra.ready_timeout_seconds,
            f"{killed}'s replacement Ready",
            since=killed_at,
        )
        replaced_after = clock() - killed_at
        hold(waiter, pace.after_answer_seconds, "the panel with the replacement")
        runner = page.fetch("/api/demo")["runner"]
        last = runner["last_kill"]
        if last is None or last["pod"] != killed:
            result.failures.append(f"no kill of {killed} taken")
        lost = runner["replay"]["calls_failed"]
        if lost:
            result.failures.append(f"{lost} call{'s' if lost != 1 else ''} lost")
        page.screenshot("end")
        result.steps.append(
            {
                "pattern": infra.pattern,
                "killed": killed,
                "kill_at_s": round(killed_at - started, 1),
                "replaced_after_s": round(replaced_after, 1),
                "replay": runner["replay"],
            }
        )
    except RoundFailed as failed:
        result.failures.append(str(failed))
        failure_screenshot(page, result)
    return result


class BrowserTourPage(BrowserPage):
    """The rehearsal's page, used as a person would: the pointer glides to each control and rests
    before pressing it, and every field is typed key by key."""

    def __init__(self, page: PlaywrightPage, rehearsal: Rehearsal, out: Path, pace: Pace) -> None:
        super().__init__(page, rehearsal, out)
        self._pace = pace
        # Typing varies; the seed comes from the system, so takes differ as people do.
        self._random = random.Random()
        # Where the pointer is: Playwright's mouse starts at the top left.
        self._x, self._y = 0.0, 0.0

    def _glide(self, target: Locator) -> None:
        """A look for the control, then the pointer's eased travel to its middle."""
        target.scroll_into_view_if_needed()
        self._page.wait_for_timeout(self._pace.look_ms)
        box = target.bounding_box()
        if box is None:
            raise PlaywrightError(f"{target} is not on the page")
        x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        step_ms = self._pace.glide_ms / GLIDE_STEPS
        for n in range(1, GLIDE_STEPS + 1):
            share = n / GLIDE_STEPS
            eased = share * share * (3 - 2 * share)
            self._page.mouse.move(self._x + (x - self._x) * eased, self._y + (y - self._y) * eased)
            self._page.wait_for_timeout(step_ms)
        self._x, self._y = x, y

    def _press(self, target: Locator) -> None:
        self._glide(target)
        target.click()

    def _type(self, target: Locator, text: str) -> None:
        self._press(target)
        for key in text:
            jitter = self._random.uniform(-self._pace.typing_jitter, self._pace.typing_jitter)
            self._page.keyboard.type(key)
            self._page.wait_for_timeout(self._pace.typing_ms_per_key * (1 + jitter))

    def _form(self, email: str, password: str, button: str) -> None:
        self._type(self._page.get_by_label("Email"), email)
        self._type(self._page.get_by_label("Password"), password)
        self._press(self._page.get_by_role("button", name=button))
        self._page.wait_for_url(re.compile(r"/chats$"))

    def register(self, email: str, password: str) -> None:
        with self._step("register"):
            self._page.goto(f"{self._url}/register")
            self._form(email, password, "Register")

    def new_chat(self) -> None:
        with self._step("new chat"):
            self._press(self._page.get_by_role("button", name="New chat"))
            self._page.wait_for_url(re.compile(r"/chats$"))

    def send(self, text: str, files: Sequence[Path]) -> None:
        with self._step(f"send {text!r}"):
            if files:
                with self._page.expect_file_chooser() as chooser:
                    self._press(self._page.get_by_role("button", name="Attach files"))
                chooser.value.set_files(list(files))
                for path in files:
                    self._page.locator(".ag-tag", has_text=path.name).first.wait_for()
            self._type(self._page.get_by_label("Task"), text)
            self._press(self._page.get_by_role("button", name="Send"))

    def show_answer(self, index: int) -> None:
        with self._step("scroll to the answer"):
            self._page.locator(ANSWER).nth(index).evaluate(
                "(element) => element.scrollIntoView({behavior: 'smooth', block: 'center'})"
            )

    def log_out(self) -> None:
        with self._step("log out"):
            self._press(self._page.get_by_role("button", name="Log out"))
            self._page.wait_for_url(re.compile(r"/login$"))

    def log_in(self, email: str, password: str) -> None:
        with self._step("log in"):
            self._form(email, password, "Log in")

    def toggle(self, name: str) -> None:
        with self._step(f"toggle {name}"):
            self._press(self._page.get_by_role("button", name=name, exact=True))

    def open_chat(self, title: str) -> None:
        with self._step(f"open {title!r}"):
            self._press(self._page.get_by_role("link", name=title).first)
            self._page.wait_for_url(re.compile(r"/chats/\d+$"))

    def expand_steps(self) -> None:
        with self._step("show steps"):
            self._press(self._page.get_by_role("button", name="Show steps").first)

    def start(self, pattern: str) -> None:
        with self._step(f"start {pattern}"):
            self._press(self._page.get_by_role("radio", name=pattern, exact=True))
            self._press(self._page.get_by_role("button", name=re.compile(r"Start \d+ tasks")))

    def kill(self) -> str:
        with self._step("kill"):
            pod = self._page.get_by_label("Pod to kill").input_value()
            self._press(self._page.get_by_role("button", name="Kill pod"))
        return pod


def _browser(playwright: Playwright, rehearsal: Rehearsal, host: str | None) -> Browser:
    """Always headed: on this machine's screen, or on host's through Playwright's server."""
    if host is None:
        return playwright.chromium.launch(headless=False)
    endpoint, headers = browser_endpoint(host, rehearsal.browser_port, headed=True)
    try:
        return playwright.chromium.connect(endpoint, headers=headers)
    except PlaywrightError as error:
        raise RehearsalError(
            f"no browser at {endpoint} ({error.message.splitlines()[0]}): run "
            "windows/browser-server.ps1 on laptop 2"
        ) from error


def _write_json(path: Path, body: Mapping[str, Any]) -> None:
    path.write_text(json.dumps(body, indent=2) + "\n")


def take(rehearsal: Rehearsal, pace: Pace, part: str, host: str | None) -> bool:
    """One take of the part; whether it passed. A UI unfit for the part raises RehearsalError
    before anything is written."""
    started = datetime.now(UTC)
    out = results_dir(rehearsal, part, started)
    source = source_state(REPO_ROOT)
    with sync_playwright() as playwright:
        browser = _browser(playwright, rehearsal, host)
        context = browser.new_context(viewport=VIEWPORT)
        check_ui(BrowserPage(context.new_page(), rehearsal, out), rehearsal, part, host is not None)
        context.close()
        out.mkdir(parents=True)
        context = browser.new_context(
            viewport=VIEWPORT, record_video_dir=out, record_video_size=VIEWPORT
        )
        context.add_init_script(POINTER_SCRIPT)
        raw = context.new_page()
        page = BrowserTourPage(raw, rehearsal, out, pace)
        waiter = Waiter(page, time.monotonic, time.sleep, POLL_SECONDS)
        email = f"{part}-{secrets.token_hex(6)}@{EMAIL_DOMAIN}"
        password = secrets.token_hex(PASSWORD_BYTES)
        print(f"demo-video: {part} take as {email}", flush=True)
        if part == PRACTICAL:
            result = practical_take(page, rehearsal, pace, waiter, email, password)
        else:
            result = infrastructure_take(
                page, KubectlCluster(), rehearsal, pace, waiter, email, password
            )
        lost = close_round(context, raw.video, out)
        lost += close_round(browser, None, out, "the browser")
    _write_json(
        out / "take.json",
        {
            **result.record(),
            "started_at": started.isoformat(),
            "ended_at": datetime.now(UTC).isoformat(),
            "source": source,
            "unseen": page.unseen,
            "lost": lost,
        },
    )
    verdict = "passed" if result.passed else "FAILED: " + "; ".join(result.failures)
    print(f"demo-video: {part} take {verdict}; video and screenshots in {out}")
    return result.passed


def main() -> None:
    parser = argparse.ArgumentParser(description="The demo video (P6.5).")
    parser.add_argument("video", type=Path, help="e.g. experiments/demo-video.yaml")
    parser.add_argument("--part", choices=PARTS, required=True)
    parser.add_argument("--browser-host", help="the laptop running windows/browser-server.ps1")
    args = parser.parse_args()
    try:
        path = args.video.resolve()
        rehearsal = load_rehearsal(path)
        pace = load_pace(path)
        check_ready(rehearsal, args.part)
        passed = take(rehearsal, pace, args.part, args.browser_host)
    except (RehearsalError, subprocess.CalledProcessError) as error:
        sys.exit(f"demo-video: {error}")
    if not passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
