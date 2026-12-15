# Rounds · Autumn Lake

![Autumn Lake card with a selected choice](preview.webp)

[Download Rounds.apkg](https://github.com/didinium129/ANKI/raw/refs/heads/main/Rounds.apkg) and import it in Anki via **File → Import**. Open **Rounds – Autumn Lake** to try two biostatistics cards. To write your own, click **Add**, choose **Rounds | Autumn Lake**, then choose your own deck. No add-on or internet connection is needed for review.

## Play a round

Tap an answer or use the keyboard shortcuts below. Shortcut labels stay hidden on the card. On a standard US keyboard the four keys sit together on the right side.

| Choice | A | B | C | D |
| --- | --- | --- | --- | --- |
| Key | `P` | `[` | `]` | `\` |

1. Press a key once to select. Gold shows your pick. Choose another key to change it.
2. Press the same key again or click **Check choice**. Green with a check marks the answer. A wrong pick turns red. The stars celebrate a correct pick.
3. Use Anki’s **Show Answer** to see the explanation and rate yourself as usual. You can also flip directly without checking.

Only unmodified shortcut keys are handled. Holding a key does not submit. The shortcuts are inactive on the back and on free recall cards. If another app or add-on captures a shortcut, click or tap the choice. This game does not save a separate score or assign grades.

Short choices share a compact 320 px column. Long choices expand the column up to 560 px, then wrap. Both widths shrink to fit smaller screens. Select **Hint** when you need a clue. For free recall, think of the answer before flipping.

## Updating Autumn Lake

In Anki Desktop, open **Tools → Manage Note Types → Rounds | Autumn Lake → Cards**. For the compact answer bars, replace **Styling** with all of [styling.css](styling.css), including the last line, and save. If your version still displays shortcut labels, also replace **Front Template** with [front.html](front.html). Leave the back and fields unchanged.

## Already using Quiet Lake?

Autumn Lake installs alongside the previous version as a separate note type with the same ten fields and its own two demo notes. Existing cards keep their theme. To update the previous note type in place, save a copy of any customizations and replace all three tabs under **Tools → Manage Note Types → Rounds | MCQ + Recall → Cards** with the files listed below. This affects every card using that note type. Include the full last line of the CSS for the offline illustration.

## Fields in order

| Field | Multiple choice | Free recall |
| --- | --- | --- |
| Question | What is 20 out of 80 as a percentage? | What is the median of 1, 3, 9? |
| A | 15% | Leave blank |
| B | 20% | Leave blank |
| C | 25% | Leave blank |
| D | 40% | Leave blank |
| Answer | C | 3 |
| Hint | Simplify the fraction. | Look for the middle value. |
| Explanation | 20/80 = 0.25 = 25%. | The sorted list has one value on either side of 3. |
| Topic | Biostatistics | Biostatistics |
| Source | Optional reference or link | Optional reference or link |

Only Question and Answer are always required. For MCQs fill A and B, optionally C and D, and put just the correct letter in Answer. Leave unused fields completely empty. Use the Explanation field for reasoning and why other choices are wrong.

## Manual setup in Anki Desktop

Skip this if you imported the package. In **Tools → Manage Note Types → Add**, clone Basic, name it Rounds | Autumn Lake, then open **Fields**. Rename Front to Question and Back to Answer. Add the remaining fields and reposition them in the order above. Open **Cards** and replace the entire contents of each tab with the corresponding file. Use GitHub's copy raw file button.

| Tab | File |
| --- | --- |
| Front Template | [front.html](front.html) |
| Back Template | [back.html](back.html) |
| Styling | [styling.css](styling.css) |

Choice checking uses JavaScript. If your client disables it, use Show Answer to compare the answer letter with the listed choices. The hint and source use native HTML disclosure controls.

## Rebuild

Install genanki with `python -m pip install genanki`, then run `python build.py` in this folder. This regenerates Rounds.apkg from the three templates and sample notes.
