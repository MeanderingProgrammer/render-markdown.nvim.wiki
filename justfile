demo-headings:
  just demo-heading "default" "{}"
  just demo-heading "no-sign" "{ sign = false }"
  just demo-heading "inline" "{ position = 'inline' }"
  just demo-heading "icons" "{ icons = { '󰼏 ', '󰎨 ' } }"
  just demo-heading "block" "{ width = 'block' }"

demo-heading description config:
  just demo "headings" "500" {{description}} "{ heading = {{config}} }"

demo name height description config:
  cat demo/minit_format.lua \
    | sed "s/--CONFIG_HERE/{{config}}/g" \
    > demo/minit.lua
  cat demo/format.tape \
    | sed "s/FILENAME/_{{name}}.md/g" \
    | sed "s/HEIGHT/{{height}}/g" \
    > demo/demo.tape
  vhs demo/demo.tape
  rm -f images/{{name}}/{{description}}.png
  mv screenshot.png images/{{name}}/{{description}}.png
  rm temp.gif
  rm demo/demo.tape
  rm demo/minit.lua
