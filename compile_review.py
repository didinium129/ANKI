"""Build the cumulative review deck. Run python -m pip install genanki first."""
from pathlib import Path
import argparse
import hashlib
import json
import html
import re
import tempfile
import unicodedata
import genanki

ROOT = Path(__file__).resolve().parent
NAME = "Comprehensive Exam Review"
FIELDS = "Question A B C D Answer Hint Explanation Topic Source".split()
HEADER = "\t".join(FIELDS)
MODEL_ID, DECK_ID = 1893743281, 1893743282
COMPACT = """
.rounds .options { gap:5px !important; }
.rounds .options button {
  margin:0 !important; padding:5px 10px !important;
  min-height:36px !important; box-shadow:none !important;
}
.rounds .options kbd { display:none !important; }
"""

# Preserve existing Anki note identities for stems revised to use EXCEPT.
ORIGINAL_STEMS = {
    'all of the following can cause predominantly distributive shock except which condition?':
        'which of the following is the exception among causes of predominantly distributive shock?',
    'the original qsofa bedside criteria include all of the following except which variable?':
        'which variable is absent from the three original qsofa bedside criteria?',
    'typical findings in a superficial partial-thickness burn include all except which feature?':
        'which finding is the exception among features of a superficial partial-thickness burn?',
    'features of a classic direct inguinal hernia include all except which finding?':
        'which feature is the exception for a classic direct inguinal hernia?',
    'the classic borchardt triad of acute gastric volvulus includes all except which finding?':
        'which finding is the exception in the classic borchardt triad of acute gastric volvulus?',
    'features of typical uncomplicated focal nodular hyperplasia include all except which finding?':
        'which finding is the exception among typical features of uncomplicated focal nodular hyperplasia of the liver?',
    'diagnostic criteria for acute pancreatitis include all except which finding?':
        'which is the exception among the three standard criteria used to diagnose acute pancreatitis?',
}

def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())

def markup(text):
    # Only permit explicit line breaks. Everything else is plain text.
    return html.escape(text, quote=False).replace("&lt;br&gt;", "<br>")

def questions(directory):
    seen = {}
    for path in sorted(directory.glob("*.txt")):
        lines = path.read_text(encoding="utf-8-sig").splitlines()
        if not lines or lines[0] != HEADER:
            raise ValueError(f"{path} needs the exact ten-column tab-separated header")
        if not any(line.strip() for line in lines[1:]):
            raise ValueError(f"{path} has no questions")
        for number, line in enumerate(lines[1:], 2):
            if not line.strip():
                continue
            where = f"{path.name} line {number}"
            row = [field.strip() for field in line.split("\t")]
            if len(row) != len(FIELDS):
                raise ValueError(f"{where} needs 10 tab-separated fields, got {len(row)}")
            for label, value in zip(FIELDS, row):
                if not value.replace("<br>", "").strip():
                    raise ValueError(f"{where} has an empty {label}")
                if re.search(r"\[(?:sound|anki:play):", value, re.I):
                    raise ValueError(f"{where} contains unsupported media")
            if row[5] not in ("A", "B", "C", "D"):
                raise ValueError(f"{where} needs a single capital answer letter A–D")
            if len({normalize(v) for v in row[1:5]}) != 4:
                raise ValueError(f"{where} contains repeated choices")
            stem = normalize(row[0])
            identity = ORIGINAL_STEMS.get(stem, stem)
            if identity in seen:
                raise ValueError(f"{where} repeats the question in {seen[identity]}")
            seen[identity] = where
            yield path.stem, identity, row

def build(directory, output):
    def read(name):
        return (ROOT / name).read_text(encoding="utf-8")
    model = genanki.Model(
        MODEL_ID, NAME + " | Autumn Lake",
        fields=[dict(name=field) for field in FIELDS],
        templates=[dict(name="Review", qfmt=read("front.html"), afmt=read("back.html"))],
        css=read("styling.css") + COMPACT)
    deck = genanki.Deck(DECK_ID, NAME)
    # Retain scheduled notes when a previously released question is rewritten.
    id_file = ROOT / "review" / "note_ids.json"
    saved_ids = json.loads(id_file.read_text(encoding="utf-8")) if id_file.exists() else {}
    seen_guids = set()
    count = 0
    for batch, identity, row in questions(directory):
        tag = re.sub(r"[^\w-]+", "_", batch).strip("_") or "Review"
        digest = hashlib.sha256(normalize(row[0]).encode("utf-8")).hexdigest()
        guid = saved_ids.get(digest, genanki.guid_for("compre-review-v1", identity))
        if guid in seen_guids:
            raise ValueError(f"Duplicate note identity in {batch}")
        seen_guids.add(guid)
        deck.add_note(genanki.Note(
            model=model, fields=[markup(v) for v in row],
            tags=["Compre::" + tag],
            guid=guid))
        count += 1
    if not count:
        raise ValueError(f"No question files found in {directory}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        package = Path(tmp) / "review.apkg"
        genanki.Package(deck).write_to_file(str(package))
        package.replace(output)
    print(f"Built {count} cards in {output}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "review" / "questions")
    parser.add_argument("--output", type=Path, default=ROOT / "Comprehensive-Exam-Review.apkg")
    args = parser.parse_args()
    try:
        build(args.input, args.output)
    except (ValueError, OSError) as error:
        parser.error(str(error))
