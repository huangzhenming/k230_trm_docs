#!/bin/bash
# Build K230 TRM PDF from markdown chapters
# Usage: ./build_pdf.sh [output_filename]

set -e

OUTPUT="${1:-K230_TRM.pdf}"
CHAPTERS_DIR="chapters"

echo "=== Step 1: Split markdown into chapters ==="
python3 split_chapters.py

echo ""
echo "=== Step 2: Generate HTML with pandoc (via Docker) ==="
docker run --rm \
  -v "$(pwd):/data" \
  k230-pandoc \
  "$CHAPTERS_DIR"/*.md \
  -o /data/K230_TRM_temp.html \
  --standalone \
  --include-in-header=font-style.html \
  --resource-path=/data

echo ""
echo "=== Step 3: Convert HTML to PDF using chromium ==="
chromium --headless --disable-gpu --no-sandbox \
  --print-to-pdf="$OUTPUT" \
  --no-pdf-header-footer \
  K230_TRM_temp.html 2>&1 | grep -v "ERROR:google_apis\|ERROR:net" || true

echo ""
echo "=== Step 4: Add bookmarks using PyMuPDF (via Docker) ==="
docker run --rm \
  -v "$(pwd):/data" \
  k230-bookmark \
  -imd K230_TRM.md \
  -ipdf "$OUTPUT" \
  -o "${OUTPUT%.pdf}_with_bookmarks.pdf"

echo ""
echo "=== Step 5: Cleanup ==="
rm -f K230_TRM_temp.html

echo ""
echo "=== Done! ==="
echo "PDF with bookmarks: ${OUTPUT%.pdf}_with_bookmarks.pdf"
ls -lh "${OUTPUT%.pdf}_with_bookmarks.pdf"