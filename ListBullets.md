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
        right_pad = 0,
        highlight = 'RenderMarkdownBullet',
    },
})
```
