-- General settings
vim.opt.ruler = false
vim.opt.autoindent = false
vim.opt.laststatus = 0

-- Line settings
vim.opt.wrap = false
vim.opt.number = true
vim.opt.relativenumber = true
vim.opt.statuscolumn = '%s%=%{v:relnum?v:relnum:v:lnum} '

local lazypath = vim.fn.stdpath('data') .. '/lazy/lazy.nvim'
assert(vim.uv.fs_stat(lazypath))
vim.opt.rtp:prepend(lazypath)

require('lazy').setup({
    dev = { path = '~/dev/repos/personal' },
    spec = {
        {
            'folke/tokyonight.nvim',
            config = function()
                ---@diagnostic disable-next-line: missing-fields
                require('tokyonight').setup({
                    style = 'night',
                })
                vim.cmd.colorscheme('tokyonight')
            end,
        },
        {
            'nvim-treesitter/nvim-treesitter',
            build = ':TSUpdate',
            config = function()
                ---@diagnostic disable-next-line: missing-fields
                require('nvim-treesitter.configs').setup({
                    ensure_installed = {
                        'html',
                        'latex',
                        'markdown',
                        'markdown_inline',
                    },
                    highlight = { enable = true },
                })
            end,
        },
        {
            'MeanderingProgrammer/render-markdown.nvim',
            dev = true,
            dependencies = {
                'nvim-treesitter/nvim-treesitter',
                'echasnovski/mini.nvim',
            },
            config = function()
                require('render-markdown').setup(
                    --CONFIG_HERE
                )
            end,
        },
    },
})
