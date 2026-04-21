# Links

Raw data being used:

````text
# Links

- ![Image](test.png)
- [Markdown File](test.md)
- [Python File](test.py)
- [Website](https://test.com)
- [[wikilink]]
- [[wikilink|Wikilink Alias]]
- [Reference][example]
- <user@test.com>
````

## Default

[[/images/link/default.png|Default]]

```lua
require('render-markdown').setup({
    link = {
        enabled = true,
        render_modes = false,
        footnote = {
            enabled = true,
            icon = '󰯔 ',
            body = function(ctx)
                return ctx.text
            end,
            superscript = true,
            prefix = '',
            suffix = '',
        },
        image = '󰥶 ',
        image_custom = true,
        email = '󰀓 ',
        hyperlink = '󰌹 ',
        highlight = 'RenderMarkdownLink',
        highlight_title = 'RenderMarkdownLinkTitle',
        wiki = {
            enabled = true,
            icon = '󱗖 ',
            conceal_destination = true,
            body = function()
                return nil
            end,
            highlight = 'RenderMarkdownWikiLink',
            scope_highlight = nil,
        },
        custom = {
            web = { pattern = '^http', icon = '󰖟 ' },
            apple = { pattern = 'apple%.com', icon = ' ' },
            discord = { pattern = 'discord%.com', icon = '󰙯 ' },
            github = { pattern = 'github%.com', icon = '󰊤 ' },
            gitlab = { pattern = 'gitlab%.com', icon = '󰮠 ' },
            google = { pattern = 'google%.com', icon = '󰊭 ' },
            hackernews = { pattern = 'ycombinator%.com', icon = ' ' },
            linkedin = { pattern = 'linkedin%.com', icon = '󰌻 ' },
            microsoft = { pattern = 'microsoft%.com', icon = ' ' },
            neovim = { pattern = 'neovim%.io', icon = ' ' },
            reddit = { pattern = 'reddit%.com', icon = '󰑍 ' },
            slack = { pattern = 'slack%.com', icon = '󰒱 ' },
            stackoverflow = { pattern = 'stackoverflow%.com', icon = '󰓌 ' },
            steam = { pattern = 'steampowered%.com', icon = ' ' },
            twitter = { pattern = 'twitter%.com', icon = ' ' },
            wikipedia = { pattern = 'wikipedia%.org', icon = '󰖬 ' },
            x = { pattern = 'x%.com', icon = ' ' },
            youtube = { pattern = 'youtube[^.]*%.com', icon = '󰗃 ' },
            youtube_short = { pattern = 'youtu%.be', icon = '󰗃 ' },
        },
    },
})
```

## Image Icon

[[/images/link/image-icon.png|Image Icon]]

```lua
require('render-markdown').setup({
    link = { image = '󰋵 ' },
})
```

## Email Icon

[[/images/link/email-icon.png|Email Icon]]

```lua
require('render-markdown').setup({
    link = { email = ' ' },
})
```

## Link Icon

[[/images/link/link-icon.png|Link Icon]]

```lua
require('render-markdown').setup({
    link = { hyperlink = '󰌷 ' },
})
```

## Python Icon

[[/images/link/python-icon.png|Python Icon]]

```lua
require('render-markdown').setup({
    link = {
        custom = {
            python = {
                pattern = '%.py$',
                icon = '󰌠 ',
            },
        },
    },
})
```
