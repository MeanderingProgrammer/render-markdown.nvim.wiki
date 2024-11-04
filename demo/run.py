import subprocess
from argparse import ArgumentParser
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal


@dataclass(frozen=True)
class Group:
    name: str
    height: int
    configs: list[tuple[str, dict]]
    wait: int = 250
    width: int = 900
    variant: Literal["image", "gif"] = "image"
    general_config: dict = field(default_factory=dict)

    def run(self) -> None:
        for name, config in self.configs:
            self.demo(name, {**config, **self.general_config})

    def demo(self, name: str, config: dict) -> None:
        output = None
        if self.variant == "image":
            output = Path(f"images/{self.name}/{name}.png")
        elif self.variant == "gif":
            output = Path(f"media/{name}.gif")
        assert output is not None

        directory = output.parent
        if not directory.exists():
            directory.mkdir()

        if output.exists():
            return

        minit, tape = Path("demo/minit.lua"), Path("demo/demo.tape")
        minit.write_text(self.minit_content(config))
        tape.write_text(self.tape_content())

        result = subprocess.run(["vhs", tape])
        assert result.returncode == 0

        image, gif = Path("temp.png"), Path("temp.gif")
        if self.variant == "image":
            image.rename(output)
        elif self.variant == "gif":
            gif.rename(output)

        for file in [minit, tape, image, gif]:
            if file.exists():
                file.unlink()

    def minit_content(self, config: dict) -> str:
        content = Path("demo/minit.format.lua").read_text()
        content = content.replace("--CONFIG_HERE", lua(config))
        return content

    def tape_content(self) -> str:
        content = Path(f"demo/{self.variant}.format.tape").read_text()
        content = content.replace("WIDTH", str(self.width))
        content = content.replace("HEIGHT", str(self.height))
        content = content.replace("WAIT", str(self.wait))
        content = content.replace("FILENAME", f"_{self.name}.md")
        return content


def main(name: str) -> None:
    groups: list[Group] = [
        main_group(),
        headings_group(),
        checkboxes_group(),
        code_group(),
        quote_group(),
        dash_group(),
        list_group(),
        callout_group(),
        table_group(),
        link_group(),
        paragraphs_group(),
        sign_group(),
        latex_group(),
        indent_group(),
    ]
    run_groups: list[Group] = []
    for group in groups:
        if group.name == name:
            run_groups.append(group)
    assert len(run_groups) == 1
    run_groups[0].run()


def main_group() -> Group:
    return Group(
        name="main",
        width=900,
        height=1000,
        variant="gif",
        configs=[
            ("default", dict()),
            ("all", dict(render_modes=True)),
        ],
    )


def headings_group() -> Group:
    return Group(
        name="headings",
        height=500,
        configs=[
            ("default", dict(heading=dict())),
            ("no-sign", dict(heading=dict(sign=False))),
            ("inline", dict(heading=dict(position="inline"))),
            ("icons", dict(heading=dict(icons=["󰼏 ", "󰎨 "]))),
            ("block", dict(heading=dict(width="block", left_pad=2, right_pad=4))),
            ("block-min", dict(heading=dict(width="block", min_width=30))),
            (
                "block-center",
                dict(
                    heading=dict(
                        sign=False,
                        position="inline",
                        width="block",
                        left_margin=0.5,
                        left_pad=0.2,
                        right_pad=0.2,
                    )
                ),
            ),
            (
                "width-level",
                dict(
                    heading=dict(width=["full", "block", "full", "block"], min_width=30)
                ),
            ),
            ("border", dict(heading=dict(border=True))),
            ("border-virtual", dict(heading=dict(border=True, border_virtual=True))),
        ],
    )


def checkboxes_group() -> Group:
    return Group(
        name="checkboxes",
        height=200,
        configs=[
            ("default", dict(checkbox=dict())),
            (
                "icons",
                dict(
                    checkbox={
                        ("unchecked", "icon"): "✘ ",
                        ("checked", "icon"): "✔ ",
                        ("custom", "todo", "rendered"): "◯ ",
                    }
                ),
            ),
            (
                "state",
                {
                    ("checkbox", "custom", "important"): dict(
                        raw="[~]", rendered="󰓎 ", highlight="DiagnosticWarn"
                    )
                },
            ),
            (
                "scope",
                {("checkbox", "checked", "scope_highlight"): "@markup.strikethrough"},
            ),
            ("overlay", dict(checkbox=dict(position="overlay"))),
        ],
    )


def code_group() -> Group:
    return Group(
        name="code",
        height=350,
        configs=[
            ("default", dict(code=dict())),
            ("no-sign", dict(code=dict(sign=False))),
            ("normal", dict(code=dict(style="normal"))),
            ("language", dict(code=dict(style="language"))),
            ("block", dict(code=dict(width="block", left_pad=2, right_pad=4))),
            ("block-min", dict(code=dict(width="block", min_width=45))),
            (
                "block-min-left",
                dict(
                    code=dict(width="block", min_width=45, left_pad=2, language_pad=2)
                ),
            ),
            (
                "block-center",
                dict(
                    code=dict(
                        width="block", left_margin=0.5, left_pad=0.2, right_pad=0.2
                    )
                ),
            ),
            ("right", dict(code=dict(position="right", width="block", right_pad=10))),
            ("thick", dict(code=dict(style="normal", border="thick"))),
        ],
    )


def quote_group() -> Group:
    return Group(
        name="quote",
        height=400,
        configs=[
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
        ],
    )


def dash_group() -> Group:
    return Group(
        name="dash",
        height=200,
        configs=[
            ("default", dict(dash=dict())),
            ("icon", dict(dash=dict(icon="█"))),
            ("width", dict(dash=dict(width=15))),
        ],
    )


def list_group() -> Group:
    return Group(
        name="list",
        height=300,
        configs=[
            ("default", dict(bullet=dict())),
            ("icons", dict(bullet=dict(icons=["", ""]))),
            ("nested", dict(bullet=dict(icons=[["󰫶 ", "󱂉 "]]))),
            ("left-pad", dict(bullet=dict(left_pad=4))),
            ("right-pad", dict(bullet=dict(right_pad=2))),
        ],
    )


def callout_group() -> Group:
    return Group(
        name="callout",
        height=300,
        configs=[
            ("default", dict(callout=dict())),
            ("override-text", dict(callout=dict(note=dict(rendered="󰅾 Notary")))),
            ("override-quote", dict(callout=dict(note=dict(quote_icon="█")))),
        ],
    )


def table_group() -> Group:
    return Group(
        name="table",
        height=300,
        configs=[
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
        ],
        general_config=dict(sign=dict(enabled=False)),
    )


def link_group() -> Group:
    return Group(
        name="link",
        height=300,
        configs=[
            ("default", dict(link=dict())),
            ("image-icon", dict(link=dict(image="󰋵 "))),
            ("email-icon", dict(link=dict(email=" "))),
            ("link-icon", dict(link=dict(hyperlink="󰌷 "))),
            (
                "python-icon",
                {
                    ("link", "custom", "python"): dict(
                        pattern="%.py$", icon="󰌠 ", highlight="RenderMarkdownLink"
                    )
                },
            ),
        ],
    )


def paragraphs_group() -> Group:
    return Group(
        name="paragraphs",
        height=300,
        configs=[
            ("default", dict(paragraph=dict())),
            ("center", dict(paragraph=dict(left_margin=0.5))),
            ("center-min-width", dict(paragraph=dict(left_margin=0.5, min_width=30))),
        ],
    )


def sign_group() -> Group:
    return Group(
        name="sign",
        height=300,
        configs=[
            ("default", dict(sign=dict())),
            ("disabled", dict(sign=dict(enabled=False))),
        ],
    )


def latex_group() -> Group:
    return Group(
        name="latex",
        height=500,
        wait=1000,
        configs=[
            ("default", dict(latex=dict())),
            ("padding-top", dict(latex=dict(top_pad=1))),
            ("padding-bottom", dict(latex=dict(bottom_pad=1))),
            ("disabled", dict(latex=dict(enabled=False))),
        ],
    )


def indent_group() -> Group:
    return Group(
        name="indent",
        height=900,
        configs=[
            ("default", dict(indent=dict())),
            ("enabled", dict(indent=dict(enabled=True), heading=dict(border=True))),
            (
                "skip-level",
                dict(
                    indent=dict(enabled=True, skip_level=0), heading=dict(border=True)
                ),
            ),
            (
                "skip-heading",
                dict(
                    indent=dict(enabled=True, skip_heading=True),
                    heading=dict(border=True),
                ),
            ),
        ],
    )


def lua(value: Any) -> str:
    if isinstance(value, dict):
        items: list[str] = []
        for k, v in value.items():
            if isinstance(k, str):
                k = (k,)
            item = lua(v)
            for i in range(len(k) - 1, -1, -1):
                item = f"{k[i]} = {item}"
                if i > 0:
                    item = "{ " + item + " }"
            items.append(item)
        return "{ " + ", ".join(items) + " }"
    elif isinstance(value, list):
        items: list[str] = []
        for v in value:
            items.append(lua(v))
        return "{ " + ", ".join(items) + " }"
    elif isinstance(value, str):
        return f'"{value}"'
    elif isinstance(value, bool):
        return "true" if value else "false"
    elif isinstance(value, (int, float)):
        return str(value)
    else:
        raise Exception(f"Unhandled type {type(value)}")


if __name__ == "__main__":
    parser = ArgumentParser(description="Run demo for specific component")
    parser.add_argument("name", type=str)
    args = parser.parse_args()
    main(args.name)
