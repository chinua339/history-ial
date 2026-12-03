cd "$(dirname "$0")" && python3 template/assemble.py $1 && python3 template/render.py $1/$1.html $1/$1.pdf "$2" && pdfinfo $1/$1.pdf | grep Pages
