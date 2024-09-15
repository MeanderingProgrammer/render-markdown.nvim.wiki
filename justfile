all: update main headings checkboxes code-blocks block-quotes dashed-lines lists callouts tables links signs latexes indents

update:
  python -Wignore demo/update.py

main:
  just demo-gif "default" "{}"
  just demo-gif "all" "{ render_modes = { 'n', 'v', 'i', 'c' } }"

demo-gif name config:
  cat demo/minit_format.lua \
    | sed "s/--CONFIG_HERE/{{config}}/g" \
    > demo/minit.lua
  vhs demo/main.tape
  rm -f media/{{name}}.gif
  mv temp.gif media/{{name}}.gif
  rm demo/minit.lua

headings:
  just heading "default" "{}"
  just heading "no-sign" "{ sign = false }"
  just heading "inline" "{ position = 'inline' }"
  just heading "icons" "{ icons = { '󰼏 ', '󰎨 ' } }"
  just heading "block" "{ width = 'block', left_pad = 2, right_pad = 4 }"
  just heading "block-min" "{ width = 'block', min_width = 30 }"
  just heading "width-level" "{ width = { 'full', 'block', 'full', 'block' }, min_width = 30 }"
  just heading "border" "{ border = true }"

heading description config:
  just demo "headings" "500" "250" {{description}} "{ heading = {{config}} }"

checkboxes:
  just checkbox "default" "{}"
  just checkbox "icons" "{ unchecked = { icon = '✘ ' }, checked = { icon = '✔ ' }, custom = { todo = { rendered = '◯ ' } } }"
  just checkbox "state" "{ custom = { important = { raw = '[~]', rendered = '󰓎 ', highlight = 'DiagnosticWarn' } } }"
  just checkbox "overlay" "{ position = 'overlay' }"

checkbox description config:
  just demo "checkboxes" "200" "250" {{description}} "{ checkbox = {{config}} }"

code-blocks:
  just code "default" "{}"
  just code "no-sign" "{ sign = false }"
  just code "normal" "{ style = 'normal' }"
  just code "language" "{ style = 'language' }"
  just code "block" "{ width = 'block', left_pad = 2, right_pad = 4 }"
  just code "block-min" "{ width = 'block', min_width = 45 }"
  just code "block-min-left" "{ width = 'block', min_width = 45, left_pad = 2, language_pad = 2 }"
  just code "right" "{ position = 'right', width = 'block', right_pad = 10 }"
  just code "thick" "{ style = 'normal', border = 'thick' }"

code description config:
  just demo "code" "350" "250" {{description}} "{ code = {{config}} }"

block-quotes:
  just quote "default" "{}" "{}"
  just quote "icon" "{ icon = '▯' }" "{}"
  just quote "break-naive" "{ repeat_linebreak = true }" "{}"
  just quote "break-works" "{ repeat_linebreak = true }" "{ showbreak = { default = '', rendered = '  ' }, breakindent = { default = false, rendered = true }, breakindentopt = { default = '', rendered = '' } }"

quote description config opts:
  just demo "quote" "400" "250" {{description}} "{ quote = {{config}}, win_options = {{opts}} }"

dashed-lines:
  just dash "default" "{}"
  just dash "icon" "{ icon = '█' }"
  just dash "width" "{ width = 15 }"

dash description config:
  just demo "dash" "200" "250" {{description}} "{ dash = {{config}} }"

lists:
  just list "default" "{}"
  just list "icons" "{ icons = { '', '' } }"
  just list "left-pad" "{ left_pad = 4 }"
  just list "right-pad" "{ right_pad = 2 }"

list description config:
  just demo "list" "300" "250" {{description}} "{ bullet = {{config}} }"

callouts:
  just callout "default" "{}"
  just callout "override" "{ note = { rendered = '󰅾 Notary' } }"

callout description config:
  just demo "callout" "300" "250" {{description}} "{ callout = {{config}} }"

tables:
  just table "default" "{}"
  just table "normal" "{ style = 'normal' }"
  just table "min-width" "{ min_width = 12 }"
  just table "round" "{ preset = 'round' }"
  just table "double" "{ preset = 'double' }"
  just table "heavy" "{ preset = 'heavy' }"
  just table "custom" "{ border = { '╓', '╥', '╖', '╟', '╫', '╢', '╙', '╨', '╜', '║', '─' } }"
  just table "indicator" "{ alignment_indicator = '┅' }"
  just table "cell-raw" "{ cell = 'raw' }"
  just table "cell-overlay" "{ cell = 'overlay' }"

table description config:
  just demo "table" "300" "250" {{description}} "{ pipe_table = {{config}} }"

links:
  just link "default" "{}"
  just link "image-icon" "{ image = '󰋵 ' }"
  just link "email-icon" "{ email = ' ' }"
  just link "link-icon" "{ hyperlink  = '󰌷 ' }"
  just link "python-icon" "{ custom = { python = { pattern = '%.py$', icon = '󰌠 ', highlight = 'RenderMarkdownLink' } } }"

link description config:
  just demo "link" "300" "250" {{description}} "{ link = {{config}} }"

signs:
  just sign "default" "{}"
  just sign "disabled" "{ enabled = false }"

sign description config:
  just demo "sign" "300" "250" {{description}} "{ sign = {{config}} }"

latexes:
  just latex "default" "{}"
  just latex "padding-top" "{ top_pad = 1 }"
  just latex "padding-bottom" "{ bottom_pad = 1 }"
  just latex "disabled" "{ enabled = false }"

latex description config:
  just demo "latex" "500" "1000" {{description}} "{ latex = {{config}} }"

indents:
  just indent "default" "{}" "{}"
  just indent "enabled" "{ enabled = true }" "{ border = true }"
  just indent "skip-level" "{ enabled = true, skip_level = 0 }" "{ border = true }"
  just indent "skip-heading" "{ enabled = true, skip_heading = true }" "{ border = true }"

indent description config heading:
  just demo "indent" "900" "250" {{description}} "{ indent = {{config}}, heading = {{heading}} }"

demo name height wait description config:
  cat demo/minit_format.lua \
    | sed "s/--CONFIG_HERE/{{config}}/g" \
    > demo/minit.lua
  cat demo/format.tape \
    | sed "s/WIDTH/900/g" \
    | sed "s/HEIGHT/{{height}}/g" \
    | sed "s/WAIT/{{wait}}/g" \
    | sed "s/FILENAME/_{{name}}.md/g" \
    > demo/demo.tape
  vhs demo/demo.tape
  rm -f images/{{name}}/{{description}}.png
  mv screenshot.png images/{{name}}/{{description}}.png
  rm temp.gif demo/demo.tape demo/minit.lua
