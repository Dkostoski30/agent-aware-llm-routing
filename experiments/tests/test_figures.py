"""Gate 5's make figures (docs/task-cards/83-gate-5-figures.md): which files the manifest names, how
each is judged against its committed copy, and that a build writes where it is asked. Rebuilding
all 28 is make figures itself."""

import re
from pathlib import Path
from typing import Any

import pytest
import yaml
from figures import (
    DIFFERS,
    MISSING,
    SAME,
    FiguresError,
    Stored,
    committed,
    judge,
    load_figures,
    rebuild,
    stored,
    summary_line,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
EXPERIMENTS = REPO_ROOT / "experiments"
RESULTS = EXPERIMENTS / "results"
GRAPHS = EXPERIMENTS / "graphs"
MANIFEST = EXPERIMENTS / "figures.yaml"
BUILDS = load_figures(MANIFEST)
OUTPUTS = [path for build in BUILDS for path in build.outputs]


def _write(tmp_path: Path, spec: dict[str, Any]) -> Path:
    path = tmp_path / "figures.yaml"
    path.write_text(yaml.safe_dump(spec))
    return path


def _outputs_of(spec: dict[str, Any], tmp_path: Path) -> list[Path]:
    return [path for build in load_figures(_write(tmp_path, spec)) for path in build.outputs]


def test_the_manifest_names_18_graphs_and_10_csvs() -> None:
    assert len(OUTPUTS) == len(set(OUTPUTS)) == 28
    assert sum(path.suffix == ".png" for path in OUTPUTS) == 18
    assert sum(path.suffix == ".csv" for path in OUTPUTS) == 10


def test_every_file_the_manifest_names_is_committed() -> None:
    assert [path for path in OUTPUTS if committed(path) is None] == []


def test_a_series_gives_each_files_graph_and_then_its_square(tmp_path: Path) -> None:
    outputs = _outputs_of({"series": ["experiments/series/p5-1b.yaml"]}, tmp_path)
    assert [path.relative_to(REPO_ROOT) for path in outputs] == [
        Path("experiments/graphs/p5-1b-a-512039c434a9.png"),
        Path("experiments/graphs/p5-1b-b-7a8cf978ba57.png"),
        Path("experiments/graphs/p5-1b-c-450d56b98774.png"),
        Path("experiments/graphs/p5-1b-d-c5b5b63e187d.png"),
        Path("experiments/results/p5-1b-square.csv"),
    ]


def test_an_autoscale_series_gives_its_autoscale_and_square_csvs(tmp_path: Path) -> None:
    outputs = _outputs_of({"series": ["experiments/series/p5-2-real.yaml"]}, tmp_path)
    assert outputs[-2:] == [RESULTS / "p5-2-real-autoscale.csv", RESULTS / "p5-2-real-square.csv"]
    assert [path.parent for path in outputs[:-2]] == [GRAPHS] * 4


def test_an_experiment_file_gives_its_graph(tmp_path: Path) -> None:
    outputs = _outputs_of({"experiments": ["experiments/p5-2-scale-down-sim.yaml"]}, tmp_path)
    assert outputs == [GRAPHS / "p5-2-scale-down-sim-d35e313af6e9.png"]


def test_a_failover_file_gives_its_seeds_summary(tmp_path: Path) -> None:
    outputs = _outputs_of({"failover": ["experiments/p5-3-failover.yaml"]}, tmp_path)
    assert outputs == [RESULTS / "p5-3-failover-4be74dd7b3f5-summary.csv"]


def test_p2_9s_table_comes_from_the_experiment_file_at_its_commit(tmp_path: Path) -> None:
    then = {"experiment": "experiments/validate-sim.yaml", "commit": "ba8ebf5"}
    now = {"experiment": "experiments/validate-sim.yaml"}
    outputs = _outputs_of({"validation": [then, now]}, tmp_path)
    assert outputs == [
        REPO_ROOT / "sim" / "validation-5593507542a4.csv",
        REPO_ROOT / "sim" / "validation-f27264e942ba.csv",
    ]


@pytest.mark.parametrize(
    ("spec", "message"),
    [
        ({"charts": []}, "unknown section charts"),
        ({"validation": [{"commit": "ba8ebf5"}]}, "a validation entry needs its experiment"),
        (
            {"validation": [{"experiment": "experiments/validate-sim.yaml", "seed": 6}]},
            "unknown key seed in a validation entry",
        ),
    ],
    ids=["unknown section", "validation without its file", "validation with a stray key"],
)
def test_a_broken_manifest_is_refused(tmp_path: Path, spec: dict[str, Any], message: str) -> None:
    with pytest.raises(FiguresError, match=re.escape(message)):
        load_figures(_write(tmp_path, spec))


def test_a_file_outside_head_is_none() -> None:
    assert committed(RESULTS / "no-such-file.csv") is None


def test_heads_own_bytes_are_heads_and_one_byte_more_is_not(tmp_path: Path) -> None:
    path = REPO_ROOT / "Makefile"
    head = committed(path)
    assert head is not None
    same, other = tmp_path / "same", tmp_path / "other"
    same.write_bytes(head.content)
    other.write_bytes(head.content + b"#")
    assert judge(head, stored(same, path)) == SAME
    assert judge(head, stored(other, path)) == DIFFERS


def test_a_build_with_heads_bytes_is_same_whatever_its_blob() -> None:
    assert judge(Stored(b"a\r\n", "crlf"), Stored(b"a\r\n", "lf")) == SAME


def test_a_build_with_heads_blob_is_same_whatever_its_line_ends() -> None:
    assert judge(Stored(b"a\n", "lf"), Stored(b"a\r\n", "lf")) == SAME


def test_a_build_with_other_bytes_and_another_blob_differs() -> None:
    assert judge(Stored(b"a\n", "lf"), Stored(b"b\n", "other")) == DIFFERS


def test_a_build_with_no_committed_copy_is_missing() -> None:
    assert judge(None, Stored(b"a\n", "lf")) == MISSING


def test_a_build_writes_its_files_where_rebuild_asks(tmp_path: Path) -> None:
    builds = load_figures(_write(tmp_path, {"failover": ["experiments/p5-3b-failover.yaml"]}))
    verdicts = rebuild(builds, tmp_path / "built")
    assert verdicts == [(RESULTS / "p5-3b-failover-2e206d51b141-summary.csv", SAME)]
    assert (
        tmp_path / "built" / "experiments/results/p5-3b-failover-2e206d51b141-summary.csv"
    ).is_file()


def test_the_summary_counts_the_same_out_of_all() -> None:
    verdicts = [(Path("a"), SAME), (Path("b"), DIFFERS), (Path("c"), SAME)]
    assert summary_line(verdicts) == "figures: 2 of 3 the same"
