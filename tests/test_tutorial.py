"""Test the build-along tutorial page -- its code must really work.

The tutorial in ``docs/tutorial.md`` has readers write a small search
engine themselves. These tests pull the code out of the page and run it,
so the page can never show an output its own program doesn't print.
"""

import re
import runpy
from pathlib import Path

import pytest

TUTORIAL = Path(__file__).parent.parent / "docs" / "tutorial.md"
PROGRAM_MARKERS = ("<!-- tutorial:program:start -->", "<!-- tutorial:program:end -->")
OUTPUT_MARKERS = ("<!-- tutorial:output:start -->", "<!-- tutorial:output:end -->")
DEFINITION_STARTS = ("import ", "def ", "class ", "    def ")
PROGRAM_FILE = "tiny_search.py"


def _page() -> str:
    """Return the tutorial page's markdown."""
    return TUTORIAL.read_text(encoding="utf-8")


def _between(text: str, markers: tuple[str, str]) -> str:
    """Return the body of the single fenced block between two HTML-comment markers."""
    start, end = markers
    section = text.split(start, 1)[1].split(end, 1)[0]
    return section.split("\n", 2)[2].rsplit("```", 1)[0]


def _python_blocks(text: str) -> list[str]:
    """Return every fenced Python block on the page, in order."""
    return re.findall(r"```python\n(.*?)```", text, re.DOTALL)


def _write_program(tmp_path: Path) -> Path:
    """Save the page's finished program to a file, as a reader would."""
    path = tmp_path / PROGRAM_FILE
    path.write_text(_between(_page(), PROGRAM_MARKERS), encoding="utf-8")
    return path


class TestFinishedProgram:
    """The whole program at the end of the page."""

    def test_prints_exactly_what_the_page_shows(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        """Verify running the program prints the output block shown under it."""
        runpy.run_path(str(_write_program(tmp_path)), run_name="__main__")
        assert capsys.readouterr().out == _between(_page(), OUTPUT_MARKERS)

    def test_every_step_appears_in_the_finished_program(self) -> None:
        """Verify each step's code is copied word for word into the whole program."""
        page = _page()
        program = _between(page, PROGRAM_MARKERS)
        steps = [block for block in _python_blocks(page) if block.startswith(DEFINITION_STARTS)]
        assert steps
        for step in steps:
            if step != program:
                assert step in program


class TestStepOutputs:
    """The small outputs shown after individual steps."""

    def test_word_cards_output_matches_the_page(self, tmp_path: Path) -> None:
        """Verify step 1's example output is what tokenize really returns."""
        program = runpy.run_path(str(_write_program(tmp_path)))
        cards = program["tokenize"]("The T. rex was a huge dinosaur!")
        assert f"```text\n{cards}\n```" in _page()

    def test_notebook_output_matches_the_page(self, tmp_path: Path) -> None:
        """Verify step 2's notebook entries are what the index really holds."""
        program = runpy.run_path(str(_write_program(tmp_path)))
        engine = program["SearchEngine"]()
        for block in _python_blocks(_page()):
            if block.startswith("engine = SearchEngine()"):
                for line in block.splitlines():
                    if line.startswith("engine.add("):
                        doc_id, text = re.findall(r'"([^"]*)"', line)
                        engine.add(doc_id, text)
        expected = f"```text\n{engine.index['dinosaur']}\n{engine.index['lava']}\n```"
        assert expected in _page()
