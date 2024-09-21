all: update main demos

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

demos: headings checkboxes code-blocks block-quotes dashed-lines lists callouts tables links signs latexes indents

headings:
  python demo/run.py "headings"

checkboxes:
  python demo/run.py "checkboxes"

code-blocks:
  python demo/run.py "code-blocks"

block-quotes:
  python demo/run.py "block-quotes"

dashed-lines:
  python demo/run.py "dashed-lines"

lists:
  python demo/run.py "lists"

callouts:
  python demo/run.py "callouts"

tables:
  python demo/run.py "tables"

links:
  python demo/run.py "links"

signs:
  python demo/run.py "signs"

latexes:
  python demo/run.py "latexes"

indents:
  python demo/run.py "indents"
