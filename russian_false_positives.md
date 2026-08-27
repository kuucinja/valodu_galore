# Russian — Rejected Candidates (False Positives)

Found by grepping bare root strings (e.g. `уч`, `вод`, `нов`, `дел`) as substrings against `data/russian_100k_frequency.txt`. A substring match doesn't mean a real shared root — these looked promising but turned out to be unrelated on inspection. Grouped by which root's search turned them up.

## уч- (learn / teach) — biggest cluster of false hits

The root `уч` is only two letters, so it matches inside many unrelated words.

| Word | Meaning | Actual root | Why it's unrelated |
|---|---|---|---|
| случай, случиться, случайно, случайный, случаться | chance, to happen, accidentally, random, to occur | случ- | Unrelated root; "уч" is just embedded in "случ" |
| получить, получать, получение, получаться, получиться | to receive, to obtain | луч-/получ- | Same historical root as луч (ray/portion), not учить |
| лучший, лучше, луч | best, better, ray | луч- | Coincidental — "уч" sits inside "луч" |
| звучать | to sound | звук-/звуч- | Unrelated root |
| участие, участник, участвовать, участок | participation, participant, plot of land | часть- | From часть ("part"), not учить |
| учёт, учитывать | accounting, to take into account | historically честь-/чьт- | Shares "уч" spelling but a different historical root (to count/honor), not perceived as related to учить by native speakers |

## нов- (new)

| Word | Meaning | Actual root | Why it's unrelated |
|---|---|---|---|
| становиться, остановиться, остановить, установить, установка | to become, to stop, to install | став-/стан- | "нов" is embedded inside "-становиться" etc. purely by coincidence |
| основа, основной, основание, основать | foundation, main, basis, to found | unrelated base word | Not derived from новый |
| иванов, иванович | (surname / patronymic) | proper name | Coincidental letter overlap only |

*Note:* while checking this family I noticed **снова** ("again/anew") likely *is* a genuine historical derivative of новый (literally "from new") — that one's a plausible future addition, not a reject.

## дел- (deed / do)

| Word | Meaning | Actual root | Why it's unrelated |
|---|---|---|---|
| модель | model | — | Borrowed word (French/Latin), coincidental "дель" |
| владелец | owner | влад- | From владеть ("to own"), not дело |
| понедельник | Monday | — | Coincidental "дел" substring |

## вод- (water) — a trickier case: real root, wrong sense

Russian has **two** unrelated roots both spelled вод-: one from вода ("water"), one from водить ("to lead/conduct"). These aren't coincidental letters — they're a genuine homonym, so extra care is needed to keep them apart:

| Word | Meaning | Sense |
|---|---|---|
| водитель | driver | "to lead" вод- |
| повод | reason / pretext (also "reins") | "to lead" вод- |
| вывод | conclusion | "to lead" вод- |
| перевод | translation | "to lead" вод- |
| проводить, проводиться | to see off / to spend time; to be conducted | "to lead" вод- |
| производство, производитель, производственный | production, producer, production-related | "to lead" вод- |

None of these belong in the "water" вод- family in the trainer.
