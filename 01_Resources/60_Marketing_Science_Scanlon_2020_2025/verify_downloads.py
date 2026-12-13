"""Check PDF structure and title correspondence; do not infer substantive reading."""
import hashlib
import json
import logging
import re
import unicodedata
from pathlib import Path

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)
BASE = Path(__file__).resolve().parent


def words(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return set(re.findall(r"[a-z]{3,}", text.lower()))


def main():
    path = BASE / "inventory.json"
    doc = json.loads(path.read_text())
    for row in doc["records"]:
        if not row.get("local_path", "").endswith(".pdf"):
            continue
        source = BASE / row["local_path"]
        if not source.exists():
            row["file_verification"] = {"identity_status": "local_file_missing"}
            row["download_status"] = "local_file_missing"
            print(row["id"], "local_file_missing", flush=True)
            continue
        data = source.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        result = {"pdf_signature": data.startswith(b"%PDF-"),
                  "sha256_matches": digest == row["sha256"],
                  "checked_sha256": digest}
        try:
            reader = PdfReader(source)
            result["pages"] = len(reader.pages)
            text = " ".join(page.extract_text() or "" for page in reader.pages[:3])
            title = words(row["title"])
            score = len(title & words(text)) / max(1, len(title))
            result["title_token_coverage"] = round(score, 3)
            result["identity_status"] = "title_text_corresponds" if score >= .8 else "requires_visual_or_manual_check"
            print(row["id"], result["pages"], result["identity_status"], round(score, 3), flush=True)
        except Exception as exc:
            result["identity_status"] = "extraction_failed_requires_manual_check"
            result["error"] = type(exc).__name__
            print(row["id"], result["identity_status"], flush=True)
        previous = row.get("file_verification", {})
        if (previous.get("manual_check") and
                previous.get("checked_sha256") == digest and result["sha256_matches"]):
            result["manual_check"] = previous["manual_check"]
            result["identity_status"] = previous["identity_status"]
        row["file_verification"] = result
        matched = result["identity_status"] == "title_text_corresponds" or bool(result.get("manual_check"))
        row["download_status"] = (
            "downloaded_pdf" if matched and result["pdf_signature"] and result["sha256_matches"]
            else "downloaded_pdf_requires_review"
        )
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
