import subprocess
from argparse import ArgumentParser
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable


@dataclass(frozen=True)
class Group:
    name: str
    height: int
    wait: int
    width: int = 900

    def demos(self, *args: tuple[str, dict]) -> None:
        for name, config in args:
            self.demo(name, config)

    def demo(self, name: str, config: dict) -> None:
        screenshot = Path(f"images/{self.name}/{name}.png")
        if screenshot.exists():
            return

        minit, minit_format = Path("demo/minit.lua"), Path("demo/minit_format.lua")
        minit_content = minit_format.read_text()
        minit_content = minit_content.replace("--CONFIG_HERE", lua(config))
        minit.write_text(minit_content)

        tape, tape_format = Path("demo/demo.tape"), Path("demo/format.tape")
        tape_content = tape_format.read_text()
        tape_content = tape_content.replace("WIDTH", str(self.width))
        tape_content = tape_content.replace("HEIGHT", str(self.height))
        tape_content = tape_content.replace("WAIT", str(self.wait))
        tape_content = tape_content.replace("FILENAME", f"_{self.name}.md")
        tape.write_text(tape_content)

        result = subprocess.run(["vhs", tape])
        assert result.returncode == 0

        Path("screenshot.png").rename(screenshot)

        to_remove: list[Path] = [minit, tape, Path("temp.gif")]
        [file.unlink() for file in to_remove]


def main(name: str) -> None:
    components: dict[str, Callable[[], None]] = {
        "headings": headings,
        "checkboxes": checkboxes,
        "code-blocks": code_blocks,
        "block-quotes": block_quotes,
        "dashed-lines": dashed_lines,
        "lists": lists,
        "callouts": callouts,
        "tables": tables,
        "links": links,
        "signs": signs,
        "latexes": latexes,
        "indents": indents,
    }
    component = components.get(name)
    if component is None:
        raise Exception(f"Unkown component: {name}")
    component()


def headings() -> None:
    Group("headings", 500, 250).demos(
        ("default", dict(heading=dict())),
        ("no-sign", dict(heading=dict(sign=False))),
        ("inline", dict(heading=dict(position="inline"))),
        ("icons", dict(heading=dict(icons=["󰼏 ", "󰎨 "]))),
        ("block", dict(heading=dict(width="block", left_pad=2, right_pad=4))),
        ("block-min", dict(heading=dict(width="block", min_width=30))),
        (
            "width-level",
            dict(heading=dict(width=["full", "block", "full", "block"], min_width=30)),
        ),
    )


def checkboxes() -> None:
    Group("checkboxes", 200, 250).demos(
        ("default", dict(checkbox=dict())),
        (
            "icons",
            dict(
                checkbox=dict(
                    unchecked=dict(icon="✘ "),
                    checked=dict(icon="✔ "),
                    custom=dict(todo=dict(rendered="◯ ")),
                )
            ),
        ),
        (
            "state",
            dict(
                checkbox=dict(
                    custom=dict(
                        important=dict(
                            raw="[~]",
                            rendered="󰓎 ",
                            highlight="DiagnosticWarn",
                        )
                    )
                )
            ),
        ),
        ("overlay", dict(checkbox=dict(position="overlay"))),
    )


def code_blocks() -> None:
    Group("code", 350, 250).demos(
        ("default", dict(code=dict())),
        ("no-sign", dict(code=dict(sign=False))),
        ("normal", dict(code=dict(style="normal"))),
        ("language", dict(code=dict(style="language"))),
        ("block", dict(code=dict(width="block", left_pad=2, right_pad=4))),
        ("block-min", dict(code=dict(width="block", min_width=45))),
        (
            "block-min-left",
            dict(code=dict(width="block", min_width=45, left_pad=2, language_pad=2)),
        ),
        ("right", dict(code=dict(position="right", width="block", right_pad=10))),
        ("thick", dict(code=dict(style="normal", border="thick"))),
    )


def block_quotes() -> None:
    Group("quote", 400, 250).demos(
        ("default", dict(quote=dict())),
        ("icon", dict(quote=dict(icon="▯"))),
        ("break-naive", dict(quote=dict(repeat_linebreak=True))),
        (
            "break-works",
            dict(
                quote=dict(repeat_linebreak=True),
                win_options=dict(
                    showbreak=dict(default="", rendered="  "),
                    breakindent=dict(default=False, rendered=True),
                    breakindentopt=dict(default="", rendered=""),
                ),
            ),
        ),
    )


def dashed_lines() -> None:
    Group("dash", 200, 250).demos(
        ("default", dict(dash=dict())),
        ("icon", dict(dash=dict(icon="█"))),
        ("width", dict(dash=dict(width=15))),
    )


def lists() -> None:
    Group("list", 300, 250).demos(
        ("default", dict(bullet=dict())),
        ("icons", dict(bullet=dict(icons=["", ""]))),
        ("left-pad", dict(bullet=dict(left_pad=4))),
        ("right-pad", dict(bullet=dict(right_pad=2))),
    )


def callouts() -> None:
    Group("callout", 300, 250).demos(
        ("default", dict(callout=dict())),
        ("override", dict(callout=dict(note=dict(rendered="󰅾 Notary")))),
    )


def tables() -> None:
    Group("table", 300, 250).demos(
        ("default", dict(pipe_table=dict())),
        ("normal", dict(pipe_table=dict(style="normal"))),
        ("min-width", dict(pipe_table=dict(min_width=12))),
        ("round", dict(pipe_table=dict(preset="round"))),
        ("double", dict(pipe_table=dict(preset="double"))),
        ("heavy", dict(pipe_table=dict(preset="heavy"))),
        (
            "custom",
            dict(
                pipe_table=dict(
                    border=["╓", "╥", "╖", "╟", "╫", "╢", "╙", "╨", "╜", "║", "─"]
                )
            ),
        ),
        ("indicator", dict(pipe_table=dict(alignment_indicator="┅"))),
        ("cell-trimmed", dict(pipe_table=dict(cell="trimmed"))),
        ("cell-raw", dict(pipe_table=dict(cell="raw"))),
        ("cell-overlay", dict(pipe_table=dict(cell="overlay"))),
    )


def links() -> None:
    Group("link", 300, 250).demos(
        ("default", dict(link=dict())),
        ("image-icon", dict(link=dict(image="󰋵 "))),
        ("email-icon", dict(link=dict(email=" "))),
        ("link-icon", dict(link=dict(hyperlink="󰌷 "))),
        (
            "python-icon",
            dict(
                link=dict(
                    custom=dict(
                        python=dict(
                            pattern="%.py$", icon="󰌠 ", highlight="RenderMarkdownLink"
                        )
                    )
                )
            ),
        ),
    )


def signs() -> None:
    Group("sign", 300, 250).demos(
        ("default", dict(sign=dict())),
        ("disabled", dict(sign=dict(enabled=False))),
    )


def latexes() -> None:
    Group("latex", 500, 1000).demos(
        ("default", dict(latex=dict())),
        ("padding-top", dict(latex=dict(top_pad=1))),
        ("padding-bottom", dict(latex=dict(bottom_pad=1))),
        ("disabled", dict(latex=dict(enabled=False))),
    )


def indents() -> None:
    Group("indent", 900, 250).demos(
        ("default", dict(indent=dict())),
        ("enabled", dict(indent=dict(enabled=True), heading=dict(border=True))),
        (
            "skip-level",
            dict(indent=dict(enabled=True, skip_level=0), heading=dict(border=True)),
        ),
        (
            "skip-heading",
            dict(
                indent=dict(enabled=True, skip_heading=True), heading=dict(border=True)
            ),
        ),
    )


def lua(value: Any) -> str:
    if isinstance(value, dict):
        items: list[str] = [f"{k} = {lua(v)}" for k, v in value.items()]
        return "{ " + ", ".join(items) + " }"
    elif isinstance(value, list):
        items: list[str] = [lua(item) for item in value]
        return "{ " + ", ".join(items) + " }"
    elif isinstance(value, str):
        return f'"{value}"'
    elif isinstance(value, bool):
        return "true" if value else "false"
    elif isinstance(value, int):
        return str(value)
    else:
        raise Exception(f"Unhandled type {type(value)}")


if __name__ == "__main__":
    parser = ArgumentParser(description="Run demo for specific component")
    parser.add_argument("name", type=str)
    args = parser.parse_args()
    main(args.name)
