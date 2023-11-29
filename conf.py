# -*- coding: utf-8 -*-
import os, sys

markdown_name = "Home.md"
name = "YavaConf_2023"
latex_name = name + ".tex"

os.system("pandoc -f markdown -t latex %s --highlight-style pygments -o %s" % (markdown_name, latex_name))

with open(latex_name, "r") as latex_file:
        latex_content = latex_file.read()

latex_content = """
\\documentclass[10pt,a4paper]{article}
\\usepackage{graphicx}
\\usepackage{hyperref}
\\usepackage{wallpaper}
\\usepackage[margin=1in]{geometry}
\\usepackage{color}
\\begin{document}
\\begin{titlepage}
\\begin{center}

\\LRCornerWallPaper{0.5}{STP_PP.png}
    \\vspace*{1cm}
    \\vspace*{1cm}
    \\Huge
    \\textbf{STP v2.0}

    \\vspace{0.5cm}
    \\textbf{YavaConf 2023}
    \\vspace{0.5cm}
    \\Huge
    User Manual
        
   \\vspace{1.5cm}
    \\Huge
   \\textbf{SRPOL}

   \\vspace{0.8cm}

    \\includegraphics{STP.png}
 
\\end{center}
\\end{titlepage}
%s
\\end{document}
""" % (latex_content)

with open(latex_name, "w") as latex_file:
        latex_file.write(latex_content)

os.system("pdflatex %s" % (latex_name))
