# Tables

Raw data being used:

```text
TODO
```

## Default

```lua
require('render-markdown').setup({
    pipe_table = {
        enabled = true,
        style = 'full',
        cell = 'padded',
        alignment_indicator = '━',
        border = {
            '┌', '┬', '┐',
            '├', '┼', '┤',
            '└', '┴', '┘',
            '│', '─',
        },
        head = 'RenderMarkdownTableHead',
        row = 'RenderMarkdownTableRow',
        filler = 'RenderMarkdownTableFill',
    },
})
```
