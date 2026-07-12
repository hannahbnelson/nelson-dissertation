# Using -c in the first command tricks latexmk into not running... Do it a second time to clean
latexmk thesis.tex -pdf -bibtex-cond1 -recorder && latexmk -c
