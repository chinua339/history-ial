set -e
cd "$(dirname "$0")"
b(){ d=$(python3 gen/gen.py gen/s$1.py); ACCENT="#d62828" FTR_LEFT="$3 / READ · EXPLAIN · ARGUE" ./build.sh $d "$2" >/dev/null; echo "$d $(pdfinfo $d/$d.pdf | grep Pages | awk '{print $2}')"; }
b 12 "1.2 | Stalin in power, 1928–53" "THEME 1"
b 13 "1.3 | Reform, stability, stagnation and collapse, 1953–91" "THEME 1"
b 21 "2.1 | Towards a command economy, 1917–28" "THEME 2"
b 22 "2.2 | Industry and agriculture in the Stalin era" "THEME 2"
b 23 "2.3 | Changing priorities, 1953–91" "THEME 2"
b 31 "3.1 | Media, propaganda and religion" "THEME 3"
b 32 "3.2 | Secret police and opponents" "THEME 3"
b 33 "3.3 | The state and cultural change" "THEME 3"
b 41 "4.1 | Social security" "THEME 4"
b 42 "4.2 | Women and the family" "THEME 4"
b 43 "4.3 | Education and young people" "THEME 4"
