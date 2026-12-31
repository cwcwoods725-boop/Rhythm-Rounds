# Rhythm Rounds production guide

How episodes are written, rendered and published. Scheduled runs follow this file.

## Setup in a fresh container
```
git clone https://github.com/cwcwoods725-boop/Rhythm-Rounds.git && cd Rhythm-Rounds
bash tools/setup.sh          # voice model (~350 MB from GitHub releases) + Python deps
```

## Listener
A practicing academic cardiac electrophysiologist who listens while driving. Expert in EP, so skip
basics of the field, but he wants every symbol, variable and abbreviation defined in plain words the
first time it appears in an episode (say what R, tau, V/cm, NNT, HR etc. mean and what the number
implies). No figures or tables can be seen: describe them in words and say what matters.

## Script format
- Plain text, one line per turn: `A: ...` is Ben (host), `B: ...` is Nora (co-host). Lines starting
  with `#` are ignored. Nothing else in the file.
- Speaking rate is ~150 words per minute.
  - Weekly roundup: 3,000–4,500 words (20–30 minutes).
  - Series episode: 4,000–4,600 words (27–31 minutes).
- Conversational, two people who both know EP: questions, pushback, "so in practice that means".
  Short turns mostly; no reading of lists.

## Pronunciation rules (the voice model is literal)
- Any ALL-CAPS token of 2–6 letters is spelled out letter by letter automatically (AF → "eh ef").
  Good for AF, VT, ICD, CRT, LBBAP, PVI, HRS, ESC.
- Acronyms said as words must be written in Title case: Advent, Admire, Singleshot, Disrupt, Ice,
  Capla, Ocean, Champion, Eastnet... Never write them in caps.
- Write decimals and ranges in words: "one point one percent", "two to three millimeters".
  Whole numbers and years as digits are fine. Write units in words (milliseconds, volts per centimeter).
- Avoid symbols other than %: write "less than", "greater than", "plus or minus", "versus".
- Greek letters in words (tau, beta). Hazard ratio: say "hazard ratio point seven two".

## Content rules
- Every number comes from the source text you fetched in this run. Never fill numbers from memory.
  After writing, re-check each number, trial name and recommendation class against the source.
- Name funding and conflicts plainly when they matter (industry-funded supplements, sponsor trials).
- For guidelines: say the class of recommendation and level of evidence for key recommendations,
  what changed from the prior version, and where US and European documents disagree.
- Each episode: a cold open (why this matters), the substance, a "what changes Monday" practical
  segment, and a rapid-fire recap of the 5–8 points to remember.

## Kinds of episodes
- **Weekly roundup** (every Monday): the week's important arrhythmia papers. Lead with guidelines and
  major RCTs, then notable reviews and studies. For each: what was asked, what was found (numbers),
  limitations, whether it changes practice. Title: `Weekly roundup: <Mon D, YYYY>`.
  File: `weekly-YYYY-MM-DD.mp3`. Album: `Rhythm Rounds: Weekly`.
- **Series** (for a new guideline or consensus statement, a large supplement or themed series, or a
  major open-access review): 1–6 episodes depending on length, roughly one per 25–40 pages of the
  source. Title: `<Series short name> <n>: <topic>`. File: `<slug>-<nn>-<topic>.mp3`.
  Album: `Rhythm Rounds: <Series name>`.

## Publish
1. Save scripts under `scripts-archive/<series-or-weekly>/`.
2. Write a batch file (see `tools/produce.py` docstring) and run `python3 -I tools/produce.py batch.json`.
   It renders two at a time (~30 min wall time per pair of 30-minute episodes), appends to
   `episodes.json` and rebuilds `feed.xml`.
3. `git add -A && git commit && git push`. Pocket Casts picks the episodes up on its next refresh.
