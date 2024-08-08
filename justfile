all: headings checkboxes code-blocks block-quotes

headings:
  just heading "default" "{}"
  just heading "no-sign" "{ sign = false }"
  just heading "inline" "{ position = 'inline' }"
  just heading "icons" "{ icons = { '󰼏 ', '󰎨 ' } }"
  just heading "block" "{ width = 'block', left_pad = 2, right_pad = 4 }"
  just heading "block-min" "{ width = 'block', min_width = 30 }"
  just heading "border" "{ border = true }"

checkboxes:
  just checkbox "default" "{}"
  just checkbox "icons" "{ unchecked = { icon = '✘ ' }, checked = { icon = '✔ ' }, custom = { todo = { rendered = '◯ ' } } }"
  just checkbox "state" "{ custom = { important = { raw = '[~]', rendered = '󰓎 ', highlight = 'DiagnosticWarn' } } }"

code-blocks:
  just code "default" "{}"
  just code "no-sign" "{ sign = false }"
  just code "normal" "{ style = 'normal' }"
  just code "language" "{ style = 'language' }"
  just code "block" "{ width = 'block', left_pad = 2, right_pad = 4 }"
  just code "block-min" "{ width = 'block', min_width = 45 }"
  just code "right" "{ position = 'right', width = 'block', right_pad = 10 }"
  just code "thick" "{ style = 'normal', border = 'thick' }"

block-quotes:
  just quote "default" "{}" "{}"
  just quote "icon" "{ icon = '▯' }" "{}"
  just quote "break-naive" "{ repeat_linebreak = true }" "{}"
  just quote "break-works" "{ repeat_linebreak = true }" "{ showbreak = { default = '', rendered = '  ' }, breakindent = { default = false, rendered = true }, breakindentopt = { default = '', rendered = '' } }"

dashed-lines:
  just dash "default" "{}"
  just dash "icon" "{ icon = '█' }"
  just dash "width" "{ width = 15 }"

lists:
  just list "default" "{}"
  just list "icons" "{ icons = { '', '' } }"
  just list "left-pad" "{ left_pad = 4 }"
  just list "right-pad" "{ right_pad = 2 }"

signs:
  just sign "default" "{}"
  just sign "disabled" "{ enabled = false }"

heading description config:
  just demo "headings" "600" "500" {{description}} "{ heading = {{config}} }"

checkbox description config:
  just demo "checkboxes" "600" "300" {{description}} "{ checkbox = {{config}} }"

code description config:
  just demo "code" "800" "350" {{description}} "{ code = {{config}} }"

quote description config opts:
  just demo "quote" "600" "400" {{description}} "{ quote = {{config}}, win_options = {{opts}} }"

dash description config:
  just demo "dash" "600" "200" {{description}} "{ dash = {{config}} }"

list description config:
  just demo "list" "600" "300" {{description}} "{ bullet = {{config}} }"

sign description config:
  just demo "sign" "600" "300" {{description}} "{ sign = {{config}} }"

demo name width height description config:
  cat demo/minit_format.lua \
    | sed "s/--CONFIG_HERE/{{config}}/g" \
    > demo/minit.lua
  cat demo/format.tape \
    | sed "s/WIDTH/{{width}}/g" \
    | sed "s/HEIGHT/{{height}}/g" \
    | sed "s/FILENAME/_{{name}}.md/g" \
    > demo/demo.tape
  vhs demo/demo.tape
  rm -f images/{{name}}/{{description}}.png
  mv screenshot.png images/{{name}}/{{description}}.png
  rm temp.gif demo/demo.tape demo/minit.lua
