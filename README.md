# k230_trm_docs

## Getting started

This repository contains the technical reference manual for the K230 product. The technical reference manual is written in markdown and is converted to a PDF file using the markdown preview enhanced plugin in VS Code.

## VS Code plugin dependencies

- markdownlint
- markdown preview enhanced
- markdown all in one
- markdown preview github styling
- markdown priview mermaid support
  
## Development

1. Clone the repository
1. Open the repository in VS Code
1. Modify the k230_trm.md file
1. Fix all makrdownlint errors before your commit

## How to release as PDF format

1. Correct the version number and release date in the preface section of the k230_trm.md file
1. Update the change log in the k230_trm.md file
1. Right click on the k230_trm.md file and select "Markdown PDF: Export(pdf)", then new pdf file will be created in the same directory with the name "k230_trm.pdf"
1. execute the following command to add bookmarks to the PDF file

   ```bash
   python add_bookmarks.py -imd K230_TRM.md  -ipdf K230_TRM.pdf -o k230_trm_vx.x.x_datecode.pdf
   ```

   where x.x.x is the version number and datecode is the release date
