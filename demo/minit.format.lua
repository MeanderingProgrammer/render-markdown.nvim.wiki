-- general settings
vim.o.autoindent = false
vim.o.laststatus = 0
vim.o.ruler = false

-- line settings
vim.o.number = true
vim.o.relativenumber = true
vim.o.statuscolumn = '%s%=%{v:relnum?v:relnum:v:lnum} '
vim.o.wrap = false

local lazypath = vim.fn.stdpath('data') .. '/lazy/lazy.nvim'
assert(vim.uv.fs_stat(lazypath))
vim.opt.rtp:prepend(lazypath)

require('lazy').setup({
    dev = { path = '~/dev/repos/personal' },
    spec = {
        {
            'MeanderingProgrammer/render-markdown.nvim',
            dev = true,
            dependencies = {
                'nvim-mini/mini.nvim',
                'nvim-treesitter/nvim-treesitter',
            },
            config = function()
                require('render-markdown').setup(
                    --CONFIG_HERE
                )
            end,
        },
        {
            'nvim-mini/mini.nvim',
            config = function()
                require('mini.icons').setup({})
            end,
        },
        {
            'nvim-treesitter/nvim-treesitter',
            build = ':TSUpdate',
            config = function()
                require('nvim-treesitter')
                    .install({ 'html', 'latex', 'markdown', 'markdown_inline', 'yaml' })
                    :wait()

                vim.api.nvim_create_autocmd('FileType', {
                    group = vim.api.nvim_create_augroup('Highlighter', {}),
                    pattern = 'markdown',
                    callback = function(args)
                        vim.treesitter.start(args.buf)
                    end,
                })
            end,
        },
        {
            'folke/tokyonight.nvim',
            config = function()
                ---@diagnostic disable-next-line: missing-fields
                require('tokyonight').setup({ style = 'night' })
                vim.cmd.colorscheme('tokyonight')
            end,
        },
    },
})
