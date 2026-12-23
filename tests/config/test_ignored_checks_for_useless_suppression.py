# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# For details: https://github.com/pylint-dev/pylint/blob/main/LICENSE
# Copyright (c) https://github.com/pylint-dev/pylint/blob/main/CONTRIBUTORS.txt

"""Tests for the 'ignored-checks-for-useless-suppression' option."""

from __future__ import annotations

from io import StringIO
from pathlib import Path

import pytest
from pytest import MonkeyPatch

from pylint.reporters.text import TextReporter
from pylint.testutils._run import _Run as Run

OPTION = "ignored-checks-for-useless-suppression"
DUMMY_PLUGIN_DIR = Path(__file__).parent.parent / "regrtest_data" / "dummy_plugin"

MODULE = """
APPLE = 1  # pylint: disable=deprecated-method
BANANA = 2  # pylint: disable=no-member
CHERRY = 3  # pylint: disable=cyclic-import,duplicate-code
"""


def _lint(module: Path, *args: str) -> list[str]:
    """Lint the module and return the text of each message."""
    out = StringIO()
    Run(
        [
            "--enable=useless-suppression",
            "--disable=missing-module-docstring",
            "--msg-template={symbol}: {msg}",
            "--score=n",
            *args,
            str(module),
        ],
        reporter=TextReporter(out),
        exit=False,
    )
    return [line for line in out.getvalue().splitlines() if not line.startswith("*")]


def _useless(*symbols: str) -> list[str]:
    return [f"useless-suppression: Useless suppression of '{s}'" for s in symbols]


@pytest.fixture(name="module")
def module_fixture(tmp_path: Path) -> Path:
    module = tmp_path / "fruits.py"
    module.write_text(MODULE, encoding="utf-8")
    return module


def test_default(module: Path) -> None:
    assert _lint(module) == _useless("no-member")


@pytest.mark.parametrize(
    "value,expected",
    [
        # cyclic-import and duplicate-code are ignored whatever the value is
        ("", ["deprecated-method", "no-member"]),
        ("no-member", ["deprecated-method"]),
        ("E1101,deprecated-method", []),
        # The old id of deprecated-method
        ("W1505", ["no-member"]),
    ],
)
def test_command_line(module: Path, value: str, expected: list[str]) -> None:
    assert _lint(module, f"--{OPTION}={value}") == _useless(*expected)


@pytest.mark.parametrize(
    "name,content",
    [
        ("pylintrc", f"[MESSAGES CONTROL]\n{OPTION}=\n"),
        ("pyproject.toml", f'[tool.pylint."messages control"]\n{OPTION} = []\n'),
    ],
)
def test_configuration_file(
    tmp_path: Path, module: Path, name: str, content: str
) -> None:
    config = tmp_path / name
    config.write_text(content, encoding="utf-8")
    rcfile = f"--rcfile={config}"
    assert _lint(module, rcfile) == _useless("deprecated-method", "no-member")
    # The command line replaces the value of the configuration file
    assert _lint(module, rcfile, f"--{OPTION}=no-member") == _useless(
        "deprecated-method"
    )


@pytest.mark.needs_two_cores
def test_parallel(module: Path) -> None:
    assert _lint(module, "-j2", f"--{OPTION}=no-member") == _useless(
        "deprecated-method"
    )


def test_plugin_message(module: Path, monkeypatch: MonkeyPatch) -> None:
    monkeypatch.syspath_prepend(DUMMY_PLUGIN_DIR)
    module.write_text("APPLE = 1  # pylint: disable=dummy-message-01\n", "utf-8")
    plugin = "--load-plugins=dummy_plugin"
    assert _lint(module, plugin) == _useless("dummy-message-01")
    assert not _lint(module, plugin, f"--{OPTION}=dummy-message-01")


def test_invalid_messages(module: Path) -> None:
    assert _lint(module, f"--{OPTION}=not-a-message,W0332,no-member") == [
        f"unknown-option-value: Unknown option value for '--{OPTION}', "
        "expected a valid pylint message and got 'not-a-message'",
        f"useless-option-value: Useless option value for '--{OPTION}', 'W0332' was "
        "removed from pylint, see https://github.com/pylint-dev/pylint/issues/1896.",
        *_useless("deprecated-method"),
    ]
