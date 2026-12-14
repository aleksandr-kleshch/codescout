from pytest import CaptureFixture

from codescout.cli import main


def test_main(capsys: CaptureFixture[str]) -> None:
    main()

    captured = capsys.readouterr()

    assert "CodeScout started" in captured.out