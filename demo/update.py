from pathlib import Path

import tree_sitter_lua
import tree_sitter_markdown
from tree_sitter import Language, Parser


def main() -> None:
    init_lua = Path("../render-markdown.nvim").joinpath("lua/render-markdown/init.lua")
    default_config = get_default_config(init_lua)
    default_config = remove_comments(default_config)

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
    for name, file in config_files:
        update_config(default_config, Path(file), name)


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


def update_config(config: str, file: Path, name: str) -> None:
    new = get_config(config, name)
    new = f"require('render-markdown').setup({new})\n"
    old = get_code_block(file)
    text = file.read_text().replace(old, new)
    file.write_text(text)


def get_config(config: str, name: str) -> str:
    lines: list[str] = config.splitlines()
    start: int = lines.index(f"    {name} = {{")
    end: int = lines.index("    },", start)
    return "\n".join(["{"] + lines[start : end + 1] + ["}"])


def get_code_block(file: Path) -> str:
    query = "(code_fence_content) @content"
    code_blocks = ts_query(file, query, "content")
    assert len(code_blocks) >= 2, f"Expected >= 2, Found {len(code_blocks)}"
    return code_blocks[1]


def ts_query(file: Path, query: str, target: str) -> list[str]:
    tree_sitter = {
        ".lua": tree_sitter_lua,
        ".md": tree_sitter_markdown,
    }[file.suffix]

    language = Language(tree_sitter.language())
    tree = Parser(language).parse(file.read_text().encode())
    captures = language.query(query).captures(tree.root_node)

    nodes = captures[target]
    nodes.sort(key=lambda node: node.start_byte)
    texts = [node.text for node in nodes]
    return [text.decode() for text in texts if text is not None]


if __name__ == "__main__":
    main()
