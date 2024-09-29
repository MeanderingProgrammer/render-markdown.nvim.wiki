all: update main demos

update:
  python -Wignore demo/update.py

main:
  just demo-gif "default" "{}"
  just demo-gif "all" "{ render_modes = true }"

demo-gif name config:
  cat demo/minit_format.lua \
    | sed "s/--CONFIG_HERE/{{config}}/g" \
    > demo/minit.lua
  vhs demo/main.tape
  rm -f media/{{name}}.gif
  mv temp.gif media/{{name}}.gif
  rm demo/minit.lua

demos: headings checkboxes code quote dash list callout table link sign latex indent

headings:
  python demo/run.py "headings"

checkboxes:
  python demo/run.py "checkboxes"

code:
  python demo/run.py "code"

quote:
  python demo/run.py "quote"

dash:
  python demo/run.py "dash"

list:
  python demo/run.py "list"

callout:
  python demo/run.py "callout"

table:
  python demo/run.py "table"

link:
  python demo/run.py "link"

sign:
  python demo/run.py "sign"

latex:
  python demo/run.py "latex"

indent:
  python demo/run.py "indent"
