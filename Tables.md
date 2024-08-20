# Tables

Raw data being used:

```text
# Table

| `Left` | *Center* | Right  | Default |
|  :---  | :----:   |-------:| --------|
| `Code` | **Bold** | ~~Strike~~ | Item    |
| Item   | [Link](/test) | Item   | Item    |
| 1      | 2        | 3      | 4       |
```

## Default

[[/images/table/default.png|Default]]

```lua
require('render-markdown').setup({
    pipe_table = {
        enabled = true,
        preset = 'none',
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

## Style Normal

[[/images/table/normal.png|Normal]]

```lua
require('render-markdown').setup({
    pipe_table = { style = 'normal' },
})
```

## Round Border

[[/images/table/round.png|Round]]

```lua
require('render-markdown').setup({
    pipe_table = { preset = 'round' },
})
```

## Double Border

[[/images/table/double.png|Double]]

```lua
require('render-markdown').setup({
    pipe_table = { preset = 'double' },
})
```

## Heavy Border

[[/images/table/heavy.png|Heavy]]

```lua
require('render-markdown').setup({
    pipe_table = { preset = 'heavy' },
})
```

## Custom Border

[[/images/table/custom.png|Custom]]

```lua
require('render-markdown').setup({
    pipe_table = {
        border = { '╓', '╥', '╖', '╟', '╫', '╢', '╙', '╨', '╜', '║', '─' },
    },
})
```

## Alignment Indicator

[[/images/table/indicator.png|Alignment Indicator]]

```lua
require('render-markdown').setup({
    pipe_table = { alignment_indicator = '┅' },
})
```

## Cell Raw

[[/images/table/cell-raw.png|Cell Raw]]

```lua
require('render-markdown').setup({
    pipe_table = { cell = 'raw' },
})
```

## Cell Overlay

[[/images/table/cell-overlay.png|Cell Overlay]]

```lua
require('render-markdown').setup({
    pipe_table = { cell = 'overlay' },
})
```
