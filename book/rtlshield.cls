\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{rtlshield}[2026/11/22 v0.1 RTLShield AI Custom LuaLaTeX Book Class]

\LoadClass[11pt,a4paper,oneside]{book}

% Page geometry
\RequirePackage[a4paper,inner=28mm,outer=24mm,top=26mm,bottom=26mm,headheight=15pt]{geometry}
\RequirePackage{setspace}
\setstretch{1.2}
\emergencystretch=3em\relax

% Colors
\RequirePackage{xcolor}
\definecolor{rtlnavy}{HTML}{1B365D}
\definecolor{rtlslate}{HTML}{4A5568}
\definecolor{rtlteal}{HTML}{0D9488}
\definecolor{rtlamber}{HTML}{D97706}
\definecolor{rtltint}{HTML}{F1F5F9}

% Fonts and Multilingual Babel (Hebrew main, English + Arabic secondary with HarfBuzz)
\RequirePackage{fontspec}
\RequirePackage[bidi=basic,layout=tabular.graphics]{babel}
\babelprovide[import,main]{hebrew}
\babelprovide[import]{english}
\babelprovide[import]{arabic}

% Standard cross-platform/Windows TrueType font setup with explicit HarfBuzz shaping
\babelfont{rm}[Renderer=HarfBuzz,Language=Default]{David}
\babelfont{sf}[Renderer=HarfBuzz,Language=Default]{Arial}
\babelfont{tt}[Renderer=HarfBuzz,Language=Default]{Courier New}

\babelfont[hebrew]{rm}[Renderer=HarfBuzz,Script=Hebrew,Language=Default]{David}
\babelfont[hebrew]{sf}[Renderer=HarfBuzz,Script=Hebrew,Language=Default]{Arial}
\babelfont[hebrew]{tt}[Renderer=HarfBuzz,Script=Hebrew,Language=Default]{Courier New}

\babelfont[arabic]{rm}[Renderer=HarfBuzz,Script=Arabic,Language=Default]{Arial}
\babelfont[arabic]{sf}[Renderer=HarfBuzz,Script=Arabic,Language=Default]{Arial}
\babelfont[arabic]{tt}[Renderer=HarfBuzz,Script=Arabic,Language=Default]{Courier New}

\babelfont[english]{rm}[Renderer=HarfBuzz,Script=Latin,Language=Default]{Times New Roman}
\babelfont[english]{sf}[Renderer=HarfBuzz,Script=Latin,Language=Default]{Arial}
\babelfont[english]{tt}[Renderer=HarfBuzz,Script=Latin,Language=Default]{Consolas}

% Math, tables, graphics, TikZ, boxes, URLs, csquotes
\RequirePackage[autostyle=try]{csquotes}
\DeclareQuoteAlias{english}{hebrew}
\RequirePackage{amsmath,amssymb}
\RequirePackage{booktabs}
\RequirePackage{tabularx}
\RequirePackage{graphicx}
\RequirePackage{tikz}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,fit,backgrounds}
\RequirePackage[most]{tcolorbox}
\RequirePackage{xurl}
\def\UrlFont{\small\ttfamily}
\Urlmuskip=0mu\relax
\RequirePackage[hidelinks]{hyperref}

% Semantic helper for inline URLs in RTL text
\DeclareRobustCommand{\enurl}[1]{\foreignlanguage{english}{\url{#1}}}

% Headers & Footers
\RequirePackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[R]{\small\color{rtlslate}\nouppercase{\leftmark}}
\fancyhead[L]{\small\color{rtlnavy}\foreignlanguage{english}{RTLShield AI}}
\fancyfoot[C]{\small\color{rtlslate}\foreignlanguage{english}{\thepage}}
\renewcommand{\headrulewidth}{0.4pt}

% Semantic BiDi inline & block macros (explicit isolate + hyphenation suppression for technical tokens)
\DeclareRobustCommand{\en}[1]{\texorpdfstring{\leavevmode\foreignlanguage{english}{\hyphenpenalty=10000\exhyphenpenalty=10000 #1}}{#1}}
\DeclareRobustCommand{\ar}[1]{\texorpdfstring{\leavevmode\foreignlanguage{arabic}{#1}}{#1}}

\newenvironment{arabicsample}{%
  \begin{otherlanguage}{arabic}\sloppy%
}{%
  \par\end{otherlanguage}%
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

\newtcolorbox{promptbox}[2][]{%
  colback=rtltint,
  colframe=rtlnavy,
  coltitle=white,
  fonttitle=\bfseries,
  title={#2},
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
