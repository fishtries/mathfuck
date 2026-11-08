import os
import subprocess

media_dir = '/home/fish/Documents/mathfuck/syncing/Малый Матфак/медиа'
os.makedirs(media_dir, exist_ok=True)

# ----------------- DIAGRAM 1: Operations on Sets -----------------
svg1 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="1000" height="620">
  <defs>
    <style>
      .bg { fill: #131722; }
      .card { fill: #1e2433; stroke: #334155; stroke-width: 1.5; rx: 8; }
      .title { font-family: 'DejaVu Sans', sans-serif; font-size: 20px; font-weight: bold; fill: #f8fafc; }
      .subtitle { font-family: 'DejaVu Sans', sans-serif; font-size: 13.5px; fill: #94a3b8; }
      .card-title { font-family: 'DejaVu Sans', sans-serif; font-size: 15px; font-weight: bold; }
      .label { font-family: 'DejaVu Sans', sans-serif; font-size: 12.5px; fill: #e2e8f0; }
      .label-sm { font-family: 'DejaVu Sans', sans-serif; font-size: 11.5px; fill: #94a3b8; }
      .math { font-family: 'DejaVu Serif', serif; font-style: italic; font-size: 14.5px; fill: #ffffff; }
      .math-bold { font-family: 'DejaVu Serif', serif; font-weight: bold; font-size: 15px; fill: #ffffff; }
      .circle-base { stroke-width: 2; fill-opacity: 0.25; }
    </style>
  </defs>

  <rect width="1000" height="620" class="bg" rx="12"/>

  <!-- Main Title -->
  <text x="35" y="38" class="title">Основные операции над множествами на диаграммах Эйлера</text>
  <text x="35" y="60" class="subtitle">Геометрическое представление объединения, пересечения, разности и дизъюнктности</text>

  <!-- Panel 1: Union -->
  <rect x="30" y="80" width="455" height="245" class="card"/>
  <text x="45" y="108" class="card-title" style="fill: #38bdf8;">1. Объединение множеств: A ∪ B</text>
  <text x="45" y="130" class="label">Содержит элементы, входящие хотя бы в одно множество:</text>
  <text x="45" y="152" class="math-bold" style="fill: #38bdf8;">A ∪ B = { x | x ∈ A  или  x ∈ B }</text>
  
  <g transform="translate(140, 160)">
    <!-- Union fills -->
    <circle cx="50" cy="50" r="42" fill="#0284c7" fill-opacity="0.55" stroke="#38bdf8" stroke-width="2.5"/>
    <circle cx="105" cy="50" r="42" fill="#0284c7" fill-opacity="0.55" stroke="#38bdf8" stroke-width="2.5"/>
    <text x="25" y="55" class="math-bold" style="font-size: 18px; fill: #ffffff;">A</text>
    <text x="120" y="55" class="math-bold" style="font-size: 18px; fill: #ffffff;">B</text>
  </g>
  <text x="45" y="305" class="label-sm" style="fill: #7dd3fc;">Общие элементы учитываются ровно один раз: {1, 2, 3} ∪ {3, 4} = {1, 2, 3, 4}</text>

  <!-- Panel 2: Intersection -->
  <rect x="515" y="80" width="455" height="245" class="card"/>
  <text x="530" y="108" class="card-title" style="fill: #34d399;">2. Пересечение множеств: A ∩ B</text>
  <text x="530" y="130" class="label">Содержит элементы, входящие в оба множества одновременно:</text>
  <text x="530" y="152" class="math-bold" style="fill: #34d399;">A ∩ B = { x | x ∈ A  и  x ∈ B }</text>
  
  <g transform="translate(625, 160)">
    <!-- Background outlines -->
    <circle cx="50" cy="50" r="42" fill="none" stroke="#64748b" stroke-width="2"/>
    <circle cx="105" cy="50" r="42" fill="none" stroke="#64748b" stroke-width="2"/>
    <!-- Intersection lens fill using clipPath -->
    <clipPath id="clipA">
      <circle cx="50" cy="50" r="42"/>
    </clipPath>
    <circle cx="105" cy="50" r="42" clip-path="url(#clipA)" fill="#059669" fill-opacity="0.8" stroke="#34d399" stroke-width="2"/>
    <text x="22" y="55" class="math-bold" style="font-size: 18px; fill: #94a3b8;">A</text>
    <text x="123" y="55" class="math-bold" style="font-size: 18px; fill: #94a3b8;">B</text>
    <text x="69" y="55" class="math-bold" style="font-size: 13px; fill: #ffffff;">A ∩ B</text>
  </g>
  <text x="530" y="305" class="label-sm" style="fill: #6ee7b7;">Общая часть двух множеств: {1, 2, 3} ∩ {3, 4} = {3}</text>

  <!-- Panel 3: Difference -->
  <rect x="30" y="345" width="455" height="250" class="card"/>
  <text x="45" y="373" class="card-title" style="fill: #f472b6;">3. Разность множеств: A \\ B</text>
  <text x="45" y="395" class="label">Элементы первого множества, не входящие во второе:</text>
  <text x="45" y="417" class="math-bold" style="fill: #f472b6;">A \\ B = { x | x ∈ A  и  x ∉ B }</text>
  
  <g transform="translate(140, 425)">
    <mask id="diffMask">
      <circle cx="50" cy="50" r="42" fill="#ffffff"/>
      <circle cx="105" cy="50" r="42" fill="#000000"/>
    </mask>
    <!-- Crescent fill -->
    <circle cx="50" cy="50" r="42" mask="url(#diffMask)" fill="#db2777" fill-opacity="0.75"/>
    <circle cx="50" cy="50" r="42" fill="none" stroke="#f472b6" stroke-width="2"/>
    <circle cx="105" cy="50" r="42" fill="none" stroke="#64748b" stroke-width="2"/>
    <text x="32" y="55" class="math-bold" style="font-size: 16px; fill: #ffffff;">A \\ B</text>
    <text x="123" y="55" class="math-bold" style="font-size: 18px; fill: #94a3b8;">B</text>
  </g>
  <text x="45" y="575" class="label-sm" style="fill: #fbcfe8;">Частные случаи: если A ⊂ B ⇒ A \\ B = ∅;  если A ∩ B = ∅ ⇒ A \\ B = A</text>

  <!-- Panel 4: Disjoint sets & Empty set -->
  <rect x="515" y="345" width="455" height="250" class="card"/>
  <text x="530" y="373" class="card-title" style="fill: #fbbf24;">4. Непересекающиеся множества: A ∩ B = ∅</text>
  <text x="530" y="395" class="label">Множества не имеют общих элементов (дизъюнктны):</text>
  <text x="530" y="417" class="math-bold" style="fill: #fbbf24;">∀ x : (x ∈ A ⇒ x ∉ B)</text>

  <g transform="translate(625, 425)">
    <circle cx="35" cy="50" r="38" fill="#d97706" fill-opacity="0.3" stroke="#fbbf24" stroke-width="2"/>
    <circle cx="125" cy="50" r="38" fill="#d97706" fill-opacity="0.3" stroke="#fbbf24" stroke-width="2"/>
    <text x="30" y="55" class="math-bold" style="font-size: 18px; fill: #fef3c7;">A</text>
    <text x="120" y="55" class="math-bold" style="font-size: 18px; fill: #fef3c7;">B</text>
    <text x="70" y="55" class="math-bold" style="font-size: 16px; fill: #fbbf24;">∅</text>
  </g>
  <text x="530" y="575" class="label-sm" style="fill: #fde68a;">Пустое множество ∅ не содержит элементов и ∅ ⊂ X для любого X</text>
</svg>
"""

# ----------------- DIAGRAM 2: Principle of Inclusion-Exclusion (3 sets) -----------------
svg2 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="1000" height="620">
  <defs>
    <style>
      .bg { fill: #131722; }
      .card { fill: #1e2433; stroke: #334155; stroke-width: 1.5; rx: 8; }
      .title { font-family: 'DejaVu Sans', sans-serif; font-size: 20px; font-weight: bold; fill: #f8fafc; }
      .subtitle { font-family: 'DejaVu Sans', sans-serif; font-size: 13.5px; fill: #94a3b8; }
      .card-title { font-family: 'DejaVu Sans', sans-serif; font-size: 15px; font-weight: bold; }
      .label { font-family: 'DejaVu Sans', sans-serif; font-size: 13px; fill: #e2e8f0; }
      .label-sm { font-family: 'DejaVu Sans', sans-serif; font-size: 11.5px; fill: #94a3b8; }
      .math { font-family: 'DejaVu Serif', serif; font-style: italic; font-size: 14.5px; fill: #ffffff; }
      .math-bold { font-family: 'DejaVu Serif', serif; font-weight: bold; font-size: 15.5px; fill: #ffffff; }
      .badge-pink { fill: #831843; stroke: #db2777; stroke-width: 1; rx: 6; }
      .badge-blue { fill: #0c4a6e; stroke: #0284c7; stroke-width: 1; rx: 6; }
      .badge-green { fill: #064e3b; stroke: #059669; stroke-width: 1; rx: 6; }
    </style>
  </defs>

  <rect width="1000" height="620" class="bg" rx="12"/>

  <!-- Top Title -->
  <text x="35" y="38" class="title">Принцип включений-исключений для трёх множеств</text>
  <text x="35" y="60" class="subtitle">Баланс кратностей учёта элементов на кругах Эйлера</text>

  <!-- Left Card: Euler Diagram Visualization -->
  <rect x="30" y="80" width="470" height="515" class="card"/>
  <text x="45" y="110" class="card-title" style="fill: #38bdf8;">Круги Эйлера для множеств A, B, C</text>

  <!-- 3 Venn Circles -->
  <!-- A: cx=210, cy=240, r=105 -->
  <!-- B: cx=315, cy=240, r=105 -->
  <!-- C: cx=262, cy=330, r=105 -->
  <g transform="translate(0, 20)">
    <!-- Fills -->
    <circle cx="210" cy="240" r="105" fill="#3b82f6" fill-opacity="0.22" stroke="#60a5fa" stroke-width="2.5"/>
    <circle cx="315" cy="240" r="105" fill="#ec4899" fill-opacity="0.22" stroke="#f472b6" stroke-width="2.5"/>
    <circle cx="262" cy="330" r="105" fill="#10b981" fill-opacity="0.22" stroke="#34d399" stroke-width="2.5"/>

    <!-- Labels for individual sets -->
    <text x="145" y="215" class="math-bold" style="font-size: 22px; fill: #93c5fd;">A</text>
    <text x="365" y="215" class="math-bold" style="font-size: 22px; fill: #fbcfe8;">B</text>
    <text x="255" y="420" class="math-bold" style="font-size: 22px; fill: #a7f3d0;">C</text>

    <!-- Pairwise intersection labels -->
    <text x="248" y="215" class="label-sm" style="font-weight: bold; fill: #e2e8f0;">A ∩ B</text>
    <text x="195" y="305" class="label-sm" style="font-weight: bold; fill: #e2e8f0;">A ∩ C</text>
    <text x="305" y="305" class="label-sm" style="font-weight: bold; fill: #e2e8f0;">B ∩ C</text>

    <!-- Triple intersection center -->
    <circle cx="262" cy="268" r="7" fill="#fbbf24"/>
    <text x="228" y="285" class="math-bold" style="font-size: 11.5px; fill: #fef08a;">A ∩ B ∩ C</text>
  </g>

  <!-- Explanation note under left card -->
  <rect x="45" y="505" width="440" height="75" style="fill: #0f172a; stroke: #334155; rx: 6;"/>
  <text x="58" y="528" class="label" style="font-weight: bold; fill: #38bdf8;">Правило чередования знаков:</text>
  <text x="58" y="548" class="label-sm" style="fill: #cbd5e1;">1. Складываем мощности одиночных множеств  (+)</text>
  <text x="58" y="566" class="label-sm" style="fill: #cbd5e1;">2. Вычитаем попарные пересечения  (−)  |  3. Прибавляем тройное  (+)</text>

  <!-- Right Card: Formula & Multiplicity Balance Table -->
  <rect x="520" y="80" width="450" height="515" class="card"/>
  <text x="535" y="110" class="card-title" style="fill: #34d399;">Формула и баланс кратностей</text>

  <!-- Main Formula Box -->
  <rect x="535" y="130" width="420" height="85" class="badge-blue"/>
  <text x="548" y="155" class="label" style="font-weight: bold; fill: #7dd3fc;">Формула включений-исключений:</text>
  <text x="548" y="180" class="math-bold" style="font-size: 14px; fill: #ffffff;">|A ∪ B ∪ C| = |A| + |B| + |C|</text>
  <text x="645" y="200" class="math-bold" style="font-size: 14px; fill: #f472b6;">− (|A ∩ B| + |B ∩ C| + |A ∩ C|) + |A ∩ B ∩ C|</text>

  <!-- Multiplicity Analysis Table -->
  <text x="535" y="245" class="label" style="font-weight: bold; fill: #f8fafc;">Анализ кратности учёта элементов каждой области:</text>

  <!-- Region 1 -->
  <rect x="535" y="260" width="420" height="68" class="badge-green"/>
  <text x="548" y="282" class="label" style="font-weight: bold; fill: #6ee7b7;">1. Элемент ровно в одном множестве (только A):</text>
  <text x="548" y="302" class="label-sm" style="fill: #ecfdf5;">• Учтён в |A|:  +1 раз  |  В пересечения не входит: 0</text>
  <text x="548" y="318" class="math-bold" style="font-size: 13px; fill: #fef08a;">Итоговый баланс:  +1  (верно!)</text>

  <!-- Region 2 -->
  <rect x="535" y="340" width="420" height="78" style="fill: #1e1b4b; stroke: #4338ca; stroke-width: 1; rx: 6;"/>
  <text x="548" y="362" class="label" style="font-weight: bold; fill: #a5b4fc;">2. Элемент ровно в двух множествах (A ∩ B \ C):</text>
  <text x="548" y="382" class="label-sm" style="fill: #e0e7ff;">• Учтён в |A| и |B|:  +2 раза  |  Вычтен в |A ∩ B|:  −1 раз</text>
  <text x="548" y="402" class="math-bold" style="font-size: 13px; fill: #fef08a;">Итоговый баланс:  2 − 1 = +1  (верно!)</text>

  <!-- Region 3 -->
  <rect x="535" y="430" width="420" height="90" class="badge-pink"/>
  <text x="548" y="452" class="label" style="font-weight: bold; fill: #f472b6;">3. Элемент во всех трёх множествах (A ∩ B ∩ C):</text>
  <text x="548" y="472" class="label-sm" style="fill: #fdf2f8;">• Учтён в |A|, |B|, |C|:  +3 раза</text>
  <text x="548" y="488" class="label-sm" style="fill: #fdf2f8;">• Вычтен в |A ∩ B|, |B ∩ C|, |A ∩ C|:  −3 раза  (стал 0!)</text>
  <text x="548" y="506" class="math-bold" style="font-size: 13px; fill: #fef08a;">Итоговый баланс:  3 − 3 + 1 = +1  (компенсирован!)</text>

  <text x="535" y="545" class="label-sm" style="fill: #94a3b8;">Каждая точка объединения посчитана ровно 1 раз!</text>
  <text x="535" y="565" class="math-bold" style="font-size: 13.5px; fill: #38bdf8;">Для n множеств: |⋃ A_i| = ∑ |A_i| − ∑ |A_i ∩ A_j| + … + (−1)^{n-1} |⋂ A_i|</text>
</svg>
"""

# ----------------- DIAGRAM 3: Task 10 Strip Coloring -----------------
svg3 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="1000" height="620">
  <defs>
    <style>
      .bg { fill: #131722; }
      .card { fill: #1e2433; stroke: #334155; stroke-width: 1.5; rx: 8; }
      .title { font-family: 'DejaVu Sans', sans-serif; font-size: 20px; font-weight: bold; fill: #f8fafc; }
      .subtitle { font-family: 'DejaVu Sans', sans-serif; font-size: 13.5px; fill: #94a3b8; }
      .card-title { font-family: 'DejaVu Sans', sans-serif; font-size: 15px; font-weight: bold; }
      .label { font-family: 'DejaVu Sans', sans-serif; font-size: 12.5px; fill: #e2e8f0; }
      .label-sm { font-family: 'DejaVu Sans', sans-serif; font-size: 11.5px; fill: #94a3b8; }
      .math { font-family: 'DejaVu Serif', serif; font-style: italic; font-size: 14.5px; fill: #ffffff; }
      .math-bold { font-family: 'DejaVu Serif', serif; font-weight: bold; font-size: 15px; fill: #ffffff; }
      .badge-pink { fill: #831843; stroke: #db2777; stroke-width: 1; rx: 6; }
      .badge-blue { fill: #0c4a6e; stroke: #0284c7; stroke-width: 1; rx: 6; }
      .badge-green { fill: #064e3b; stroke: #059669; stroke-width: 1; rx: 6; }
      .cell-red { fill: #ef4444; stroke: #b91c1c; stroke-width: 1.5; }
      .cell-yellow { fill: #eab308; stroke: #ca8a04; stroke-width: 1.5; }
      .cell-blue { fill: #3b82f6; stroke: #1d4ed8; stroke-width: 1.5; }
      .cell-green { fill: #22c55e; stroke: #15803d; stroke-width: 1.5; }
    </style>
  </defs>

  <rect width="1000" height="620" class="bg" rx="12"/>

  <!-- Main Title -->
  <text x="35" y="38" class="title">Разбор Задачи 10: Раскраска полоски 1×5</text>
  <text x="35" y="60" class="subtitle">Применение правил комбинаторики и принципа включения-исключения к раскраскам полоски</text>

  <!-- Left Panel: Problem 10(a) - 2 colors -->
  <rect x="30" y="80" width="460" height="515" class="card"/>
  <text x="45" y="108" class="card-title" style="fill: #eab308;">Пункт (а): 2 цвета (красный, жёлтый)</text>
  <text x="45" y="128" class="label-sm" style="fill: #fde047;">Оба цвета обязательно должны быть использованы!</text>

  <!-- Strip 1x5 illustration -->
  <g transform="translate(60, 145)">
    <rect x="0" y="0" width="60" height="42" class="cell-red" rx="3"/>
    <rect x="65" y="0" width="60" height="42" class="cell-yellow" rx="3"/>
    <rect x="130" y="0" width="60" height="42" class="cell-red" rx="3"/>
    <rect x="195" y="0" width="60" height="42" class="cell-red" rx="3"/>
    <rect x="260" y="0" width="60" height="42" class="cell-yellow" rx="3"/>
    <text x="25" y="26" class="math-bold" style="font-size: 13px; fill: #ffffff;">К</text>
    <text x="90" y="26" class="math-bold" style="font-size: 13px; fill: #000000;">Ж</text>
    <text x="155" y="26" class="math-bold" style="font-size: 13px; fill: #ffffff;">К</text>
    <text x="220" y="26" class="math-bold" style="font-size: 13px; fill: #ffffff;">К</text>
    <text x="285" y="26" class="math-bold" style="font-size: 13px; fill: #000000;">Ж</text>
  </g>

  <!-- Method 1 -->
  <rect x="45" y="205" width="430" height="155" style="fill: #1e1b4b; stroke: #4338ca; stroke-width: 1; rx: 6;"/>
  <text x="58" y="228" class="label" style="font-weight: bold; fill: #a5b4fc;">Способ 1: Прямой перебор (число сочетаний C_5^k):</text>
  <text x="58" y="250" class="label-sm" style="fill: #e0e7ff;">• 1 К, 4 Ж:  выбрать 1 клетку из 5  ⇒  C_5^1 = 5 способов</text>
  <text x="58" y="272" class="label-sm" style="fill: #e0e7ff;">• 2 К, 3 Ж:  выбрать 2 клетки из 5  ⇒  C_5^2 = 5·4/2 = 10 способов</text>
  <text x="58" y="294" class="label-sm" style="fill: #e0e7ff;">• 3 К, 2 Ж:  выбрать 3 клетки из 5  ⇒  C_5^3 = C_5^2 = 10 способов</text>
  <text x="58" y="316" class="label-sm" style="fill: #e0e7ff;">• 4 К, 1 Ж:  выбрать 4 клетки из 5  ⇒  C_5^4 = 5 способов</text>
  <text x="58" y="342" class="math-bold" style="font-size: 14px; fill: #fef08a;">Итого:  5 + 10 + 10 + 5 = 30 способов</text>

  <!-- Method 2: Complement -->
  <rect x="45" y="375" width="430" height="155" class="badge-blue"/>
  <text x="58" y="398" class="label" style="font-weight: bold; fill: #7dd3fc;">Способ 2: Метод дополнения (быстрый способ):</text>
  <text x="58" y="420" class="label-sm" style="fill: #bae6fd;">1. Всего раскрасок без ограничений (правило произведения):</text>
  <text x="75" y="442" class="math-bold" style="font-size: 15px; fill: #ffffff;">2 × 2 × 2 × 2 × 2 = 2^5 = 32 раскраски</text>
  <text x="58" y="468" class="label-sm" style="fill: #bae6fd;">2. Вычитаем «запрещённые» (монохромные) раскраски:</text>
  <text x="75" y="488" class="label-sm" style="fill: #fbcfe8;">• Все клетки красные: 1 способ  |  Все клетки жёлтые: 1 способ</text>
  <text x="58" y="515" class="math-bold" style="font-size: 15px; fill: #fef08a;">Ответ:  2^5 − 2 = 32 − 2 = 30 способов</text>

  <text x="45" y="565" class="label-sm" style="fill: #94a3b8;">Этот результат (30 для пары цветов) используется в пункте (б)!</text>

  <!-- Right Panel: Problem 10(b) - 3 colors -->
  <rect x="510" y="80" width="460" height="515" class="card"/>
  <text x="525" y="108" class="card-title" style="fill: #34d399;">Пункт (б): 3 цвета (красный, синий, зелёный)</text>
  <text x="525" y="128" class="label-sm" style="fill: #6ee7b7;">Все три цвета обязательно должны быть использованы!</text>

  <!-- 3-color strip example -->
  <g transform="translate(540, 145)">
    <rect x="0" y="0" width="60" height="42" class="cell-red" rx="3"/>
    <rect x="65" y="0" width="60" height="42" class="cell-blue" rx="3"/>
    <rect x="130" y="0" width="60" height="42" class="cell-green" rx="3"/>
    <rect x="195" y="0" width="60" height="42" class="cell-red" rx="3"/>
    <rect x="260" y="0" width="60" height="42" class="cell-blue" rx="3"/>
    <text x="25" y="26" class="math-bold" style="font-size: 13px; fill: #ffffff;">К</text>
    <text x="90" y="26" class="math-bold" style="font-size: 13px; fill: #ffffff;">С</text>
    <text x="155" y="26" class="math-bold" style="font-size: 13px; fill: #ffffff;">З</text>
    <text x="220" y="26" class="math-bold" style="font-size: 13px; fill: #ffffff;">К</text>
    <text x="285" y="26" class="math-bold" style="font-size: 13px; fill: #ffffff;">С</text>
  </g>

  <!-- Total combinations -->
  <rect x="525" y="205" width="430" height="60" style="fill: #0f172a; stroke: #334155; rx: 6;"/>
  <text x="538" y="228" class="label" style="font-weight: bold; fill: #f8fafc;">Всего раскрасок в 3 цвета без ограничений:</text>
  <text x="538" y="250" class="math-bold" style="font-size: 15px; fill: #38bdf8;">3 × 3 × 3 × 3 × 3 = 3^5 = 243 раскраски</text>

  <!-- Subtraction of bad cases via Venn diagram logic -->
  <rect x="525" y="275" width="430" height="150" class="badge-pink"/>
  <text x="538" y="298" class="label" style="font-weight: bold; fill: #f472b6;">Вычитание неполных раскрасок:</text>
  
  <text x="538" y="322" class="label-sm" style="font-weight: bold; fill: #fbcfe8;">1. Раскраски ровно в 1 цвет (монохромные):</text>
  <text x="555" y="340" class="label-sm" style="fill: #ffffff;">Все К (1) + Все С (1) + Все З (1) = 3 способа</text>

  <text x="538" y="365" class="label-sm" style="font-weight: bold; fill: #fbcfe8;">2. Раскраски ровно в 2 цвета (из пункта а):</text>
  <text x="555" y="383" class="label-sm" style="fill: #ffffff;">• (К и С): 30  |  (К и З): 30  |  (С и З): 30</text>
  <text x="555" y="401" class="label-sm" style="fill: #ffffff;">Всего для трёх пар: 3 × 30 = 90 способов</text>

  <!-- Result box -->
  <rect x="525" y="440" width="430" height="115" class="badge-green"/>
  <text x="538" y="465" class="label" style="font-weight: bold; fill: #6ee7b7;">Итоговый подсчёт (все 3 цвета участвуют):</text>
  <text x="538" y="492" class="math-bold" style="font-size: 17px; fill: #ffffff;">N = 243 − 3 − 90 = 150 способов</text>
  <text x="538" y="518" class="label-sm" style="fill: #a7f3d0;">Или по формуле включений-исключений для «отсутствующих» цветов:</text>
  <text x="538" y="538" class="math-bold" style="font-size: 13px; fill: #fef08a;">3^5 − C_3^1 · 2^5 + C_3^2 · 1^5 = 243 − 96 + 3 = 150</text>
</svg>
"""

with open(os.path.join(media_dir, 'Лекция 1 рис 1.svg'), 'w', encoding='utf-8') as f:
    f.write(svg1)

with open(os.path.join(media_dir, 'Лекция 1 рис 2.svg'), 'w', encoding='utf-8') as f:
    f.write(svg2)

with open(os.path.join(media_dir, 'Лекция 1 рис 3.svg'), 'w', encoding='utf-8') as f:
    f.write(svg3)

print("SVGs written successfully!")

# Convert to PNG
for num in [1, 2, 3]:
    svg_p = os.path.join(media_dir, f'Лекция 1 рис {num}.svg')
    png_p = os.path.join(media_dir, f'Лекция 1 рис {num}.png')
    subprocess.run(['rsvg-convert', svg_p, '-o', png_p], check=True)
    print(f'Rendered {png_p}')

# Copy leaf photos as Листок 1 стр 1.jpg and Листок 1 стр 2.jpg
import shutil
shutil.copy('/home/fish/Documents/mathfuck/syncing/working/malmat/IMG_6295.JPG', os.path.join(media_dir, 'Листок 1 стр 1.jpg'))
shutil.copy('/home/fish/Documents/mathfuck/syncing/working/malmat/IMG_6296.JPG', os.path.join(media_dir, 'Листок 1 стр 2.jpg'))
print("Handout photos copied to media!")
