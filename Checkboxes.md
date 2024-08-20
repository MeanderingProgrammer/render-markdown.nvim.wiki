# Checkboxes

Raw data being used:

```text
# Checkboxes

- [ ] Unchecked
- [x] Checked
- [-] Todo
- [~] Custom
```

## Default

[[/images/checkboxes/default.png|Default]]

```lua
require('render-markdown').setup({
    checkbox = {
        enabled = true,
        position = 'inline',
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

## Custom Icons

[[/images/checkboxes/icons.png|Custom Icons]]

```lua
require('render-markdown').setup({
    checkbox = {
        unchecked = { icon = '✘ ' },
        checked = { icon = '✔ ' },
        custom = { todo = { rendered = '◯ ' } },
    },
})
```

## Custom State

[[/images/checkboxes/state.png|Custom State]]

```lua
require('render-markdown').setup({
    checkbox = {
        custom = {
            important = { raw = '[~]', rendered = '󰓎 ', highlight = 'DiagnosticWarn' },
        },
    },
})
```

## Position Overlay

[[/images/checkboxes/overlay.png|Overlay]]

```lua
require('render-markdown').setup({
    checkbox = {
        position = 'overlay',
    },
})
```
