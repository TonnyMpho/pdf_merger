import argparse
import sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter


def merge(input_files: list[str], output_file: str) -> None:
    writer = PdfWriter()
    pages = 0

    for pdf_path in input_files:
        path = Path(pdf_path)

        if not path.exists():
            print(f" [ERROR] File not found: {pdf_path}", file=sys.stderr)
            sys.exit(1)

        if path.suffix.lower() != ".pdf":
            print(f" [WARNING] Skiping non-PDF file: {pdf_path}", file=sys.stderr)
            continue

        reader = PdfReader(str(path))
        num_pages = len(reader.pages)

        print(f" ADDING '{path.name}' ({num_pages} page{'s' if num_pages != 1 else ''})")

        for page in reader.pages:
            writer.add_page(page)

        pages += num_pages

    if pages == 0:
        print("No pages were added. Check your your input files.", file=sys.stderr)
        sys.exit(1)

    with open(output_file, "wb") as out_file:
        writer.write(out_file)

    print(f"\nDone! Merged {pages} pages into '{output_file}'")



def main():
    parser = argparse.ArgumentParser(description="Merge multiple PDF files into one.")
    parser.add_argument("files", nargs="+", help="PDF files to merge, in order")
    parser.add_argument(
            "-o", "--output", default="merged.pdf",
            help="Output file name (default: merged.pdf)")

    args = parser.parse_args()

    print(f"Merging {len(args.files)} file(s) -> '{args.output}'")
    merge(args.files, args.output)


if __name__ == "__main__":
    main()
