---
name: bmad-job-application-workflow
description: 'Automate a job application from a pasted job-description link: crawl and validate the JD, verify gaps with the user, persist newly confirmed experience into the unlimited master resume, then derive a tailored CV snapshot and cover letter for the application workspace.'
---

# BMad Job Application Workflow

**Goal:** Turn a job-description URL into a complete JD-specific application package: clean JD notes, tailored CV, and tailored cover letter.

**Primary helper:** `scripts/jd_from_url.py`

**Downstream skills:** `$bmad-cv-editor`, then `$bmad-cover-letter-writer`

**Default professional email:** `dylann.pham.96@gmail.com`

## Master resume invariant

- At any point in the workflow, if the user supplies or corrects durable experience, responsibilities, tools, projects, mentoring, metrics, or other resume facts, update the authoritative master resume under `resume/` immediately.
- Apply this rule during the initial verification gate and during every later CV, cover-letter, or application-review question.
- After synchronizing the master, incorporate the fact into the active JD snapshot when relevant. Leave other existing JD snapshots unchanged unless the user explicitly asks to regenerate them.
- Never persist unsupported JD requirements, inference, gap language, or company-specific persuasion as master-resume facts.

## Workflow

### 1. Ask for the JD link on init

- If the user did not provide a URL in the request, ask for the JD link and stop until they provide it.
- If the user provided multiple URLs, process them one at a time unless they explicitly ask for batch processing.
- Accept optional user overrides for `title` and `company` when the crawler cannot infer them cleanly.

### 2. Crawl, retry, and validate

Run the local helper from the repo root and prefer JSON output:

```bash
python3 scripts/jd_from_url.py --json "<JD_URL>"
```

Use overrides only when needed:

```bash
python3 scripts/jd_from_url.py --json --title "<Role>" --company "<Company>" "<JD_URL>"
```

The helper should:

- Retry LinkedIn search URLs with `currentJobId` as `https://www.linkedin.com/jobs/view/<id>/`.
- Reject login pages, empty pages, and low-quality extraction before creating a JD folder.
- Create `JDs/<Job Name> - <Company>/jd-information.md` only after the quality gate passes.
- Write `JDs/<Job Name> - <Company>/jd-crawl-result.json` with status, folder, JD path, fetched URL, warnings, and attempts.
- Avoid writing redundant workflow prompt files.

If all crawl attempts fail because the posting is blocked, dynamic, private, or low-quality, ask the user to paste the JD text. Then create `JDs/<Job Name> - <Company>/jd-information.md` manually from the pasted text and continue.

### 3. Refine `jd-information.md`

Before invoking CV or cover-letter skills, edit the generated JD notes into this structure:

- `Role`
- `Application Details`
- `Priority Requirements`
- `Technologies Mentioned`
- `Nice To Have`
- `Tailoring Notes`
- `Unsupported / Do Not Claim`
- `Crawler Notes`

Remove crawler residue such as sign-in text, cookie banners, duplicated headers, unrelated suggested jobs, and raw search-result chrome.

In `Unsupported / Do Not Claim`, list requirements that are not supported by the resume unless the user confirms them. Examples: unverified tools, cloud providers, language fluency, work authorization, management scope, or domain experience.

### 4. User verification gate

Before invoking CV or cover-letter skills, output a concise recommendation summary to the user containing:

- The proposed `Tailoring Notes`
- The proposed `Unsupported / Do Not Claim` items
- Any facts that need user confirmation before they can be used

Ask the user to verify, correct, or confirm these recommendations, then stop and wait for their response. Do not continue the workflow, invoke `$bmad-cv-editor`, or invoke `$bmad-cover-letter-writer` until the user verifies the recommendations or provides corrections.

After the user responds:

- Update `jd-information.md` to reflect confirmed corrections.
- Move only user-confirmed facts out of `Unsupported / Do Not Claim`; keep all unverified items there.
- Persist every newly confirmed durable fact into the authoritative master resume under `resume/` before creating or refreshing the JD-specific snapshot.
- Preserve the fullest supported detail in the master with no page limit. Do not write JD requirements, unsupported claims, or company-specific positioning into it.

### 5. Invoke `$bmad-cv-editor`

Use the refined JD folder as the target. The CV step must:

- Read `JDs/<Job Name> - <Company>/jd-information.md`.
- Read and update the authoritative master resume with any newly confirmed facts before creating or refreshing the JD-specific snapshot.
- Create or update the JD-specific resume workspace under `JDs/<Job Name> - <Company>/cv/`.
- Copy the current master resume into `cv/`, then tailor only the copied JD-specific `.tex` files.
- Apply cuts, keyword emphasis, ordering, and company-specific framing only to the snapshot. Do not back-propagate those presentation choices into the master.
- Build from a temporary output directory and place only the final `cv/resume.pdf` in the CV workspace. Do not retain LaTeX build artifacts or `resume_Dylan.pdf`.
- Ensure the copied resume uses `dylann.pham.96@gmail.com` unless the user explicitly supplies a newer address; replace any older address when encountered.

### 6. Invoke `$bmad-cover-letter-writer`

Use the same JD folder as the target. The cover-letter step must:

- Read `JDs/<Job Name> - <Company>/jd-information.md`.
- Create or update all cover-letter files under `JDs/<Job Name> - <Company>/cover-letter/`.
- Build the cover letter through a temporary output directory and place its final PDF under `cover-letter/` beside the source.
- Do not leave cover-letter files or intermediate LaTeX artifacts in the JD root.
- Preserve factual truth from the resume.
- Ensure the cover letter uses `dylann.pham.96@gmail.com` unless the user explicitly supplies a newer address; replace any older address when encountered.
- By default, do not put gap disclosures directly in the cover letter. Report unsupported JD requirements in the final response unless the user explicitly asks for transparent gap language in the letter.

### 7. Cleanup

After the CV and cover letter are done:

- Remove failed folders created during the same workflow run.
- Remove redundant `bmad-workflow-prompt.md` files created by older helper versions when they are in the active JD folder or failed folders.
- Remove legacy `tex/`, root-level resume artifacts, and root-level cover-letter artifacts from the active workspace after successfully migrating them to `cv/` and `cover-letter/`.
- Ensure `cv/` contains exactly one PDF named `resume.pdf`; remove CV intermediate artifacts and stale `resume_Dylan.pdf` files.
- Remove cover-letter intermediate artifacts such as `.aux`, `.log`, `.fls`, `.fdb_latexmk`, `.out`, `.xdv`, and `.synctex.gz`.
- You may run `python3 scripts/jd_from_url.py --cleanup-failed` to remove failed generated folders detected by metadata or legacy login-page notes.
- Do not delete unrelated existing application folders.

### 8. Finish with evidence

Report:

- JD folder created or updated
- Master resume files updated with newly confirmed durable facts, or confirmation that no new facts were supplied
- CV files changed and confirmation that the only rendered CV is `cv/resume.pdf`
- Cover-letter files and PDF created or changed under `cover-letter/`
- Verification performed
- Confirmation that the JD CV was derived from the current master after master synchronization
- Any crawler limitations, unsupported JD requirements, or facts needing user confirmation
