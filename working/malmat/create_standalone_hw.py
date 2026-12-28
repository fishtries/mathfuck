import os
import re
import shutil
import subprocess

# 1. Read Section 3 from Отчет_Малый_Матфак_Занятие_1.tex
with open("syncing/working/malmat/Отчет_Малый_Матфак_Занятие_1.tex", "r", encoding="utf-8") as f:
    full_tex = f.read()

pos_sec3 = full_tex.find(r"\section{Домашнее задание}")
if pos_sec3 == -1:
    raise ValueError("Could not find Section 3 in report")

sec3_content = full_tex[pos_sec3:]
# Cut off \end{document}
sec3_content = re.sub(r"\\end\{document\}", "", sec3_content).strip()

# 2. Clean out all author mentions:
# Remove \subsection{Задачи 1--2 (Автор-составитель: Корниленко Даниил)}
# Remove \subsection{Задачи 3--4 (Автор-составитель: Ковалёв Нимай)}
# Remove \subsection{Задачи 5--6 (Автор-составитель: Хут Азамат)}
# Remove any other \subsection with автор
sec3_clean = re.sub(r"\\subsection\{Задачи[^\}]*\}", "", sec3_content)
sec3_clean = re.sub(r"\\newpage", "", sec3_clean) # remove internal newpage if we want clean layout
sec3_clean = sec3_clean.replace(
    r"\section{Домашнее задание}",
    ""
)
sec3_clean = sec3_clean.replace(
    "Для закрепления пройденного теоретического материала и отработки навыков решения комбинаторных и теоретико-множественных задач учащимся 8--9 классов был предложен комплект домашних заданий. Ниже приведены условия задач с распределением авторства и подробными решениями.",
    "Для закрепления пройденного теоретического материала и отработки навыков решения комбинаторных и теоретико-множественных задач учащимся 8--9 классов предложен комплект олимпиадных домашних заданий. Ниже приведены условия всех задач с подробными математическими решениями и ответами."
)

standalone_tex = r"""\documentclass[12pt,a4paper]{article}

\usepackage[utf8]{inputenc}
\usepackage[T2A]{fontenc}
\usepackage[russian]{babel}

\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{geometry}
\geometry{top=2cm, bottom=2cm, left=2cm, right=2cm}

\usepackage{microtype}
\usepackage{enumitem}
\usepackage{booktabs}
\usepackage{fancyhdr}
\usepackage{xcolor}
\usepackage[colorlinks=true, linkcolor=blue!70!black, urlcolor=blue!70!black]{hyperref}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\textcolor{gray}{КубГУ $\cdot$ ФМиКН $\cdot$ Малый матфак}}
\fancyhead[R]{\small\textcolor{gray}{Домашнее задание: Введение в теорию множеств}}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.4pt}

\theoremstyle{definition}
\newtheorem{task}{Задача}

\setlength{\parindent}{1.25cm}
\setlength{\parskip}{0.3em}

\begin{document}

\begin{center}
    {\small\textbf{МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ РОССИЙСКОЙ ФЕДЕРАЦИИ}}\\
    {\small\textbf{ФГБОУ ВО «КУБАНСКИЙ ГОСУДАРСТВЕННЫЙ УНИВЕРСИТЕТ» (КубГУ)}}\\
    {\small Факультет математики и компьютерных наук $\cdot$ Кафедра теории функций}\\[0.4cm]
    {\large\textbf{МАЛЫЙ МАТФАК (8--9 КЛАССЫ)}}\\[0.2cm]
    {\large\textbf{Занятие 1. «Введение в теорию множеств»}}\\[0.4cm]
    {\Large\textbf{КОМПЛЕКТ ДОМАШНИХ ЗАДАНИЙ С РЕШЕНИЯМИ}}\\[0.4cm]
    \rule{\textwidth}{0.8pt}
\end{center}

""" + sec3_clean.strip() + r"""

\end{document}
"""

tex_out_1 = "syncing/Малый Матфак/Домашнее_задание_Занятие_1.tex"
tex_out_2 = "syncing/working/malmat/Домашнее_задание_Занятие_1.tex"

with open(tex_out_1, "w", encoding="utf-8") as f:
    f.write(standalone_tex)
with open(tex_out_2, "w", encoding="utf-8") as f:
    f.write(standalone_tex)

print("Generated standalone LaTeX files.")

# 3. Generate DOCX via Pandoc
docx_out_1 = "syncing/Малый Матфак/Домашнее_задание_Занятие_1.docx"
docx_out_2 = "syncing/working/malmat/Домашнее_задание_Занятие_1.docx"

subprocess.run(["pandoc", tex_out_2, "-o", docx_out_2], check=True)
shutil.copy(docx_out_2, docx_out_1)
print("Generated DOCX files successfully!")

# 4. Generate Typst document for high-quality PDF compilation
typ_temp = "/tmp/hw_standalone.typ"
subprocess.run(["pandoc", tex_out_2, "-o", typ_temp], check=True)

with open(typ_temp, "r", encoding="utf-8") as f:
    typ_body = f.read()

# Clean Typst conversions
typ_body = typ_body.replace("diameter", "emptyset")
typ_body = typ_body.replace("#emph[Proof.]", "#emph[Доказательство.]")
typ_body = typ_body.replace("#emph[Решение.]", "#strong[Решение.]")
typ_body = re.sub(r'#scale\([^)]+\)\[\$([{}])\$\]', r'${\1}$', typ_body)

typst_header = """
#set page(
  paper: "a4",
  margin: (top: 2cm, bottom: 2cm, left: 2cm, right: 2cm),
  header: context {
    let page-num = counter(page).get().first()
    if page-num >= 1 {
      text(size: 8.5pt, fill: rgb("#475569"))[
        КубГУ · ФМиКН · Малый матфак #h(1fr) Домашнее задание: Введение в теорию множеств
      ]
      v(-0.3em)
      line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    }
  },
  footer: context {
    let page-num = counter(page).get().first()
    align(center)[#text(size: 10pt)[#page-num]]
  }
)

#set text(
  font: "Liberation Serif",
  size: 12pt,
  lang: "ru"
)

#set par(justify: true, leading: 0.65em, first-line-indent: 1.25cm)

#align(center)[
  #text(size: 9.5pt, weight: "bold")[
    МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ РОССИЙСКОЙ ФЕДЕРАЦИИ\\
    ФГБОУ ВО «КУБАНСКИЙ ГОСУДАРСТВЕННЫЙ УНИВЕРСИТЕТ» (КубГУ)\\
  ]
  #v(0.1cm)
  #text(size: 10.5pt)[
    Факультет математики и компьютерных наук · Кафедра теории функций
  ]\\
  #v(0.3cm)
  #text(size: 13pt, weight: "bold")[
    МАЛЫЙ МАТФАК (8–9 КЛАССЫ)\\
    Занятие 1. «Введение в теорию множеств»
  ]\\
  #v(0.2cm)
  #text(size: 15pt, weight: "bold", fill: rgb("#1e3a8a"))[
    КОМПЛЕКТ ДОМАШНИХ ЗАДАНИЙ С РЕШЕНИЯМИ
  ]\\
  #v(0.2cm)
  #line(length: 100%, stroke: 0.8pt + rgb("#1e3a8a"))
]

#v(0.4cm)
"""

# Extract content after the header rule in typ_body
# Find where the text starts
m_intro = re.search(r'Для закрепления пройденного', typ_body)
if m_intro:
    clean_body = typ_body[m_intro.start():]
else:
    clean_body = typ_body

full_typst = typst_header + "\n" + clean_body

typ_out_file = "syncing/working/malmat/Домашнее_задание_Занятие_1.typ"
with open(typ_out_file, "w", encoding="utf-8") as f:
    f.write(full_typst)

pdf_out_1 = "syncing/Малый Матфак/Домашнее_задание_Занятие_1.pdf"
pdf_out_2 = "syncing/working/malmat/Домашнее_задание_Занятие_1.pdf"

subprocess.run(["typst", "compile", typ_out_file, pdf_out_2], check=True)
shutil.copy(pdf_out_2, pdf_out_1)
print("Generated PDF files successfully via Typst!")
