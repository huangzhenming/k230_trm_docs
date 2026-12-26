# k230_trm_docs

K230 Technical Reference Manual, written in markdown and built to PDF.

## Repository layout

```
src/      source markdown (K230_TRM.md; chapters/ is generated, do not edit)
build/    build tooling (Dockerfiles, build_pdf.sh, split_chapters.py,
          add_bookmark.py, font-style.html)
docs/     this documentation + the original reference PDF (comparison baseline)
dist/     build output (gitignored)
pictures/ image assets
```

## Build the PDF

Requires Docker and Chromium. See [BUILD_GUIDE.md](BUILD_GUIDE.md) for details.

```bash
# one-time: build the Docker images
cd build
docker build -t k230-pandoc .
docker build -f Dockerfile.bookmark -t k230-bookmark .

# from the repo root: generate dist/K230_TRM.pdf + dist/K230_TRM_with_bookmarks.pdf
./build/build_pdf.sh
```

## Editing the manual

1. Edit `src/K230_TRM.md`.
2. Update the version number, release date, and revision history in the preface.
3. Run `./build/build_pdf.sh` to rebuild the PDF.

The build splits `src/K230_TRM.md` into chapters, renders it to PDF with
pandoc + Chromium (using the Liberation Sans / Arial-compatible font), then
adds sidebar bookmarks with PyMuPDF.

> Note: the historical VS Code "Markdown PDF" workflow is superseded by the
> Docker-based build above, which supports the multi-chapter layout and
> reproducible fonts.