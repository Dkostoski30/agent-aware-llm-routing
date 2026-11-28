"""Gate 5 (docs/task-cards/83-gate-5-figures.md): every CSV and graph the thesis uses, built again
from the results committed in the repo, with no cluster, and compared byte for byte with the copy in
HEAD, as git would store it.

The manifest names the inputs; the tools' own rules name what they write:
- series: each file's graph as make experiment draws it, then the square's CSV, or with an
  autoscale section the autoscale and square CSVs (make square-compare, make autoscale-square);
- experiments: a single file's graph;
- failover: the summary of the file's seeds from their .meta.json (make failover-check);
- validation: the simulator's validation table from the experiment's CSV (P2.9), from the
  experiment file as it was at commit when one is given.
Each file is built into a temporary folder, never in place, and is same, DIFFERS or MISSING (not in
HEAD). A built file is the same when its bytes are HEAD's, or when the blob git add would store for
it at its path is HEAD's (git hash-object --path, the repo's line-ending rule applied: the csv
module writes \r\n, which core.autocrlf=input commits as \n). Both, because a file committed with
\r\n before that rule (P2.9's table, 2026-11-07) stays so in git, which hash-object does not know.
A file that differs is reported, not fixed.

Usage: figures.py MANIFEST_YAML
"""

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from load_generator import autoscale_square, square_compare
from load_generator.experiment import file_outputs
from load_generator.failover import load_failover_seeds, write_summary
from load_generator.graph import render
from load_generator.record import REPO_ROOT
from load_generator.results import read_csv
from load_generator.validation import load_validation, table, table_path, write_table

SAME = "same"
DIFFERS = "DIFFERS"
MISSING = "MISSING"
SECTIONS = ("series", "experiments", "failover", "validation")
VALIDATION_KEYS = {"experiment", "commit"}
RESULTS = REPO_ROOT / "experiments" / "results"
# experiment_hash's length: the first 12 hex digits of the file's sha256.
HASH_DIGITS = 12


class FiguresError(Exception):
    """The manifest cannot be built from; nothing was built."""


@dataclass(frozen=True)
class Build:
    """One tool's call: the files it writes, where they are committed, and the call, which takes
    the paths to write them to in the same order."""

    outputs: list[Path]
    make: Callable[[list[Path]], None]


def _graph(csv: Path, graph: Path) -> Build:
    return Build([graph], lambda out: render(csv, out[0]))


def _series(path: Path) -> list[Build]:
    series = square_compare.load_series(path)
    builds = [
        _graph(file_outputs(file, REPO_ROOT).csv, file_outputs(file, REPO_ROOT).graph)
        for file in series.files
    ]
    csvs, square_out = square_compare.series_results(series)
    autoscaled = autoscale_square.load_autoscale_series(path)
    if autoscaled is None:
        builds.append(Build([square_out], lambda out: _square(csvs, series.reference, out[0])))
        return builds
    # Beside the square's CSV, as autoscale_square.print_comparison names it.
    autoscale_out = square_out.with_name(f"{series.name}-autoscale.csv")
    builds.append(
        Build(
            [autoscale_out, square_out],
            lambda out: _autoscale(csvs, series.reference, autoscaled.idle_judged, out),
        )
    )
    return builds


def _square(csvs: Sequence[Path], reference: str, out: Path) -> None:
    square_compare.compare(csvs, reference, out)


def _autoscale(
    csvs: Sequence[Path], reference: str, idle_judged: bool, out: Sequence[Path]
) -> None:
    autoscale_square.compare(csvs, reference, idle_judged, out[0], out[1])


def _experiment(path: Path) -> Build:
    outputs = file_outputs(path, REPO_ROOT)
    return _graph(outputs.csv, outputs.graph)


def _failover(path: Path) -> Build:
    seeds = load_failover_seeds(path)
    metas = [json.loads((RESULTS / f"{seed.stem}.meta.json").read_text()) for seed in seeds]
    first = seeds[0]
    # As make failover-check names it once every seed has run.
    summary = RESULTS / f"{first.name}-{first.hash}-summary.csv"
    return Build([summary], lambda out: write_summary(out[0], metas))


def _git_show(commit: str, path: Path) -> bytes:
    shown = subprocess.run(
        ["git", "show", f"{commit}:{path.relative_to(REPO_ROOT)}"],
        cwd=REPO_ROOT,
        capture_output=True,
        check=True,
    )
    return shown.stdout


def _validation(entry: Mapping[str, Any]) -> Build:
    stray = set(entry) - VALIDATION_KEYS
    if stray:
        raise FiguresError(f"unknown key {', '.join(sorted(stray))} in a validation entry")
    if "experiment" not in entry:
        raise FiguresError("a validation entry needs its experiment")
    path = REPO_ROOT / entry["experiment"]
    text = _git_show(entry["commit"], path) if "commit" in entry else path.read_bytes()
    # As experiment_hash stamps the file, for the bytes it had then.
    digest = hashlib.sha256(text).hexdigest()[:HASH_DIGITS]
    csv = RESULTS / f"{path.stem}-{digest}.csv"
    spec = yaml.safe_load(text)

    def make(out: list[Path]) -> None:
        validation = load_validation(
            spec["validation"], [variant["name"] for variant in spec["variants"]]
        )
        write_table(out[0], table(read_csv(csv), validation))

    return Build([table_path(REPO_ROOT, digest)], make)


def load_figures(path: Path) -> list[Build]:
    """Every build the manifest names, in its order; a broken manifest raises FiguresError."""
    spec = yaml.safe_load(path.read_text())
    unknown = set(spec) - set(SECTIONS)
    if unknown:
        raise FiguresError(f"unknown section {', '.join(sorted(unknown))}")
    builds: list[Build] = []
    for name in spec.get("series", []):
        builds += _series(REPO_ROOT / name)
    builds += [_experiment(REPO_ROOT / name) for name in spec.get("experiments", [])]
    builds += [_failover(REPO_ROOT / name) for name in spec.get("failover", [])]
    builds += [_validation(entry) for entry in spec.get("validation", [])]
    return builds


def _git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args], cwd=REPO_ROOT, capture_output=True, text=True, check=False
    )


@dataclass(frozen=True)
class Stored:
    """A file's bytes and its git blob."""

    content: bytes
    blob: str


def committed(path: Path) -> Stored | None:
    """The file as HEAD has it; None when HEAD has no such file."""
    name = f"HEAD:{path.relative_to(REPO_ROOT)}"
    blob = _git("rev-parse", "--verify", "--quiet", name)
    if blob.returncode != 0:
        return None
    content = subprocess.run(
        ["git", "cat-file", "blob", name], cwd=REPO_ROOT, capture_output=True, check=True
    ).stdout
    return Stored(content, blob.stdout.strip())


def stored(built: Path, path: Path) -> Stored:
    """built's bytes, and the blob git add would store for them at path, its line-ending rule
    applied."""
    hashed = _git("hash-object", f"--path={path.relative_to(REPO_ROOT)}", str(built))
    if hashed.returncode != 0:
        raise FiguresError(f"git hash-object {built}: {hashed.stderr.strip()}")
    return Stored(built.read_bytes(), hashed.stdout.strip())


def judge(head: Stored | None, built: Stored) -> str:
    if head is None:
        return MISSING
    if head.content == built.content or head.blob == built.blob:
        return SAME
    return DIFFERS


def rebuild(builds: Sequence[Build], into: Path) -> list[tuple[Path, str]]:
    """Each build's files written under into at their paths in the repo, each judged against
    HEAD's copy."""
    verdicts = []
    for build in builds:
        built = [into / path.relative_to(REPO_ROOT) for path in build.outputs]
        for path in built:
            path.parent.mkdir(parents=True, exist_ok=True)
        build.make(built)
        for path, written in zip(build.outputs, built, strict=True):
            verdicts.append((path, judge(committed(path), stored(written, path))))
    return verdicts


def summary_line(verdicts: Sequence[tuple[Path, str]]) -> str:
    same = sum(verdict == SAME for _, verdict in verdicts)
    return f"figures: {same} of {len(verdicts)} the same"


def main() -> None:
    parser = argparse.ArgumentParser(description="Gate 5: the thesis's CSVs and graphs again.")
    parser.add_argument("manifest", type=Path, help="e.g. experiments/figures.yaml")
    args = parser.parse_args()
    try:
        builds = load_figures(args.manifest.resolve())
    except FiguresError as error:
        sys.exit(f"figures: {error}")
    with tempfile.TemporaryDirectory() as into:
        verdicts = rebuild(builds, Path(into))
    for path, verdict in verdicts:
        print(f"{verdict:<8} {path.relative_to(REPO_ROOT)}")
    print(summary_line(verdicts))
    if any(verdict != SAME for _, verdict in verdicts):
        sys.exit(1)


if __name__ == "__main__":
    main()
