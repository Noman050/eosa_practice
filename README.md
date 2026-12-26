# EOSA Study Lab v2 — February exam preparation

Independent study website for **Embedded Operating Systems and Architectures (01WMQWQ), Politecnico di Torino, 2026/27**. Based on the supplied December 2026 course snapshot. Focused on mandatory written exam Part 1.1; excludes the group project and separate Part 1.2 programming exam.

## Upgrade from v1

1. On your existing published site, open **Review & progress → Export backup** before replacing any files.
2. Extract the v2 GitHub Pages ZIP and copy its contents over your existing repository files. Keep the same repository and URL. Commit to your existing Pages branch; there is no need to create a new repository or change Pages settings. Reload after the deployment completes.
3. Open **Past papers → Import private pack** and select `EOSA_Private_Past_Papers.json` (a separate download). The 240 private historical questions stay in your browser and are not posted to GitHub. Import once per browser. The total becomes 829. The standalone personal HTML already contains the private bank: do not upload it to a public repository.
4. Open **February exam plan** and enter the actual confirmed date. February 1 is only a placeholder. Verify progress; if necessary, restore your exported backup. The existing v1 storage key is retained. Browser origin, storage permissions and browser profiles determine whether progress persists.

## What's new in v2

- **589 current exercises + 240 private historical exercises** (194 MCQs, 26 multi-field calculation/code-reading drills, 7 schedules and 13 self-checks).
- Correct/incorrect feedback, short rationales for objective answers, worked solutions, source links to course readings and past-paper references; written answers and full code use reference-based self-assessment.
- Graph editor with selectable task lanes, arbitrary slot editing, idle, undo, clear, reference comparison, matching-slot count, first incorrect decision and per-slot trace. Current scheduling marking uses exact schedule-field agreement, as specified by the course practice convention; partial field grades are practice estimates.
- Mistake coach with incorrect/partial queue, related questions, topic breakdown and spaced recall (1/3/7-day intervals); mastery means two correct attempts on separate days, not guaranteed exam competence.
- 44-question 60-minute modern mock and original 11-question mixed mock; 44-question adapted January and February 2026 replays available after private import. Timer deadline survives navigation/reload, flag questions, clear answers, mark unanswered, submit, review, self-score and save results. Optional historical wrong-MCQ penalty −50% of item value. Default current training penalty is zero because current negative marking is not confirmed.
- February study plan with editable date, progress, suggested phases, and training targets. No group project or separate current Part 1.2 exam preparation.
- Historical legacy topics are labeled and excluded from generated current mocks. See PAST-PAPERS.md for source handling and limitations.

## Start studying

Open `index.html` in a current desktop browser. For predictable progress storage, use GitHub Pages or a local web server rather than a `file://` URL. No npm, database, API keys, login, build process or paid service is required. Core content works without network access; links to original material may need internet and authentication.

### Run locally using Ubuntu/WSL

Extract the ZIP into its own folder, open a terminal in that folder, then run:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://localhost:8000` in your Windows browser. Ctrl+C stops the server. If port 8000 is occupied, choose 8001 and use the matching URL. Opening the single-file edition directly is another option, but browser handling of local storage for file URLs varies.

## Deploy to GitHub Pages

1. Create a new **public** GitHub repository named `eosa-study-lab` (the free plan supports public Pages sites). Do not initialize with a README if using the terminal method below.
2. Extract the ZIP, then upload the **contents** of the extracted folder to the repository root, not the ZIP and not an outer folder. Commit them to `main`. Make sure `index.html`, `styles.css`, `app.js`, `course-data.js`, and `extra-data.js` appear at the root. Include the license files and `.nojekyll` (the latter is optional for this site, but useful to skip Jekyll processing).
3. Repository **Settings → Pages → Build and deployment → Source: Deploy from a branch**.
4. Choose `main` and `/(root)`, then **Save**. Check the Pages deployment in Actions or Settings → Pages until GitHub reports success.
5. Open the published URL shown by GitHub, normally `https://YOUR-USERNAME.github.io/eosa-study-lab/`.

Official documentation: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

Alternatively, in the extracted folder, use Git:

```bash
git init -b main
git add .
git commit -m "Publish EOSA study lab"
git remote add origin https://github.com/YOUR-USERNAME/eosa-study-lab.git
git push -u origin main
```

Replace YOUR-USERNAME. Authenticate through GitHub's supported Git credentials (not a password embedded in the URL). Then enable Pages as above. If you have already created commits in the remote repository, clone that repository and copy these files into it rather than force-pushing over it.

## What is included

| Format | Count | Marking |
|---|---:|---|
| Official weekly self-assessments | 197 | Self-assessed against original worked solutions |
| Official synchronization and file-system workbook exercises | 45 | Self-assessed against original solutions |
| Published and seeded scheduling cases | 190 | Automatic key-by-key marking |
| Official short-programming exercises | 15 | Edit, compare, and test with local ARM/QEMU toolchain |
| Original multiple-choice questions | 86 | Automatic |
| Original calculation drills | 56 | Automatic |
| **Total** | **589** | |

- 13 weekly lecture notes, optional C tutorial, beginner summaries, lab guidance (including separate Week 9 hints and solutions).
- Scheduling drills for FCFS, RR, priority, timeline, RM, EDF, Jackson, Horn, background, polling and deferrable servers, plus shared-resource protocol examples. Includes click-to-build schedule strings, Gantt-style timeline, first differing slot, full worked solutions and fractional answer checking.
- Browser code editor, starter/reference code, download, copy, local build/run instructions. **No C compiler or ARM emulator is embedded.**
- Compact randomized 60-minute mixed mock: six MCQ (6 points), three written answers (6 points), one scheduling exercise (3 points), one short program (3 points). Total 18 points. This exact distribution is a study design, not an official exam blueprint. Mock questions vary; individual mocks do not necessarily include every week. Open/code responses require self-marking.
- Progress by week, mistake review, history, local drafts and backup export/import. No server-side tracking. Backup import restores progress/drafts/history, not an active mock. The site uses browser storage; different devices/origins do not synchronize automatically.
- Mobile-responsive layout and light/dark theme.

## Recommended learning routine

Start with C foundations, then move week by week. Read the beginner overview, study the official lecture notes, take the quick quiz, solve the official self-checks without looking, and practise calculations or code. Work through errors in the Review section. Use timed mocks after covering all weeks. The percentage of questions mastered measures practice progress, not the probability of passing.

## Repository structure

```text
index.html                 website entry point
styles.css                 responsive interface and theme
app.js                     app, grading, mock timer and persistence
course-data.js             converted official content and computed scheduling cases
extra-data.js              original quizzes and beginner summaries
.nojekyll                  static GitHub Pages deployment
README.md                  this guide
TESTING.md                 verification record
LICENSE-course-content.txt CC BY-SA course license notice
LICENSE-scratch-os.txt     original MIT notice
LICENSE-freertos-labs.txt  original MIT notice
```

All routing uses hash fragments and all assets use relative paths, so the site can live under `/eosa-study-lab/` on GitHub Pages.

## Sources, attribution and scope

Course material © 2026 **Stefano Di Carlo**, Politecnico di Torino. Original source: https://baltig.polito.it/teaching-material/01WMQWQ

The supplied course-material archive explicitly permits reproduction and adaptations under **Creative Commons Attribution-ShareAlike 4.0**. Its weekly lecture notes, self-assessments, rules, workbooks and scheduling explanations have been converted to HTML/structured data for practice; links may have been rewritten. The derivative learning content and original course-aligned questions are offered under the same license: https://creativecommons.org/licenses/by-sa/4.0/. The Scratch OS and FreeRTOS lab code/documentation excerpts retain their supplied MIT notices. This does not imply endorsement by the instructor or PoliTO. Retain all notices when sharing or modifying the site. The original source archives contain other material that is deliberately not included, such as project source, student groups, and unrelated third-party libraries.

Uploaded archives used: `course-material-main.zip`, `scratch-os-main.zip`, `freertos-labs-main.zip`, `week-09-lab.zip`. `standalone-exercises-main.zip` was inspected but contains no actual exercise bank. Course rules and course snapshot are the authority; later announcements may supersede them. Course data may include original external links or image references. All answer keys are accessible in client-side source, by design; this is a study tool, not a secure exam platform.

## Verification

See `TESTING.md`. Actual hosted deployment and storage on your own browser have not yet been verified. You must still test your C code in the original course toolchain.

Optional update workflow for advanced users: `tools/build-course-data.py` rebuilds the structured official data from a directory containing the extracted original archives (`course-material-main/`, `scratch-os-main/`, `freertos-labs-main/`, `week-09-lab/`). Install `mistune` and `beautifulsoup4` in a Python virtual environment, then run the script with the directory path. Review any changes, counts and licenses before redeploying. This helper is not needed to use or host the existing site.
