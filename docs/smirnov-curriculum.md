# GM Igor Smirnov — full lesson corpus and the road to 2000

Extracted 2026-08-14. Sources: YouTube channel `UCsKZ2yOsgfNxln8xH5WkGvg` (Remote Chess Academy),
chess.com member page, chess-teacher.com.

## 0. Correction on the premise

He has **no videos on chess.com**. `GM_Igor_Smirnov` is a plain player account: created 2016-06-22,
Diamond membership, ~17.6k profile views, no authored content. A keyword search of the chess.com
video library for "Smirnov" returns other authors only (JanistanTV, Ginger_GM, Yusupov, Svidler).

His entire free teaching corpus is the **Remote Chess Academy YouTube channel**. That is what was
extracted.

## 1. What was extracted

| Artifact | Count | Location |
| --- | --- | --- |
| Video index (id, duration, views, title) | 1,186 | `data/rca/rca_videos.txt` |
| Playlist index | 71 | `data/rca/rca_playlists.txt` |
| English captions (raw VTT) | 1,147 | `data/rca/transcripts/` |
| Cleaned transcripts (plain text) | 1,147 | `data/rca/text/` |
| Searchable manifest (id, duration, views, words, title) | 1,147 rows | `data/rca/manifest.tsv` |

**3,097,633 words** of transcript. Coverage is 1,147 of 1,186 videos (96.7%); the missing 39 have no
captions on YouTube in any language — mostly pre-2019 uploads and short channel promos.

Auto-captions arrive as rolling windows that repeat the tail of each previous cue, which roughly
triples a naive word count. `tools/rca_transcripts.py` collapses them on containment and rebuilds
both the text corpus and the manifest; re-run it if you re-download.

`data/rca/` is gitignored. It is third-party content pulled for local study; this repo is public,
so the corpus is not redistributed.

**Not all 1,186 are his.** The channel hosts guest coaches with their own playlists — IM Bence Szabo,
FM Yuriy Krykun, IM Maximiliano Perez, GM Robert Hungaski, GM Sipke Ernst, IM Valeri Lilov, IM David
Miedema, IM Asaf Givon, GM Marian Petrov, Mato Jelic, and roughly eight more. The playlist
"GM Igor Smirnov's videos" holds **892** — those are his own.

## 2. The curriculum, as he organised it

71 playlists. Grouped by what they teach:

**Thinking method (the core of his system)**

- Thinking rules (216 videos)
- Common Techniques (329)
- Strategy (196)
- Training and Psychology (152)
- Planning in Chess, Tactics and Calculation, Chess Middlegame, Attack in Chess,
  Defense and Counter-Attack, Converting Advantages into Win, Pawn Structures

**Rating-targeted**

- **Grandmaster's Guide to Reach 2000 ELO (12 videos)** — the direct answer to your question
- Chess Rating Climb / Increase ELO Rating (41)
- Guess the ELO — puzzle rating challenges

**Openings** (352 of 1,186 titles name an opening — the largest single block)

- Sicilian, Caro-Kann, French, Queen's Gambit, Italian, Ruy Lopez, London, Bishop's Opening,
  Scandinavian, King's Gambit, 1.b3, gambits, Fried Liver, "Igor's Aggressive Opening Repertoire"
- Chess Opening Traps for White / for Black (171 titles contain "trap")

**Classics as teaching vehicles**

- Tal, Capablanca, Fischer, Carlsen — one playlist each; plus "Golden Rules of Chess Legends"

**Endgames are under-labelled, not absent.** Only 26 of 1,186 titles mention endgame and there is
one endgame playlist — but searching the transcripts shows 361 videos mention endgames and 53
discuss them at length. He teaches endgames inside videos titled after something else. The
weighting still favours openings and middlegames, but the gap is smaller than the titles suggest.

## 3. How he actually teaches — the recurring rules

Verified from transcripts, not just titles.

### 3.1 "How do I go forward and attack?"

His single most repeated middlegame instruction. Instead of asking "where should I move my pieces"
or chasing an idea you have already fallen in love with, scan the **opponent's half of the board**
and ask what forward or attacking move is available.

Two benefits, both stated explicitly:

- It **narrows the candidate list** — usually only two or three legal moves genuinely advance into
  enemy territory, so the search is small and the survivors tend to be strong.
- It **breaks wishful thinking**. His worked example: a player fixates on mating on g2, keeps trying
  to deflect the defending knight, and misses a forced mate in three starting with a queen sacrifice
  on h2 — because he was pushing his own idea rather than surveying attacking options.
  ("2 Chess Rules To Reach 2000 ELO Rating", `ctJSn3klnw8`)

Corollary he pairs with it: when a piece is attacked, the reflex is to retreat. Ask whether it can
go **forward** instead.

### 3.2 The golden rule of attack: attackers must outnumber defenders

The counterweight to 3.1. Scholar's-mate-style raids with two pieces against four developed
defenders are, in his words, doomed to fail. Aggression is only correct when you have brought more
force to the target area than the defence has. Same video.

### 3.3 "To take is a mistake"

Releasing central tension usually helps the opponent — the recapture develops a piece, opens a
bishop, improves a structure. His default is to keep tension and counter-strike rather than resolve
it. He flags it as occurring in essentially every game you play.
("3 Tips to Reach 2000 ELO in Chess [With PROOF]", `qzBrh-4H3K0`)

### 3.4 Three opening tasks, no memorisation

Openings reduce to: **develop pieces, castle, connect the rooks.** Stay focused on those and you
avoid opening disasters without memorising theory. Only once the tasks are done does attacking
become correct. Same video.

### 3.5 Classical rules over calculation

Capablanca's positional rules, Fischer's rules for preventing mistakes, Tal's rules for sound
sacrifices. The pitch is that a small set of transferable rules beats brute calculation at club
level, and he demonstrates them beating 2100-2150 rated opposition in student games.

### 3.6 Psychology

He holds a Master's in Psychology and it shows: a 152-video Training and Psychology playlist, plus
repeated framing that the ceiling is a **plateau of method, not talent** — his line is that reducing
blunders alone is worth roughly 300 rating points.

### 3.7 What the whole corpus says he emphasises

The rules above come from reading a handful of videos. Searching all 1,147 transcripts tests
whether they are really his doctrine or just the framing of the 2000-rating playlist. Counts are
transcripts, not raw hits; "sustained" means five or more occurrences in one video, which separates
a passing mention from an actual topic.

| Concept | Mentions it | Sustained | Read |
| --- | --- | --- | --- |
| Blunders / avoiding them | 509 (44%) | 99 | **His true central theme.** More videos than any other concept |
| Forward/attacking-move rule | 493 (43%) | 40 | Confirmed as doctrine, not just 2000-playlist framing |
| Calculation | 397 (35%) | 70 | Heavily taught despite few titles saying so |
| Endgame | 361 (31%) | 53 | Far more than the 26 titles imply |
| Middlegame | 332 (29%) | 30 | Consistent with his stated focus |
| Pawn structure | 294 (26%) | 19 | Broad but usually shallow |
| Initiative | 246 (21%) | 17 | Tied to the attacking rule |
| "To take is a mistake" | 122 (11%) | 5 | A recurring aside, not a pillar |
| Attackers outnumber defenders | 29 (3%) | 0 | Named rarely, though the idea recurs unnamed |

The headline correction to my first read: **blunder-avoidance, not attacking play, is the most
repeated idea in his corpus.** The attacking heuristic is how he tells you to choose a move; blunder
reduction is what he claims the rating gain comes from. Two of his named rules ("to take is a
mistake", "attackers outnumber defenders") are memorable slogans from the 2000 playlist rather than
things he returns to across the channel — treat them as illustrations, not as the system.

### 3.8 His rules, ranked by how often he actually teaches them

Raw term frequency overstates things — "exchange" and "centre" are ordinary chess vocabulary, so a
video can mention them without teaching a rule. The **normative** column counts only videos where
the term appears within ~120 characters of rule-framing language ("the rule", "you should", "never",
"always", "the principle", "keep in mind"). **Purity** is what share of the videos mentioning it are
actually teaching it rather than just narrating.

| Rule | Videos | Teaches it as a rule | Purity |
| --- | --- | --- | --- |
| Exchange judgement — when to trade and when to refuse | 998 | **337** | 34% |
| Fight for and control the centre | 800 | **225** | 28% |
| Go forward — find the attacking move in enemy territory | 568 | **159** | 28% |
| Do not blunder — check your opponent's threats first | 509 | **138** | 27% |
| "To take is a mistake" — keep the tension | 144 | 77 | **53%** |
| Activate your pieces / improve the worst one | 246 | 64 | 26% |
| Develop, castle, connect the rooks | 199 | 51 | 26% |
| Put a rook on the open file | 298 | 37 | 12% |
| Attack the weakest square or point | 231 | 36 | 16% |
| The bishop pair is an asset | 197 | 14 | 7% |

"To take is a mistake" has by far the highest purity: when he says it, he is almost always teaching
it. Its low reach and high purity mark it as his most *distinctive* rule, even though exchange
judgement and centre control have far more reach.

Classical maxims he barely uses, which is itself informative — he is not a repeater of received
wisdom: knight on the rim (34 videos), do not bring the queen out early (24), the principle of two
weaknesses (18), do not move the same piece twice (17), do not rush (13), rook behind the passed
pawn (9).

## 4. His explicit 2000 study plan

From "Chess Study Plan To Reach 2000 ELO Faster | 30-Minutes Training Daily" (`gxfBW41YD14`).
Baseline is **30 minutes a day**.

1. **Short tactics warm-up.** Deliberately brief. Two purposes: get your head into chess so you do
   not blunder in the first ten moves of your first game, and accumulate tactical patterns. He is
   blunt that this is a warm-up and warns against spending the bulk of your time here.
2. **Play, then analyse.** The load-bearing step. Play games, then run the engine over them
   *quickly*, extracting **a couple of takeaways** per game — not an exhaustive move-by-move audit.
   Identify the moment the game turned, name the rule you broke, move on.
3. **Study a topic** with the remaining time — a thinking rule, a structure, a classic's method.

The stated failure mode is playing constantly without learning from errors.

There is also a free lesson, "Free course: How to analyze your chess games?", in his FREE training
courses playlist, covering step 2 specifically.

## 5. Mapped onto your actual weaknesses

From `reports/blunders.md` and `reports/openings.md` (83 rapid games, depth-16, 2026-08-09):

| Your data | Smirnov's matching lesson |
| --- | --- |
| Middlegame blunder rate **12.4%** vs 4.8% opening, 5.4% endgame | 3.1 — his method is explicitly a middlegame decision procedure |
| Blunders rise with think time: 4.8% under 5s, **16.3% at 15-60s** | 3.1 again — long thinks are where wishful thinking compounds; candidate-narrowing targets exactly this |
| 1.d4 d5 scoring **39%** over 9 games | Queen's Gambit playlist; his three-opening-tasks framing over memorising a d5 repertoire |
| Ruy Lopez 3.Bb5 scoring **40%** over 5 games | Ruy Lopez videos (several 1M+ view crash courses) |
| 5.0% of moves are blunders, 3.0 per game | His blunder-reduction claim, and "Fischer's 3 Rules to Prevent 90% of Your Chess Mistakes" (`XRNpz7fra9k`) |

The strongest overlap is the 15-60 second blunder spike. That is a thinking-process defect, and a
thinking process is what he teaches. The weakest overlap is endgames — he barely covers them, and
your endgame blunder rate is already low, so that gap costs you little.

## 6. Free vs paid

**Free and legitimate:**

- All 1,186 channel videos, including the entire "Grandmaster's Guide to Reach 2000 ELO" playlist
- "Free course: How to analyze your chess games?" and "Chess Training Plan for Rapid Improvement"
- The free masterclass on chess-teacher.com: "3 Simple Rules to Reach 2000 Rating Faster"
- His videos hosted free on lichess.org/video (author: Igor Smirnov, Remote Chess Academy)
- Course teasers and intros on the channel: Calculate Till Mate, The Secrets of Strong Players,
  7 Keys to Victory, Exchange Pieces like a Pro, Master Sicilian Pawn Structures

**Paid, no free source:**

- **3 Steps to 2000 ELO** — $97 (list $199), co-authored with IM Maximiliano Perez. This is the
  course every 2000-rating video funnels toward.
- **A Promoted Pawn: My Chess Journey** (2015). A 2016 chess.com thread points at a free link; it
  404s, and there is no evidence it was an official giveaway. Copies on file-sharing sites are
  unauthorised and are not linked here. Buy from Remote Chess Academy or TheChessWorld, or check
  your library.
- The Grandmaster's Secrets, Grandmaster's Positional Understanding, Calculate Till Mate,
  Winning the Middlegame, and the bundles.

The honest read: the free videos already contain the rules. The paid course is those rules plus 50
annotated games and a curriculum around them. Given you have an engine pipeline and 4,708 of your
own games in this repo, you can build the practice half yourself.

## 7. Using the corpus

Rebuild the text and manifest after any re-download:

```bash
python tools/rca_transcripts.py
```

Find every video where he teaches a given idea, ranked by how much of the video is about it:

```bash
grep -rciE "back rank|weak square" data/rca/text/ | sort -t: -k2 -rn | head
```

Then join the id back to its title:

```bash
grep "<id>" data/rca/manifest.tsv
```

Set `LC_ALL=C` before any `sort` over this corpus — the titles contain smart quotes and GNU sort
aborts on them under a UTF-8 locale.

## 8. Caveats

- Every 2000-rating video ends in a pitch for the same $97 course. The advice inside is sound and
  conventional; the framing is marketing.
- Evidence for his claims is testimonial — named students, tournament photos, screenshots. No
  controlled data.
- Titles are optimised hard for clicks. The content is more sober than the packaging.
- Transcripts are YouTube auto-captions. Chess notation is mangled throughout ("Rook" becomes
  "rogue" or "rope", "Knight" becomes "night"). Usable for search and theme extraction, not for
  replaying lines.
