all: update main demos

update:
    python demo/update.py

main:
    python demo/run.py "main"

demos: headings checkboxes code quote dash list callout table link paragraphs sign latex indent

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

paragraphs:
    python demo/run.py "paragraphs"

sign:
    python demo/run.py "sign"

latex:
    python demo/run.py "latex"

indent:
    python demo/run.py "indent"
