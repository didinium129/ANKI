"""Run with Python 3 and genanki installed."""
from pathlib import Path
import genanki

base = Path(__file__).resolve().parent
def read(name):
    return (base / name).read_text(encoding='utf-8')

fields = 'Question A B C D Answer Hint Explanation Topic Source'.split()
model = genanki.Model(1893743261, 'Rounds | Autumn Lake',
    fields=[dict(name=f) for f in fields],
    templates=[dict(name='Review', qfmt=read('front.html'), afmt=read('back.html'))],
    css=read('styling.css'))
deck = genanki.Deck(1893743262, 'Rounds – Autumn Lake')
examples = [
    ['A study enrolled 80 participants. Of these, 20 completed all visits. What percentage completed the study?',
     '15%', '20%', '25%', '40%', 'C', 'What fraction of 80 is 20?',
     'Divide 20 by 80 to get 0.25. Multiply by 100 to get 25%. The count alone does not give the percentage.',
     'Biostatistics', 'Practice data · 20 of 80 participants'],
    ['In a sorted set of five distinct observations, which position gives the median?',
     '', '', '', '', 'The third observation.', 'Count from each end.',
     'Two values fall below the third observation and two fall above it.', 'Biostatistics', '']]
for i, row in enumerate(examples):
    deck.add_note(genanki.Note(model=model, fields=row, guid=genanki.guid_for('rounds-autumn-v1', i)))
genanki.Package(deck).write_to_file(str(base / 'Rounds.apkg'))
