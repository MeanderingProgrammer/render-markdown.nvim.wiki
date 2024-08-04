demo-headings:
  just demo-heading "default" "{}"
  just demo-heading "no-sign" "{ sign = false }"
  just demo-heading "inline" "{ position = 'inline' }"
  just demo-heading "icons" "{ icons = { '󰼏 ', '󰎨 ' } }"
  just demo-heading "block" "{ width = 'block' }"

demo-heading description config:
  just demo "headings" "600" "500" {{description}} "{ heading = {{config}} }"

demo-checkboxes:
  just demo-checkbox "default" "{}"
  just demo-checkbox "icons" "{ unchecked = { icon = '✘ ' }, checked = { icon = '✔ ' }, custom = { todo = { rendered = '◯ ' } } }"
  just demo-checkbox "state" "{ custom = { important = { raw = '[~]', rendered = '󰓎 ', highlight = 'DiagnosticWarn' } } }"

demo-checkbox description config:
  just demo "checkboxes" "600" "300" {{description}} "{ checkbox = {{config}} }"

demo-code-blocks:
  just demo-code "default" "{}"
  just demo-code "no-sign" "{ sign = false }"
  just demo-code "normal" "{ style = 'normal' }"
  just demo-code "language" "{ style = 'language' }"
  just demo-code "block" "{ width = 'block', left_pad = 2, right_pad = 4 }"
  just demo-code "right" "{ position = 'right', width = 'block', right_pad = 10 }"
  just demo-code "thick" "{ style = 'normal', border = 'thick' }"

demo-code description config:
  just demo "code" "800" "350" {{description}} "{ code = {{config}} }"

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
  rm temp.gif
  rm demo/demo.tape
  rm demo/minit.lua
