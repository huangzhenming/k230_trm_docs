#!/bin/bash
# Build K230 TRM PDF from markdown chapters
# Usage: ./build/build_pdf.sh [output_filename]

set -e

# 切换到项目根目录
cd "$(dirname "$0")/.."

OUTPUT="${1:-dist/K230_TRM.pdf}"
CHAPTERS_DIR="src/chapters"
SOURCE_MD="src/K230_TRM.md"
BUILD_DIR="build"

echo "=== Step 0: Ensure Docker images exist ==="
docker image inspect k230-pandoc >/dev/null 2>&1 || docker build -t k230-pandoc -f "$BUILD_DIR/Dockerfile" "$BUILD_DIR"
docker image inspect k230-bookmark >/dev/null 2>&1 || docker build -f "$BUILD_DIR/Dockerfile.bookmark" -t k230-bookmark "$BUILD_DIR"

echo "=== Step 1: Split markdown into chapters ==="
python3 "$BUILD_DIR/split_chapters.py"

echo ""
echo "=== Step 2: Generate HTML with pandoc (via Docker) ==="
docker run --rm \
  -v "$(pwd):/data" \
  k230-pandoc \
  "$CHAPTERS_DIR"/*.md \
  -o /data/K230_TRM_temp.html \
  --standalone \
  --include-in-header="$BUILD_DIR/font-style.html" \
  --resource-path=/data

echo ""
echo "=== Step 3: Convert HTML to PDF ==="
mkdir -p "$(dirname "$OUTPUT")"
BROWSER=""
for b in chromium chromium-browser google-chrome google-chrome-stable; do
  if command -v "$b" >/dev/null 2>&1; then BROWSER="$b"; break; fi
done
if [ -z "$BROWSER" ]; then
  echo "ERROR: no chromium/chrome browser found" >&2
  exit 1
fi
echo "Using browser: $BROWSER"
"$BROWSER" --headless --disable-gpu --no-sandbox \
  --print-to-pdf="$OUTPUT" \
  --no-pdf-header-footer \
  K230_TRM_temp.html 2>&1 | grep -v "ERROR:google_apis\|ERROR:net" || true

echo ""
echo "=== Step 4: Add bookmarks using PyMuPDF (via Docker) ==="
docker run --rm \
  -v "$(pwd):/data" \
  k230-bookmark \
  -imd "$SOURCE_MD" \
  -ipdf "$OUTPUT" \
  -o "${OUTPUT%.pdf}_with_bookmarks.pdf"

echo ""
echo "=== Step 5: Cleanup ==="
rm -f K230_TRM_temp.html

echo ""
echo "=== Done! ==="
echo "PDF with bookmarks: ${OUTPUT%.pdf}_with_bookmarks.pdf"
ls -lh "${OUTPUT%.pdf}_with_bookmarks.pdf"