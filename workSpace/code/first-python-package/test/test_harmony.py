import pytest
import sys

from termcolor import colored

from imppkg.harmony import main


@pytest.mark.parametrize(
    "measures, expected",
    [
        (["1", "4", "4"], 2.0),
        ([], 0.0),
        (["a", "1", "4"], 0.0),
        (["0", "1", "2"], 0.0),
    ],
    ids=[
        "three measures",
        "empty list",
        "invalid measure",
        "include cero measure",
    ],
)
def test_harmony_happy_path(monkeypatch, capsys, measures, expected):
    inputs = measures
    monkeypatch.setattr(sys, "argv", ["harmony"] + inputs)

    main()

    expected_value = expected

    assert capsys.readouterr().out.strip() == colored(
        expected_value, "red", "on_cyan", attrs=["bold"]
    )
