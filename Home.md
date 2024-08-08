# render-markdown.nvim

Plugin to improve viewing Markdown files in Neovim.

## Getting Started

Please follow the main repo's README for the most up to date information regarding:

- [Requirements](https://github.com/MeanderingProgrammer/render-markdown.nvim?tab=readme-ov-file#requirements)
- [Installation](https://github.com/MeanderingProgrammer/render-markdown.nvim?tab=readme-ov-file#install)
- [Highlights](https://github.com/MeanderingProgrammer/render-markdown.nvim?tab=readme-ov-file#colors)

This plugin works with any buffer that has markdown injected anywhere. As a result
it is not filetype specific and we allow users to specify which to run on with:

```lua
require('render-markdown').setup({
    file_types = { 'markdown' },
})
```

This plugin's main party trick is the ability to get out of the way of the user in
2 ways. The first is a via a mode change, depending on how the plugin is configured:

```lua
require('render-markdown').setup({
    render_modes = { 'n', 'c' },
})
```

By default this means that in `normal` or `command` modes you'll get a rendered view,
and in other modes such as `insert` the marks added by the plugin will disappear.

The second is via an anti-conceal behavior that can be disabled via:

```lua
require('render-markdown').setup({
    anti_conceal = { enabled = true },
})
```

Anti-conceal is a cursor row based behavior where any marks added by the plugin that
are on the same row as your cursor (regardless of the mode) will disappear. This
allows for a much more fluid editing expience.

## Components

For a more in depth look at individual components visit the associated page.

[[/images/headings/default.png|Headings]]

[[/images/code/default.png|Code Blocks]]

[[/images/list/default.png|List Bullets]]

[[/images/link/default.png|Links]]

[[/images/checkboxes/default.png|Checkboxes]]

[[/images/callout/default.png|Callouts]]

[[/images/table/default.png|Tables]]

## Useful Configuration Options (TODO EXPLAIN)

```lua
require('render-markdown').setup({
    enabled = true,
    max_file_size = 10.0,
    debounce = 100,
    preset = 'none',
    log_level = 'error',
    acknowledge_conflicts = false,
    win_options = {
        conceallevel = {
            default = vim.api.nvim_get_option_value('conceallevel', {}),
            rendered = 3,
        },
        concealcursor = {
            default = vim.api.nvim_get_option_value('concealcursor', {}),
            rendered = '',
        },
    },
    overrides = {
        buftype = {
            nofile = {
                sign = { enabled = false },
            },
        },
    },
})
```

## Probably not Useful Configuration Options

The various query options, while modifiable by the user, are best left alone.

New features often rely on updating the queries, overriding them in your config will
prevent changes from "just working".

```lua
require('render-markdown').setup({
    markdown_query = [[
        (atx_heading [
            (atx_h1_marker)
            (atx_h2_marker)
            (atx_h3_marker)
            (atx_h4_marker)
            (atx_h5_marker)
            (atx_h6_marker)
        ] @heading)

        (thematic_break) @dash

        (fenced_code_block) @code

        [
            (list_marker_plus)
            (list_marker_minus)
            (list_marker_star)
        ] @list_marker

        (task_list_marker_unchecked) @checkbox_unchecked
        (task_list_marker_checd) @checkbox_checked

        (block_quote) @quote

        (pipe_table) @table
    ]],
    markdown_quote_query = [[
        [
            (block_quote_marker)
            (block_continuation)
        ] @quote_marker
    ]],
    inline_query = [[
        (code_span) @code

        (shortcut_link) @shortcut

        [(inline_link) (full_reference_link) (image)] @link
    ]],
})
```
