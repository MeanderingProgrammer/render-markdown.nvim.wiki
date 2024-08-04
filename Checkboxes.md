# Checkboxes

Raw data being used:

```text
TODO
```

## Default

```lua
require('render-markdown').setup({
    checkbox = {
        enabled = true,
        unchecked = {
            icon = '󰄱 ',
            highlight = 'RenderMarkdownUnchecked',
        },
        checked = {
            icon = '󰱒 ',
            highlight = 'RenderMarkdownChecked',
        },
        custom = {
            todo = { raw = '[-]', rendered = '󰥔 ', highlight = 'RenderMarkdownTodo' },
        },
    },
})
```
