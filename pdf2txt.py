import sys, pathlib, io
import fitz  # pymupdf
import pytesseract
from PIL import Image

# Windows: раскомментируйте и поправьте путь
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out = src / "txt"
out.mkdir(exist_ok=True)

for pdf in sorted(src.glob("*.pdf")):
    doc = fitz.open(pdf)
    parts = []
    for i, page in enumerate(doc, 1):
        pix = page.get_pixmap(dpi=300)
        img = Image.open(io.BytesIO(pix.tobytes("png")))
        text = pytesseract.image_to_string(img, lang="rus+eng", config="--psm 6")
        parts.append(f"\n===== PAGE {i} =====\n{text}")
        print(f"{pdf.name}: {i}/{len(doc)}", flush=True)
    (out / (pdf.stem + ".txt")).write_text("".join(parts), encoding="utf-8")
print("done")