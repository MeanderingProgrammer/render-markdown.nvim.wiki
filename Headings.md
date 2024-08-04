# Headings

Raw data being used:

```text
# Heading 1

## Heading 2

### Heading 3

#### Heading 4

##### Heading 5

###### Heading 6
```

## Default

[[/images/headings/default.png|Default]]

```lua
require('render-markdown').setup({
    heading = {
        enabled = true,
        sign = true,
        position = 'overlay',
        icons = { '󰲡 ', '󰲣 ', '󰲥 ', '󰲧 ', '󰲩 ', '󰲫 ' },
        signs = { '󰫎 ' },
        width = 'full',
        backgrounds = { 'RenderMarkdownH1Bg', 'RenderMarkdownH2Bg', 'RenderMarkdownH3Bg', 'RenderMarkdownH4Bg', 'RenderMarkdownH5Bg', 'RenderMarkdownH6Bg' },
        foregrounds = { 'RenderMarkdownH1', 'RenderMarkdownH2', 'RenderMarkdownH3', 'RenderMarkdownH4', 'RenderMarkdownH5', 'RenderMarkdownH6' },
    },
})
```

## Disable Sign

[[/images/headings/no-sign.png|No Sign]]

```lua
require('render-markdown').setup({
    heading = { sign = false },
})
```

## Position Inline

[[/images/headings/inline.png|Inline]]

```lua
require('render-markdown').setup({
    heading = { position = 'inline' },
})
```

## Custom Icons

[[/images/headings/icons.png|Custom Icons]]

```lua
require('render-markdown').setup({
    heading = { icons = { '󰼏 ', '󰎨 ' } },
})
```

## Width Block

[[/images/headings/block.png|Block]]

```lua
require('render-markdown').setup({
    heading = { width = 'block' },
})
```
