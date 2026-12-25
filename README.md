# Parsha Who Am I?

A weekly Shabbos-table guessing game for children and families.

Latest: [Vayechi - December 26, 2026](weeks/2026-12-26-vayechi/Vayechi_Who_Am_I.pdf). Build with `python scripts/build_vayechi.py`.

Previous: [Vayigash - December 19, 2026](weeks/2026-12-19-vayigash/Vayigash_Who_Am_I.pdf). Build with `python scripts/build_vayigash.py`.

Previous: [Miketz - December 12, 2026](weeks/2026-12-12-miketz/Miketz_Who_Am_I.pdf). Build with `python scripts/build_miketz.py`.

Previous: [Vayeishev - December 5, 2026](weeks/2026-12-05-vayeishev/Vayeishev_Who_Am_I.pdf). Build with `python scripts/build_vayeishev.py`.

## Print

For revised and future editions, use two separate US Letter sheets, printed single-sided:
- Page 1: parent-hosted Who Am I game, with a compact parent answer key.
- Page 2: standalone kids-only acting page. Give it directly to the children without the parents reading it. Children act; parents guess. Do not duplicate these prompts, scripts or their answers on the parent page.

Use three short silent charades as warm-ups, followed by one larger scene built around a central setpiece of the parsha. Give the main scene two-child casting, four or five clear action beats, optional short dialogue, and costume/prop suggestions using household items with no preparation required. Keep names out of spoken lines so parents can guess the scene and characters. Label invented or simplified dialogue as an adaptation, and record the Torah source. Allow a fully mimed version. An older reader can quietly help a younger actor; provide role-switch instructions where needed. The page must work without a parent explaining the secret prompts. Keep the whole kids' activity on its own printable page. Omit Catch the Grown-Up: it was judged too simplistic. Keep humor in natural clues and charades.

The archived Toldos, Vayeitzei and Vayishlach PDFs retain their original double-sided format.

| Parsha | Revised edition for reuse | Original |
| --- | --- | --- |
| Toldos | [Revised PDF](weeks/2026-11-14-toldos/revised/Toldos_Revised.pdf) | [Original](weeks/2026-11-14-toldos/Toldos_Who_Am_I.pdf) |
| Vayeitzei | [Revised PDF](weeks/2026-11-21-vayeitzei/revised/Vayeitzei_Revised.pdf) | [Original](weeks/2026-11-21-vayeitzei/Vayeitzei_Who_Am_I.pdf) |
| Vayishlach | [Revised PDF](weeks/2026-11-28-vayishlach/revised/Vayishlach_Revised.pdf) | [Original](weeks/2026-11-28-vayishlach/Vayishlach_Who_Am_I.pdf) |

## Feedback and revision cycle

After feedback, update both future guidance and the affected prior editions. Apply general format or gameplay lessons across earlier sheets where relevant. Keep original printed copies for comparison; place the current improved edition and editable content in each week's `revised/` directory. Record changes and distinguish revisions from play-tested improvements. Link the revised edition as the preferred version for next year. Reusable PDFs show the parsha and revision date rather than an obsolete Shabbos date.

Build all revised editions with `python scripts/build_revisions.py`. Existing individual builders reproduce original editions only. Render and visually inspect every revised page before publishing.

## Editorial approach

Prepare every sheet in two separate passes. Do not begin by inventing riddles.

### Pass 1: What should children remember?

- Map the parsha's key storylines, messages, facts, people, places and important numbers.
- Make two age-level learning outlines: approximately ages 5-6 and ages 10-11. These are audience levels, not personal information about particular children.
- For the younger level, prioritize concrete events, central characters, sequence and accessible lessons. For the older level, add motivations, connections, consequences and meaningful details.
- Choose answers because they teach or recall something worthwhile. Cover the main storylines rather than repeatedly circling one scene.
- Record what each planned question reinforces and its Torah source. Distinguish the text from Rashi/Midrash and from an interpretive discussion.
- Keep familiar answers welcome. Getting most answers right is compatible with good learning and good play.

### Pass 2: Does this work as a game?

- Build the guessing game around the selected learning content, then read each riddle aloud as a player would hear it.
- Test clue 1 in the context of the named parsha: does it instantly identify the answer? If so, revise it. Vayishlach #1 ('I had been away for a long time') failed this test in actual play even though it sounded broad in isolation. Require multiple plausible candidates within that week's parsha, not merely across the whole Torah.
- Give opening clues several plausible possibilities without making them empty, arbitrary or misleading.
- Each later clue must add useful information. A clue that only repeats an earlier fact or exists to fill a slot should be rewritten.
- Preserve suspense and a satisfying deduction. Working default: clues become more revealing within a riddle; challenge can increase across rounds. The newest feedback asks for a stronger difficulty progression but does not unambiguously specify reversing the clue order.
- Never state the answer in the final clue. Avoid first-letter hints by default.
- Read abstract-answer clues aloud and rewrite awkward constructions such as 'You can do me.' Prefer natural descriptions of the action or situation.
- Reject forced personification, unnatural phrasing, unsupported claims and obscure trivia used merely to make a question harder.
- Do not force every learning point into Who Am I. Use a short sequence, acting or discussion prompt when it fits better.
- Check that the final clues support one fair answer, and accept reasonable equivalent answers.
- Review the whole game for variety, fun, competition and a fair chance for both age levels. Do not equate a high correct-answer rate with insufficient difficulty.

Read one clue at a time and pause. Let the child whose turn it is guess first. Easy uses short, concrete language; medium and hard add inference and detail. Keep original print editions for comparison, revise the affected previous sheets, and carry lessons into future sheets.

Before rendering, retain a short content outline and a gameplay review alongside each new week's editable source.

## Build

Requires Python 3, ReportLab, pypdf and DejaVu Sans fonts (Debian package fonts-dejavu-core).

```sh
python -m pip install -r requirements.txt
python scripts/build_vayeitzei.py
python scripts/build_toldos.py
```

Vayeitzei's editable questions and answers are in `weeks/2026-11-21-vayeitzei/content.json`.
Toldos retains the original builder and extracted JSON content for reference.
The PDFs in this public repository omit children's names and ages; the personalized print copies remain separate.

For a new week: verify the Shabbos date/parsha, create a dated folder, complete the learning-content pass and gameplay pass, write the content, adapt the builder, render both pages, inspect for overflow and legibility, update this index and record family feedback.
