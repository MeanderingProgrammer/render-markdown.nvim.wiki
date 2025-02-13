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
        render_modes = false,
        position = 'inline',
        unchecked = {
            icon = '󰄱 ',
            highlight = 'RenderMarkdownUnchecked',
            scope_highlight = nil,
        },
        checked = {
            icon = '󰱒 ',
            highlight = 'RenderMarkdownChecked',
            scope_highlight = nil,
        },
        custom = {
            todo = { raw = '[-]', rendered = '󰥔 ', highlight = 'RenderMarkdownTodo', scope_highlight = nil },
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

## Scope Highlight

[[/images/checkboxes/scope.png|Scope]]

```lua
require('render-markdown').setup({
    checkbox = {
        checked = { scope_highlight = '@markup.strikethrough' },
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
