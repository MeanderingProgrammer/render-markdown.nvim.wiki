# List Bullets

Raw data being used:

```text
TODO
```

## Default

```lua
require('render-markdown').setup({
    bullet = {
        enabled = true,
        icons = { '●', '○', '◆', '◇' },
        left_pad = 0,
        right_pad = 0,
        highlight = 'RenderMarkdownBullet',
    },
})
```
