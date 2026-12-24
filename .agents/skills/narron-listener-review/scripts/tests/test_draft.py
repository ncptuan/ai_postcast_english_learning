import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import draft


def episode(tmp_path):
    folder = tmp_path / "working-space" / "episodes" / "scenario" / "A2-01" / "script"
    folder.mkdir(parents=True)
    path = folder / "A2-01.txt"
    path.write_text("Narron: [warmly] Hi.\nAda: [sad] The bus came at ten.\n", encoding="utf-8")
    return path


def run(capsys, *args):
    code = draft.main([str(a) for a in args])
    return code, capsys.readouterr().out


def test_cycle(tmp_path, capsys):
    path = episode(tmp_path)
    code, out = run(capsys, "start", path)
    assert code == 0 and "   2 Ada" in out and "   2 ten" in out
    assert run(capsys, "status", path)[1].strip() == "base"
    trial = tmp_path / "working-space/episodes/scenario/A2-01/reviews/draft/draft.txt"
    trial.write_text(trial.read_text().replace("ten", "nine"))
    assert "+    2 Ada: [sad] The bus came at nine." in run(capsys, "diff", path)[1]
    assert run(capsys, "since", path)[1].strip() == "no difference"
    path.write_text(trial.read_text())
    assert run(capsys, "status", path)[1].strip() == "draft"
    path.write_text("Narron: other\n")
    assert run(capsys, "status", path)[1].strip() == "other"


def test_missing(tmp_path, capsys):
    path = episode(tmp_path)
    assert run(capsys, "diff", path)[0] == 1
    assert run(capsys, "start", path.with_name("A2-99.txt"))[0] == 1
