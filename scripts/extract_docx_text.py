from __future__ import annotations

import json
import sys
from pathlib import Path

from docx import Document


def extract_paragraphs(docx_path: Path) -> list[str]:
    document = Document(docx_path)
    lines: list[str] = []
    for paragraph in document.paragraphs:
        text = paragraph.text.strip()
        if text:
            lines.append(text)
    return lines


def main() -> int:
    if len(sys.argv) < 2:
        print("Uso: python scripts/extract_docx_text.py <carpeta-o-archivo>", file=sys.stderr)
        return 1

    target = Path(sys.argv[1])
    if not target.exists():
        print(f"No existe la ruta: {target}", file=sys.stderr)
        return 1

    files = [target] if target.is_file() else sorted(target.glob("*.docx"))
    payload = []
    for file_path in files:
        payload.append(
            {
                "file": str(file_path),
                "paragraphs": extract_paragraphs(file_path),
            }
        )

    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
