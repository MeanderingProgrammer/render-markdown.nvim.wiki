# List Bullets

Raw data being used:

```text
# List

- Nest 0 Item 1
  - Nest 1 Item 1
  - Nest 1 Item 2
    - Nest 2 Item 1
      - Nest 3 Item 1
        - Nest 4 Item 1
- Nest 0 Item 2
  - Nest 1 Item 3
```

## Default

[[/images/list/default.png|Default]]

```lua
require('render-markdown').setup({
    bullet = {
        enabled = true,
        icons = { '●', '○', '◆', '◇' },
        ordered_icons = function(level, index, value)
            value = vim.trim(value)
            local value_index = tonumber(value:sub(1, #value - 1))
            return string.format('%d.', value_index > 1 and value_index or index)
        end,
        left_pad = 0,
        right_pad = 0,
        highlight = 'RenderMarkdownBullet',
    },
})
```

## Custom Icons

[[/images/list/icons.png|Custom Icons]]

```lua
require('render-markdown').setup({
    bullet = { icons = { '', '' } },
})
```

## Nested List

[[/images/list/nested.png|Nested List]]

```lua
require('render-markdown').setup({
    bullet = { icons = { { '󰫶 ', '󱂉 ' } } },
})
```

## Left Pad

[[/images/list/left-pad.png|Left Pad]]

```lua
require('render-markdown').setup({
    bullet = { left_pad = 4 },
})
```

## Right Pad

[[/images/list/right-pad.png|Right Pad]]

```lua
require('render-markdown').setup({
    bullet = { right_pad = 2 },
})
```
