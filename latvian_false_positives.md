# Latvian — Rejected Candidates (False Positives)

Found by grepping bare root strings (e.g. `zin`, `redz`, `lab`) as substrings against `data/latvian_25k_frequency.tsv`. A substring match doesn't mean a real shared root — these looked promising but turned out to be unrelated on inspection.

| Word | Meaning | Matched via | Actual root | Why it's unrelated |
|---|---|---|---|---|
| dzintars | amber | "zin" (ziņ-/zin- search) | — | Native Baltic word for amber; coincidental letter overlap only |
| gredzens | ring | "redz" (redz- search) | — | Unrelated root (historically *grezn-*), not "to see" |
| dārziņš | little garden | "ziņ" (ziņ-/zin- search) | dārz- | Diminutive of dārzs ("garden") + -iņš, not related to zināt/ziņa |
| salīdzināt | to compare | "zin" (ziņ-/zin- search) | līdz- | From līdzināt ("to make equal"), not zināt |
| samazināt, mazināt | to reduce, to lessen | "zin" (ziņ-/zin- search) | maz- | From mazs ("small"), not zināt |
| maziņš | little / small | "ziņ" (ziņ-/zin- search) | maz- | Diminutive of mazs ("small") + -iņš, not zināt |
| laboratorija | laboratory | "lab" (lab- search) | — | Borrowed word (Latin/French route), coincidental with labs ("good") |
| dzinējs | engine / driver | "zin" (ziņ-/zin- search) | dzīt | From dzīt ("to drive/chase"), not zināt |
