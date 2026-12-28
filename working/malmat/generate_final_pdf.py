import os
import re
import shutil
import subprocess

with open('/tmp/report_new.typ', 'r', encoding='utf-8') as f:
    raw = f.read()

# Find where Section 1 starts: "= Теоретический блок"
m = re.search(r'=\s+Теоретический блок', raw)
if not m:
    raise ValueError("Could not find start of Section 1")

body = raw[m.start():]

# Clean up Typst conversions:
# 1. Replace diameter with emptyset
body = body.replace('diameter', 'emptyset')
# 2. Replace #emph[Proof.] with #emph[Доказательство.]
body = body.replace('#emph[Proof.]', '#emph[Доказательство.]')
body = re.sub(r"(#block\[\s*#strong\[Задача 6\])", r"#pagebreak()\n\1", body)
# 3. Clean up ugly scale calls for curly braces:
body = re.sub(r'#scale\([^)]+\)\[\$([{}])\$\]', r'${\1}$', body)

typst_preamble = """
#set page(
  paper: "a4",
  margin: (top: 2cm, bottom: 2cm, left: 2cm, right: 2cm),
  header: context {
    let page-num = counter(page).get().first()
    if page-num > 2 {
      text(size: 8.5pt, fill: rgb("#475569"))[
        КубГУ · ФМиКН · Малый матфак #h(1fr) Отчёт по НИР: Введение в теорию множеств
      ]
      v(-0.3em)
      line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    }
  },
  footer: context {
    let page-num = counter(page).get().first()
    if page-num > 1 {
      align(center)[#text(size: 10pt)[#page-num]]
    }
  }
)

#set text(
  font: "Liberation Serif",
  size: 12pt,
  lang: "ru"
)

#set par(justify: true, leading: 0.65em, first-line-indent: 1.25cm)
#set heading(numbering: "1.1")

#show heading: set text(weight: "bold", fill: rgb("#0f172a"))
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(0.5em)
  it
  v(0.5em)
}
#show heading.where(level: 2): it => {
  v(0.3em)
  it
  v(0.3em)
}

// Title Page
#align(center)[
  #text(size: 10pt, weight: "bold")[
    МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ РОССИЙСКОЙ ФЕДЕРАЦИИ\\
    ФЕДЕРАЛЬНОЕ ГОСУДАРСТВЕННОЕ БЮДЖЕТНОЕ ОБРАЗОВАТЕЛЬНОЕ УЧРЕЖДЕНИЕ\\
    ВЫСШЕГО ОБРАЗОВАНИЯ\\
    «КУБАНСКИЙ ГОСУДАРСТВЕННЫЙ УНИВЕРСИТЕТ»\\
    (ФГБОУ ВО «КубГУ»)
  ]\\
  #v(0.4cm)
  #text(size: 11pt)[
    Факультет математики и компьютерных наук\\
    Кафедра теории функций
  ]
]

#v(2.5cm)

#align(center)[
  #text(size: 16pt, weight: "bold")[ОТЧЁТ]\\
  #v(0.3cm)
  #text(size: 12pt)[по учебной практике / научно-исследовательской работе (НИР)]\\
  #v(0.8cm)
  #text(size: 13.5pt, weight: "bold")[
    Тема: «Проведение учебных и практических занятий на Малом матфаке\\
    по теме: Введение в теорию множеств»
  ]
]

#v(3cm)

#align(right)[
  #block(width: 55%)[
    #align(left)[
      #text(weight: "bold")[Авторы (студенты 3 курса):]\\
      Корниленко Даниил Александрович\\
      Ковалёв Нимай\\
      Хут Азамат Гилимович\\
      #v(0.4cm)
      #text(weight: "bold")[Руководитель / куратор практики:]\\
      преподаватель кафедры теории функций\\
      Егор Александрович
    ]
  ]
]

#v(1fr)

#align(center)[
  #text(size: 11pt)[Краснодар, 2026]
]

#pagebreak()

// Table of Contents
#outline(title: "Содержание", depth: 2, indent: auto)

#pagebreak()
"""

full_typst = typst_preamble + "\n" + body

typ_path = '/home/fish/Documents/mathfuck/syncing/working/malmat/Отчет_Малый_Матфак_Занятие_1.typ'
with open(typ_path, 'w', encoding='utf-8') as f:
    f.write(full_typst)

print("Typst document created at:", typ_path)

# Compile with typst
pdf_path_1 = '/home/fish/Documents/mathfuck/syncing/Малый Матфак/Отчет_Малый_Матфак_Занятие_1.pdf'
pdf_path_2 = '/home/fish/Documents/mathfuck/syncing/working/malmat/Отчет_Малый_Матфак_Занятие_1.pdf'

subprocess.run(['typst', 'compile', typ_path, pdf_path_1], check=True)
shutil.copy(pdf_path_1, pdf_path_2)
print("Compiled PDF successfully to both destinations!")
