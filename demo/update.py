import re
from pathlib import Path

import run
import tree_sitter_lua
from tree_sitter import Language, Parser


def main() -> None:
    init_lua = Path("../render-markdown.nvim").joinpath("lua/render-markdown/init.lua")
    default_config = get_default_config(init_lua)
    default_config = remove_comments(default_config)

    config_files: list[tuple[str, str, str]] = [
        ("bullet", "ListBullets.md", "list"),
        ("callout", "Callouts.md", "callout"),
        ("checkbox", "Checkboxes.md", "checkboxes"),
        ("code", "CodeBlocks.md", "code"),
        ("dash", "DashedLine.md", "dash"),
        ("heading", "Headings.md", "headings"),
        ("indent", "Indent.md", "indent"),
        ("latex", "Latex.md", "latex"),
        ("link", "Links.md", "link"),
        ("paragraph", "Paragraphs.md", "paragraphs"),
        ("pipe_table", "Tables.md", "table"),
        ("quote", "BlockQuotes.md", "quote"),
        ("sign", "Signs.md", "sign"),
    ]
    for name, file, group_name in config_files:
        update(default_config, Path(file), name, group_name)


def get_default_config(file: Path) -> str:
    query = """
        (assignment_statement
            (variable_list
                name: (dot_index_expression
                    field: (identifier) @name
                    (#eq? @name "default_config")
                )
            )
            (expression_list value: (table_constructor)) @value
        )
    """
    default_configs = ts_query(file, query, "value")
    assert len(default_configs) == 1
    return default_configs[0]


def remove_comments(config: str) -> str:
    lines: list[str] = []
    for line in config.splitlines():
        if "--" not in line:
            lines.append(line)
    return "\n".join(lines)


def update(default_config: str, file: Path, name: str, group_name: str) -> None:
    group = run.get_group(group_name)

    # Add space before capital letters
    title = re.sub(r"([A-Z])", r" \1", file.stem).strip()
    lines: list[str] = [
        f"# {title}",
        "",
        "Raw data being used:",
        "",
        "````text",
        group.demo_path().read_text().strip(),
        "````",
        "",
    ]

    for config in group.configs:
        heading = " ".join(word.capitalize() for word in config.name.split("-"))
        section: list[str] = [f"## {heading}", ""]

        if len(config.info) > 0:
            section.extend(config.info)
            section.append("")

        path = "/" + str(group.output_path(config.name))
        section.extend([f"[[{path}|{heading}]]", ""])

        lua = config.lua({})
        if config.name == "default":
            lua = get_config(default_config, name)
        lua = f"require('render-markdown').setup({lua})"
        section.extend(["```lua", lua, "```", ""])

        lines.extend(section)

    text = "\n".join(lines)
    file.write_text(text)


def get_config(config: str, name: str) -> str:
    lines: list[str] = config.splitlines()
    start: int = lines.index(f"    {name} = {{")
    end: int = lines.index("    },", start)
    return "\n".join(["{"] + lines[start : end + 1] + ["}"])


def ts_query(file: Path, query: str, target: str) -> list[str]:
    assert file.suffix == ".lua"
    tree_sitter = tree_sitter_lua

    language = Language(tree_sitter.language())
    tree = Parser(language).parse(file.read_text().encode())
    captures = language.query(query).captures(tree.root_node)

    nodes = captures[target]
    nodes.sort(key=lambda node: node.start_byte)
    texts = [node.text for node in nodes]
    return [text.decode() for text in texts if text is not None]


if __name__ == "__main__":
    main()
