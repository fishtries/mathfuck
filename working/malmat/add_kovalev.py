import re

tex_files = [
    "syncing/working/malmat/Отчет_Малый_Матфак_Занятие_1.tex",
    "syncing/Малый Матфак/Отчет_Малый_Матфак_Занятие_1.tex"
]

for fpath in tex_files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()
    
    # 1. Title page authors: add Ковалёв Нимай
    old_authors = r"""            \textbf{Авторы (студенты 3 курса):}\\[0.15cm]
            Корниленко Даниил Александрович\\
            Хут Азамат Гилимович\\[0.5cm]"""
    
    new_authors = r"""            \textbf{Авторы (студенты 3 курса):}\\[0.15cm]
            Корниленко Даниил Александрович\\
            Ковалёв Нимай\\
            Хут Азамат Гилимович\\[0.5cm]"""
    
    content = content.replace(old_authors, new_authors)
    
    # 2. Section 1 Subsections:
    # 1.3: Kovalev N.
    content = content.replace(
        r"\subsection{Отношения между множествами. Равенство и подмножества (Автор: Корниленко Д.)}",
        r"\subsection{Отношения между множествами. Равенство и подмножества (Автор: Ковалёв Н.)}"
    )
    # 1.4: Kovalev N.
    content = content.replace(
        r"\subsection{Диаграммы Эйлера и операции над множествами (Автор: Хут А.)}",
        r"\subsection{Диаграммы Эйлера и операции над множествами (Автор: Ковалёв Н.)}"
    )
    
    # 3. Section 3 Subsections:
    # Change "Задачи 1--3" to "Задачи 1--2"
    content = content.replace(
        r"\subsection{Задачи 1--3 (Автор-составитель: Корниленко Даниил)}",
        r"\subsection{Задачи 1--2 (Автор-составитель: Корниленко Даниил)}"
    )
    
    # Insert "Задачи 3--4 (Автор-составитель: Ковалёв Нимай)" before Task 3
    content = content.replace(
        r"\begin{task}[Теоретико-множественные тождества]",
        "\\subsection{Задачи 3--4 (Автор-составитель: Ковалёв Нимай)}\n\n\\begin{task}[Теоретико-множественные тождества]"
    )
    
    # Change "Задачи 4--6" to "Задачи 5--6" and place it before Task 5
    content = content.replace(
        r"\subsection{Задачи 4--6 (Автор-составитель: Хут Азамат)}",
        ""
    )
    content = content.replace(
        r"\begin{task}[Комбинаторика раскрасок полоски]",
        "\\subsection{Задачи 5--6 (Автор-составитель: Хут Азамат)}\n\n\\begin{task}[Комбинаторика раскрасок полоски]"
    )
    
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated {fpath}")

# Update generate_final_pdf.py for title page
with open("syncing/working/malmat/generate_final_pdf.py", "r", encoding="utf-8") as f:
    gen_code = f.read()

old_gen_authors = """      Корниленко Даниил Александрович\\
      Хут Азамат Гилимович\\"""

new_gen_authors = """      Корниленко Даниил Александрович\\
      Ковалёв Нимай\\
      Хут Азамат Гилимович\\"""

gen_code = gen_code.replace(old_gen_authors, new_gen_authors)

with open("syncing/working/malmat/generate_final_pdf.py", "w", encoding="utf-8") as f:
    f.write(gen_code)
print("Updated generate_final_pdf.py")

