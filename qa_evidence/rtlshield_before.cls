\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{rtlshield}[2026/11/22 v0.1 RTLShield AI Custom LuaLaTeX Book Class]

\LoadClass[11pt,a4paper,oneside]{book}

% Page geometry
\RequirePackage[a4paper,inner=28mm,outer=24mm,top=26mm,bottom=26mm,headheight=15pt]{geometry}
\RequirePackage{setspace}
\setstretch{1.2}

% Colors
\RequirePackage{xcolor}
\definecolor{rtlnavy}{HTML}{1B365D}
\definecolor{rtlslate}{HTML}{4A5568}
\definecolor{rtlteal}{HTML}{0D9488}
\definecolor{rtltint}{HTML}{F1F5F9}

% Fonts and Multilingual Babel (Hebrew main, English + Arabic secondary with HarfBuzz)
\RequirePackage{fontspec}
\RequirePackage[bidi=basic,layout=tabular.graphics]{babel}
\babelprovide[import,main]{hebrew}
\babelprovide[import]{english}
\babelprovide[import]{arabic}

% Standard cross-platform/Windows TrueType font setup with explicit HarfBuzz shaping
\babelfont{rm}[Renderer=HarfBuzz]{Times New Roman}
\babelfont{sf}[Renderer=HarfBuzz]{Arial}
\babelfont{tt}[Renderer=HarfBuzz]{Courier New}

\babelfont[hebrew]{rm}[Renderer=HarfBuzz,Script=Hebrew,Language=Hebrew]{David}
\babelfont[hebrew]{sf}[Renderer=HarfBuzz,Script=Hebrew,Language=Hebrew]{Arial}
\babelfont[hebrew]{tt}[Renderer=HarfBuzz,Script=Hebrew,Language=Hebrew]{Courier New}

\babelfont[arabic]{rm}[Renderer=HarfBuzz,Script=Arabic,Language=Arabic]{Arial}
\babelfont[arabic]{sf}[Renderer=HarfBuzz,Script=Arabic,Language=Arabic]{Arial}
\babelfont[arabic]{tt}[Renderer=HarfBuzz,Script=Arabic,Language=Arabic]{Courier New}

\babelfont[english]{rm}[Renderer=HarfBuzz,Script=Latin,Language=English]{Times New Roman}
\babelfont[english]{sf}[Renderer=HarfBuzz,Script=Latin,Language=English]{Arial}
\babelfont[english]{tt}[Renderer=HarfBuzz,Script=Latin,Language=English]{Consolas}

% Math, tables, graphics, TikZ, boxes, URLs
\RequirePackage{amsmath,amssymb}
\RequirePackage{booktabs}
\RequirePackage{tabularx}
\RequirePackage{graphicx}
\RequirePackage{tikz}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,fit,backgrounds}
\RequirePackage[most]{tcolorbox}
\RequirePackage{url}
\RequirePackage[hidelinks]{hyperref}

% Headers & Footers
\RequirePackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[R]{\small\color{rtlslate}\nouppercase{\leftmark}}
\fancyhead[L]{\small\color{rtlnavy}\foreignlanguage{english}{RTLShield AI}}
\fancyfoot[C]{\small\color{rtlslate}\foreignlanguage{english}{\thepage}}
\renewcommand{\headrulewidth}{0.4pt}

% Semantic BiDi inline & block macros
\newcommand{\en}[1]{\foreignlanguage{english}{#1}}
\newcommand{\ar}[1]{\foreignlanguage{arabic}{#1}}

\newenvironment{arabicsample}{%
  \begin{otherlanguage}{arabic}%
}{%
  \end{otherlanguage}%
}

\newtcolorbox{ltrcode}[1][]{%
  colback=rtltint,
  colframe=rtlslate,
  boxrule=0.5pt,
  arc=2mm,
  left=3mm,right=3mm,top=2mm,bottom=2mm,
  before upper={\begin{otherlanguage}{english}\ttfamily\small},
  after upper={\end{otherlanguage}},
  #1
}

\newtcolorbox{promptbox}[1][Prompt]{%
  colback=rtltint,
  colframe=rtlnavy,
  coltitle=white,
  fonttitle=\bfseries,
  title={#1},
  boxrule=0.6pt,
  arc=2mm,
  #1
}

\newtcolorbox{qafinding}[2][Minor]{%
  colback=rtltint,
  colframe=rtlteal,
  coltitle=white,
  fonttitle=\bfseries,
  title={\foreignlanguage{english}{QA Finding: #2 (#1)}},
  boxrule=0.6pt,
  arc=2mm
}

\endinput
