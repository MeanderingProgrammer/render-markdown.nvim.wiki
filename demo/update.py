from pathlib import Path

from tree_sitter_languages import get_language, get_parser


def main() -> None:
    init_file = Path("../render-markdown.nvim").joinpath("lua/render-markdown/init.lua")
    config_files: list[tuple[str, str]] = [
        ("bullet", "ListBullets.md"),
        ("callout", "Callouts.md"),
        ("checkbox", "Checkboxes.md"),
        ("code", "CodeBlocks.md"),
        ("dash", "DashedLine.md"),
        ("heading", "Headings.md"),
        ("indent", "Indent.md"),
        ("latex", "Latex.md"),
        ("link", "Links.md"),
        ("paragraph", "Paragraphs.md"),
        ("pipe_table", "Tables.md"),
        ("quote", "BlockQuotes.md"),
        ("sign", "Signs.md"),
    ]

    default_config = get_default_config(init_file)
    default_config = remove_comments(default_config)
    for name, file in config_files:
        update_config(default_config, Path(file), name)


def update_config(default_config: str, file: Path, name: str) -> None:
    new_config = get_config(default_config, name)
    new_config = f"require('render-markdown').setup({new_config})"
    old_config = get_code_block(Path(file))
    text = file.read_text().replace(old_config, new_config)
    file.write_text(text)


def get_default_config(file: Path) -> str:
    query = """
    (variable_assignment(
        (variable_list(
            variable field: (identifier) @name
            (#eq? @name "default_config")
        ))
        (expression_list value: (table)) @value
    ))
    """
    default_configs = ts_query(file, query, "value")
    assert len(default_configs) == 1
    return default_configs[0]


def get_code_block(file: Path) -> str:
    query = "(code_fence_content) @content"
    code_blocks = ts_query(file, query, "content")
    assert len(code_blocks) >= 2, f"Expected at least 2, Found {len(code_blocks)}"
    return code_blocks[1]


def ts_query(file: Path, query: str, target: str) -> list[str]:
    languages: dict[str, str] = {
        ".lua": "lua",
        ".md": "markdown",
    }
    language = languages[file.suffix]

    ts_query = get_language(language).query(query)
    tree = get_parser(language).parse(file.read_text().encode())
    captures = ts_query.captures(tree.root_node)

    result: list[str] = []
    for node, capture in captures:
        if capture == target:
            result.append(node.text.decode())
    return result


def remove_comments(config: str) -> str:
    lines: list[str] = []
    for line in config.splitlines():
        if "--" not in line:
            lines.append(line)
    return "\n".join(lines)


def get_config(config: str, name: str) -> str:
    lines: list[str] = config.splitlines()
    start: int = lines.index(f"    {name} = {{")
    end: int = lines.index("    },", start)
    return "\n".join(["{"] + lines[start : end + 1] + ["}"])


if __name__ == "__main__":
    main()
