b=$1; mkdir -p ocr/$b
for p in $b/p-*.png; do n=$(basename $p .png); pg=$((10#${n#p-})); pdftoppm -r 130 -gray -f $pg -l $pg -png $b.pdf ocr/$b/$n; OMP_THREAD_LIMIT=1 tesseract ocr/$b/$n-*.png ocr/$b/$n -l eng --psm 6 >/dev/null 2>&1; rm -f ocr/$b/$n-*.png; done
