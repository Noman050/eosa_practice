# Verification record

Snapshot supplied by the student, December 2026.

## Course data

- All 13 weekly self-assessment files parsed; each extracted question count matched its number of solution blocks (197 total).
- 20 file-system and 25 synchronization workbook exercises extracted.
- All 15 official programming question folders and their reference edit files found in the Scratch OS Week 6/7 exam-practice directories.
- 58 published scheduling and resource-protocol answer files checked using the supplied `schedsim` parser, solver and answer checker: **58/58 matched**.
- 132 additional cases generated and solved with the original generator (11 algorithms × 3 difficulty levels × 4 seeds).
- Upstream Python unit tests: **137 run, 2 expected failures, no unexpected failures**. Expected failures are part of the original upstream suite; they are not claims of complete correctness of the original tool.

## Browser logic / interface

- Node syntax checks on application and question scripts passed.
- Chromium rendered the site with inline copies of the final assets and a test storage adapter. The managed browser blocks navigation to local files and localhost, so the test used a rendered document rather than a live hosted URL. Production uses standard browser localStorage.
- 589 question IDs available; all six exercise formats represented.
- Every auto-graded scheduling and numeric item accepted the exact and displayed reference answers; every MCQ accepted its correct answer and rejected a wrong answer in the test.
- Fraction/decimal matching, round-to-three-places, and invalid denominator handling checked.
- Tested navigation, week 13 lesson expansion, quiz answer and feedback, saved draft across navigation, written-answer self-assessment, scheduling answer paste and marking, programming editor and reference solution, mock navigation and submission, self-marking, saving mock history, and a 390px mobile viewport with no page-level horizontal overflow.
- No JavaScript page errors observed during these smoke tests.

## Not verified

- Live GitHub Pages publication (requires repository ownership and enabling Pages).
- Production browser storage across reloads on the published origin; the managed test used a storage adapter.
- Actual C compilation/execution in the browser (not provided by the application). The local course toolchain remains authoritative.
- All external links, every visual in official lecture notes, every original self-assessment's technical accuracy, and any later exam announcement. Original answers were preserved rather than silently rewritten. New quizzes and calculation drills are study material, not official questions or official exam grading.

## v2 additional verification (current release)

- 589 core items + 240 historical items: 829 unique IDs; private import validated.
- All automatically graded questions accepted their reference answers and rejected blanks; all MCQs also rejected a wrong option. All schedule identifiers were checked against their graph lanes.
- Generated 100 mocks in each of four modes (400 in total); checked unique IDs and a total of 18 points within floating-point tolerance. Full/January/February = 44 items each, compact = 11.
- Chromium interaction tests: wrong/correct MCQ feedback, retry clearing, mistake queue, private-pack import and persistence with a storage adapter, arbitrary graph cell edit, undo, first-error explanation, exam flag/navigation/reload, submission, self-mark, history saving, deadline expiry, editable February date, lecture reading and 390px mobile page width. No observed JS page errors.
- Historical answers were transcribed or adapted with short reasoning; some historical source keys have technical caveats. The reference-key tests verify grading logic, not the independent correctness of every historical source answer. Historical grading and exact distribution are practice approximations. The latest exam announcement and live GitHub deployment remain unverified. Standard browser localStorage is used in production; the managed browser test simulates it.
