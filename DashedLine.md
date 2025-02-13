# Dashed Line

Raw data being used:

```text
# Dashed Line

---
```

## Default

[[/images/dash/default.png|Default]]

```lua
require('render-markdown').setup({
    dash = {
        enabled = true,
        render_modes = false,
        icon = '─',
        width = 'full',
        left_margin = 0,
        highlight = 'RenderMarkdownDash',
    },
})
```

## Custom Icon

[[/images/dash/icon.png|Custom Icon]]

```lua
require('render-markdown').setup({
    dash = { icon = '█' },
})
```

## Fixed Width

[[/images/dash/width.png|Fixed Width]]

```lua
require('render-markdown').setup({
    dash = { width = 15 },
})
```
