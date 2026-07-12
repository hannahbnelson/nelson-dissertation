# Using -c in the first command tricks latexmk into not running... Do it a second time to clean
latexmk subset.tex -pdf -bibtex-cond1 -recorder && latexmk -c
if [ -z "$1" ]; then
    echo "Not renaming subset.pdf!"
else
    mv subset.pdf $1.pdf
    echo "Renamed subset.pdf --> $1.pdf"
fi
