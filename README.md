# Rounds · Quiet Lake

![Quiet Lake card with a selected choice](preview.webp)

[Download Rounds.apkg](https://github.com/didinium129/ANKI/raw/refs/heads/main/Rounds.apkg) and import it in Anki via **File → Import**. Open **Rounds Starter** to try two biostatistics cards. To write your own, click **Add**, choose **Rounds | MCQ + Recall**, then choose your own deck. No add-on or internet connection is needed for review.

## Updating an existing Rounds note type

Reimporting the package can leave the old styling in place. In Anki Desktop, go to **Tools → Manage Note Types → Rounds | MCQ + Recall → Cards → Styling**. Save a copy of your old CSS if you customized it. Replace the Styling tab with all of [styling.css](styling.css) using GitHub's copy raw file button, then save. This applies to every card using this note type. Leave both templates and all fields unchanged.

The illustration is embedded in the long last line of the CSS. Copy that line too. The theme includes a night palette and switches to a single column on narrow screens.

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

## Reviewing

Tap a choice, change it if needed, and tap **Check choice**. Green marks the correct option. Red marks an incorrect selection. **Show Answer** opens the full answer and explanation. Expand **Review options** or **Source** as needed. Rate yourself with Anki's usual buttons. Checking a choice does not record a grade or save the selection. For free recall, try answering aloud before revealing the back.

## Manual setup in Anki Desktop

Skip this if you imported the package. In **Tools → Manage Note Types → Add**, clone Basic, name it Rounds, then open **Fields**. Rename Front to Question and Back to Answer. Add the remaining fields and reposition them in the order above. Open **Cards** and replace the entire contents of each tab with the corresponding file. Use GitHub's copy raw file button.

| Tab | File |
| --- | --- |
| Front Template | [front.html](front.html) |
| Back Template | [back.html](back.html) |
| Styling | [styling.css](styling.css) |

Choice checking uses JavaScript. If your client disables it, use Show Answer to compare the answer letter with the listed choices. The hint and source use native HTML disclosure controls.

## Rebuild

Install genanki with `python -m pip install genanki`, then run `python build.py` in this folder. This regenerates Rounds.apkg from the three templates and sample notes.
