#!/bin/sh
# Lists every chapter and appendix with its status marker and word count.
cd "$(dirname "$0")/.." || exit 1
for f in chapters/*.tex appendices/*.tex; do
  st=$(sed -n '1s/^% STATUS: //p' "$f")
  wc=$(sed 's/\\[a-zA-Z]*//g' "$f" | wc -w)
  printf '%-8s %6s  %s\n' "$st" "$wc" "$f"
done
