import sys
from pypdf import PdfReader, PdfWriter


def merge_pdfs(file1: str, file2: str, output: str = "merged.pdf") -> None:
    writer = PdfWriter()

    for path in [file1, file2]:
        reader = PdfReader(path)
        for page in reader.pages:
            writer.add_page(page)

    with open(output, "wb") as f:
        writer.write(f)

    print(f"Merged '{file1}' and '{file2}' into '{output}'")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python merge_pdfs.py <file1.pdf> <file2.pdf> [output.pdf]")
        sys.exit(1)

    output = sys.argv[3] if len(sys.argv) > 3 else "merged.pdf"
    merge_pdfs(sys.argv[1], sys.argv[2], output)
