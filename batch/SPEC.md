# Task: write new entries for an English–Bangla IELTS vocabulary dictionary

The dictionary (/home/claude/work/index.html — read-only, do NOT edit it) is a book for a Bangladeshi learner aiming at Academic IELTS Band 8+.
The letter A is considered complete; your job is to bring your assigned letters up to the same density and pattern.

## What kind of words (the "A pattern")
The A section mixes four kinds of words — match this mix:
1. Academic Word List / academic vocabulary (e.g. allocate, ambiguous, assess, attribute)
2. Advanced Band 8+ words useful for writing (e.g. abstruse, adroit, acrimonious, ameliorate)
3. Everyday IELTS topic words useful in Speaking/Writing (e.g. accident, airline, afraid, appetite, applause)
4. Science, environment, health, society words that appear in Reading passages (e.g. aquifer, alluvial, asbestos, antibody)
Band mix roughly: Band 6 ≈ 32%, Band 7 ≈ 41%, Band 8 ≈ 27%.
Skip very basic words (A1–A2 level like "big", "go", "cat"), slang, and obscure archaic words nobody uses.
Look at the A list (grep the existing_words.txt for lines starting with "a") to calibrate.

## Hard rules (the owner insists on these)
- NO duplicates: never add a word that already exists as a headword/phrase OR as an "Other form" of an existing word.
  The full list is in /home/claude/work/batch/existing_words.txt (headwords, then "form -> headword" lines).
- One word per word family: e.g. if "beneficial" exists, do not add "benefit" (unless the meaning is genuinely distinct). Put other family members in the forms list instead of separate entries.
- Forms list ("Other forms") contains ONLY real suffix forms of the same word (plurals, -ed/-ing, -ly, -tion, -ness, -er...). Never prefixed words (un-, dis-, in-, re-, bio-...). Forms must not collide with existing words either.
- EVERY common meaning of the word must be a separate sense, each with its own example sentence. No duplicate examples anywhere.
- Examples: natural, IELTS-flavoured sentences (education, environment, technology, society, Bangladesh context welcome), British spelling.
- Bangla pronunciation in Bangla script (e.g. "ট্রায়াল"), IPA British (e.g. "/ˈtraɪəl/"), Bangla meaning in proper Bangla script.
- synonyms / antonyms: comma-separated strings, use "—" when none.
- Only words starting with your assigned letters. Single words mainly; well-known compounds allowed (e.g. "by-product").

## Format (Python file defining N)
Each entry: (word, band, bangla_pron, ipa, topics, synonyms, antonyms, [forms], [senses])
- band: "6", "7" or "8"  (8 means 8+)
- topics: "" if none, else pairs like "t2 t2.1" or "t2 t2.1 t5 t5.3" (max 2 topics) — ids from /home/claude/work/batch/topics.txt. Tag only when the word clearly belongs to that subtopic.
- senses: list of (pos, english_definition, bangla_meaning, example) with pos in "n","v","adj","adv".
See /home/claude/work/batch/sample_entries.txt for exact format. Use double quotes; escape properly; the file must import with Python.

## Procedure
1. Read SPEC, sample_entries.txt, topics.txt and the existing words for your letters.
2. Make a candidate list for each letter (aim for the target counts below; quality over quantity, at least ~80% of target).
3. Write entries into part files /home/claude/work/batch/new_<GROUP>_<n>.py (each defining N = [...]), about 40–60 entries per part file, so nothing is lost if you stop.
4. After each part file run: python3 /home/claude/work/batch/check.py <file>   and fix every problem it reports (it checks duplicates against the dictionary, inside the file, example duplicates, bands, topics, Bangla script). Also make sure the same word does not appear in two of your part files.
5. Final answer: one line per part file with its entry count and "0 problems", plus the total. Do not edit any other file.
