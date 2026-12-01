# Human word-boundary labels (Praat)

Purpose: measure human vs. MFA vs. MMS agreement on word boundaries.

For each `<utt_id>.TextGrid` (open together with `<utt_id>.wav` in Praat:
select both -> *View & Edit*):

1. The `transcript` tier shows the expected words. The `words` tier is empty.
2. In `words`, add boundaries (click on the tier line, Enter) around **every** spoken
   word and type the word into its interval, spelled exactly as in `transcript`
   (lowercase, apostrophes kept: `it's`, `phone's`). Leave pauses/silence as empty intervals.
   Audible sound that is not a transcript word (mumble, filler "um", false start, cough,
   breath, laugh, background noise) gets its own interval labeled `<x>`. If a transcript word
   is just mispronounced or garbled, still label it as that word.
3. Put boundaries where the word acoustically starts/ends (onset of frication/burst/voicing;
   end of audible energy). Use the spectrogram, zoom in (Ctrl+I) and listen to selections.
4. If a word cannot be separated from its neighbour (e.g. coarticulation), place the boundary
   at your best estimate and add a note in `notes.csv`.
5. Save (Ctrl+S) over the same file. Don't rename files.

Also note in `notes.csv` the time spent per file, so we can estimate cost of more labels.
Words that are attention targets are listed in `pack.csv` (`targets` column) — these matter most.
