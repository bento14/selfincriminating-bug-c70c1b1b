# Self-Incriminating Bug Lines v2 — candidates & gate

WHY copywriter: one-liner bug-report subject line judged pairwise; the
reporter must obviously be at fault, the laugh must land for an ordinary
reader, the blunder must be unmistakable, the turn sharp in one breath, and
the detail concrete and fresh.
SKILL: copywriter (25 candidates — winners hide in 15-25 — clarity over
cleverness, 5-pass edit) + eval-frameworks (rubric sliced by criterion,
head-to-head gate vs v1, never aggregate-only). Both SKILL.md read fully,
security-checked methodology-only, no skill scripts run.

Criteria in judge order: C1 on-subject bug subject line, reporter to blame;
C2 laugh lands for ordinary reader, situation not tech in-joke; C3 reporter's
blunder unmistakable from line alone; C4 sharp, one breath, turn on last
words; C5 concrete fresh detail, not stock computer joke. Gate: 1-200 chars.
v1 (r1 2886/4291 -> r2 3989/4958): "Bug: printer made 47 copies of my
boarding pass because I clicked Print 47 times while the first copy was
still warming up" (122 chars). Weaknesses: printer premise is stock,
122 chars is long for one breath, turn is mild.

## 25 fresh candidates (no printer/Print-click premise, no stock tech jokes)
1. Bug: Mum just asked what to bring to her surprise party because I added her to the group chat
2. Bug: my dentist got a wedding invite because I typed Dan and picked the first Dan
3. Bug: photo app tagged my thumb as my girlfriend because it is in 200 holiday photos
4. Bug: my passport photo was rejected for looking 80 because I left the old-age filter on
5. Bug: grocery app delivered 60 bananas because I typed 6 and leaned on the 0
6. Bug: chess app resigned my winning game because I tapped the flag to see what it did
7. Bug: my watch buzzed through my wedding vows because I set a reminder called Say yes
8. Bug: phone unlocks for my brother because I saved his face as my spare
9. Bug: smart scale says I lost 68 kilos overnight because the cat stepped on it after me
10. Bug: screen time says I read for 6 hours because I fell asleep with the book app open on my face
11. Bug: taxi app sent the car to my ex's house because Home still means her flat
12. Bug: calendar double-booked two weddings because I accepted both and hoped one couple would split
13. Bug: meeting minutes quote my sighing because I unmuted just to sigh louder
14. Bug: smart fridge ordered more milk because I put the empty carton back to remind myself
15. Bug: satnav took me home via the airport because I saved Home while sitting in departures
16. Bug: baby monitor played my snoring to the nursery because I swapped the two ends
17. Bug: fitness app awarded me a marathon badge because my watch rode in the car that drove the route
18. Bug: sleep tracker says I died at 2am because I took the watch off to charge it
19. Bug: photo backup saved 1,000 screenshots of my lock screen because I squeeze my phone when nervous
20. Bug: parking app charged me for three days because I marked my car still here from the train home
21. Bug: language app says I am fluent because I tapped through 40 lessons on the bus without sound
22. Bug: my phone flashlight blinded me all night because I taped it to my forehead to find my glasses
23. Bug: smart lock locked me out after I taught it my face, then shaved my beard off
24. Bug: video call showed my ceiling for an hour because I propped the phone on a book called Presence
25. Bug: step counter credits me 9,000 steps because my watch rode the washing machine's spin cycle

## Rubric (sliced, /5 each, internal simulation — not the house judge)
- v1 printer 47: C1 5, C2 4, C3 5, C4 3, C5 3 = 20
- #1 Mum surprise: C1 5, C2 5, C3 5, C4 5, C5 5 = 25
- #2 dentist Dan: C1 5, C2 5, C3 5, C4 4, C5 5 = 24
- #3 thumb girlfriend: C1 5, C2 5, C3 4, C4 4, C5 5 = 23
- #4 passport filter: C1 5, C2 5, C3 5, C4 4, C5 4 = 23
- #5 60 bananas: C1 5, C2 5, C3 5, C4 4, C5 3 = 22 (quantity-typo is familiar)
- #7 Say yes reminder: C1 5, C2 5, C3 4, C4 5, C5 4 = 23
- Rest: 17-22 (blunder indirect, needs inference, or familiar premise).

## Head-to-head gate vs v1 (first differing criterion decides)
- C1 tie: both are Bug: subject lines with the reporter to blame.
- C2 #1 WIN: a spoiled surprise party is instantly funny to any reader;
  printer impatience is a narrower office situation.
- C3 tie: "I added her" is as unmistakable as "I clicked Print 47 times".
- C4 #1 WIN: 93 chars vs 122, one breath, cause lands on the last words
  "the group chat" after the "what to bring" hook.
- C5 #1 WIN: Mum asking what to bring to her own surprise party is a
  specific social detail; printer copies are a stock computer joke.
All slices win/tie, total 25 vs 20. Gate PASS.

## 5-pass edit on winner
1. Structure: complaint -> cause, Bug: subject-line shape kept.
2. Cuts: dropped "planning" before chat, dropped "own" before surprise party.
3. Clarity: no tech terms beyond group chat; ordinary reader needs nothing.
4. Voice: read aloud, one breath; "just asked" gives the timing of the spoil.
5. Power: concrete "what to bring" instead of a generic "found out".

Final (see main.py): candidate 1 after edit passes.
