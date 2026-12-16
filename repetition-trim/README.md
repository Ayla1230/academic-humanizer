# repetition-trim

A Claude skill that runs after every revision of a manuscript. It finds descriptive words and phrases
repeated more than needed (the same hedge or adverb in nearby sentences, stacked modifiers, redundant
pairs, phrases restated across sections, doubled words), deletes the ones whose removal changes nothing,
and then repairs the surrounding sentences so the passage flows again.

It never changes a number, citation, defined term, result, or hypothesis, and it does not move text
across paragraphs. Edits are sentence-level tracked changes.

## Install
Copy this folder (`repetition-trim/` in this repository) to `~/.claude/skills/repetition-trim/`. It is a
separate skill from academic-humanizer, kept in the same repository.

## Script
```
python3 scripts/find_repeats.py paper.txt --skip-before "INTRODUCTION"
python3 scripts/find_repeats.py new.txt --changed-from old.txt
```
Standard library only. It lists candidates; the skill decides what to delete.
