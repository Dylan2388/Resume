---
name: bmad-cv-editor
description: 'Maintain the unlimited master resume in resume/ and create JD-specific CV snapshots using BMad-style structural and prose review. Use when the user asks to edit, expand, improve, or tailor the CV/resume, or when application follow-up answers reveal new durable experience that must be persisted to the master resume before tailoring.'
---

# BMad CV Editor

**Goal:** Keep a complete factual master resume, then derive sharp JD-specific snapshots without losing confirmed experience.

**Default scope:** `resume/resume_Dylan.tex`, `resume/sections/*.tex`, and job-specific working copies under `JDs/`

**Default professional email:** `dylann.pham.96@gmail.com`

## Core rules

- Preserve factual truth. Do not invent employers, titles, dates, metrics, degrees, or skills.
- Use `dylann.pham.96@gmail.com` in Dylan Pham's resume sources and outputs unless the user explicitly supplies a newer address. Replace any older address when encountered.
- Treat `resume/resume_Dylan.tex` and `resume/sections/*.tex` as the authoritative master resume and factual source of truth.
- Keep the master resume as the fullest supported record of work, projects, responsibilities, tools, mentoring, and measurable outcomes. It has no page or length limit.
- When a user answers an application question with new experience or detail, update the master resume before creating or refreshing the JD-specific snapshot.
- Apply this master update rule at every stage, including later CV or cover-letter review rounds; it is not limited to the initial verification gate.
- Persist only durable user-confirmed facts. Do not copy unsupported JD keywords, speculative mappings, gap-analysis language, or company-specific persuasion into the master.
- Preserve unique confirmed facts in the master even when they are irrelevant to the current role. Improve wording and organization, but do not shorten the master by deleting useful evidence.
- Tailor by selection, ordering, and phrasing only in `JDs/<Job Name> - <Company>/cv/`. Each JD CV is a snapshot derived from the latest master and optimized for that JD.
- Do not retroactively rewrite other JD snapshots unless the user explicitly asks to regenerate them; they represent the application state at the time they were created.
- Keep the existing Awesome CV structure unless there is a clear reason to change section order or inclusion.
- For general resume improvements with no job description, edit the master source directly.
- For job-specific tailoring, first synchronize any newly confirmed facts into the master, then copy the master and edit only the JD snapshot for role-specific selection.
- Preserve valid LaTeX syntax and existing macros.

## Inputs

- `target_role` (optional): desired job title or direction
- `job_name` (optional): role title used for the JD workspace folder name
- `company` (optional): company name used for the JD workspace folder name
- `job_description` (optional): posting text or requirements to optimize for
- `focus` (optional): examples include `summary`, `experience bullets`, `skills`, `entire resume`
- `constraints` (optional): page limit, tone, geography, seniority, keywords to emphasize or avoid

## Workflow

### 1. Synchronize the master resume

- Read the active master entrypoint and all relevant files under `resume/sections/`.
- Review the current user message and refined `jd-information.md` for newly confirmed durable facts.
- Add those facts to the appropriate master experience, project, skill, education, or mentoring content before making a JD copy.
- Keep detailed supporting bullets in the master even if this makes it several pages long.
- Build or otherwise validate the master after updating it.

### 2. Create the JD workspace when tailoring for a specific role

- When the request includes a new job description or asks to fine-tune the CV for a specific job, create `JDs/<Job Name> - <Company>/`.
- If `JDs/` does not exist yet, create it.
- Derive `<Job Name>` and `<Company>` from the request or the job description. Keep the folder name human-readable.
- Save the job description or extracted JD notes inside that folder as `jd-information.md`.
- Store the JD-specific resume source and its only rendered artifact under `JDs/<Job Name> - <Company>/cv/`.

### 3. Create the editable LaTeX working copy

- For JD-specific tailoring, copy the newly synchronized master entrypoint and the section files it depends on into the JD folder before editing.
- Use the self-contained layout `JDs/<Job Name> - <Company>/cv/resume_Dylan.tex` plus copied section files under `JDs/<Job Name> - <Company>/cv/sections/`.
- After creating the job-specific `cv/` directory, create a relative symbolic link to the repository's shared Awesome CV class:

  ```bash
  ln -s ../../../awesome-cv.cls "JDs/<Job Name> - <Company>/cv/awesome-cv.cls"
  ```

  This link is required so editors such as VS Code LaTeX Workshop can compile `resume_Dylan.tex` with the working directory set to the nested `cv/` folder. If the destination already exists, verify that it resolves to the repository-root `awesome-cv.cls`; do not overwrite an unrelated file. Prefer the relative link over copying the class so job-specific workspaces continue using the maintained shared version.
- Edit only those copied `.tex` files for the JD version.
- After the copy is made, keep JD-specific cuts, reordering, keywords, and persuasion inside the snapshot; do not write those presentation-only changes back to the master.
- Do not place resume sources, PDFs, or LaTeX build artifacts in the JD workspace root.

### 4. Locate the active resume files

- Start with `resume/resume_Dylan.tex`.
- Read the included files under `resume/sections/` to find the sections currently compiled.
- If the user asks for a CV instead of the shorter resume and the repo has an alternate active entrypoint, follow that file's include graph.

### 5. Determine the editing target

- If the user provided a target role or job description, extract the priority themes, skills, and keywords.
- If not, assume the target is a concise, professional resume for data scientist / software engineer roles.
- Decide which sections matter most for the request before editing.

### 6. Run a structural pass first

- Apply the spirit of `bmad-editorial-review-structure` before line editing.
- Check whether the current section order and section inclusion serve the target role.
- In the master, retain all useful confirmed evidence and organize it for retrieval; do not impose a page limit.
- In a JD snapshot, cut or condense low-signal material before rewriting bullets.
- Prefer recent, relevant, and outcome-oriented content.
- For resumes, aim for density and scanability; summary and top experience should carry the strongest signal.

### 7. Run a prose pass second

- Apply the spirit of `bmad-editorial-review-prose` within the chosen structure.
- Rewrite bullets to be direct, specific, and easy to scan.
- Prefer action + scope + result when the source supports it.
- Remove filler, hedging, weak self-descriptions, and awkward grammar.
- Replace vague claims with concrete language already supported by the source text.

### 8. Respect LaTeX and repo conventions

- Keep existing macros such as `\cvsection`, `\cventry`, `\cvitems`, `\cvskill`, and `\cvparagraph`.
- Keep comments only when they help preserve structure.
- Do not add dependencies or new build steps.
- If a section is not currently included by `resume/resume_Dylan.tex`, only edit it when the user asks or when it is necessary for the requested outcome.
- For JD-specific versions, preserve the original include structure when copying files so the variant can still compile cleanly.

### 9. Verify before finishing

- Re-read the edited sections for factual consistency and internal contradictions.
- Confirm the edited wording still matches the original evidence in the file.
- Verify that newly confirmed facts appear in the master before checking the JD snapshot.
- If feasible, run the relevant LaTeX build command and fix syntax issues before claiming completion.
- For JD-specific work, compile from inside `cv/` using a temporary output directory and `-jobname=resume`, then copy only the resulting `resume.pdf` to `cv/resume.pdf`.
- Do not leave `.aux`, `.log`, `.fls`, `.fdb_latexmk`, `.out`, `.xdv`, `.synctex.gz`, or `resume_Dylan.pdf` artifacts in `cv/` or the JD root. Temporary build files must remain outside the workspace and be removed after the build.
- Verify that `cv/` contains exactly one PDF, `cv/resume.pdf`.
- Verify that the entrypoint compiles when invoked from inside its nested `cv/` directory. Confirm that `awesome-cv.cls` resolves through the local symlink and that the build does not fail with `File 'awesome-cv.cls' not found`.

## Section-specific guidance

### Summary

- Avoid generic personality statements.
- Lead with present role, domain strengths, and what the candidate delivers.
- Keep it compact.

### Experience

- Prioritize bullets that show ownership, technical depth, shipped work, scale, business impact, or uncommon strength.
- Prefer bullets that open with a short bolded label when it improves scanability, for example `\item \textbf{ML Application Development:} ...`.
- Drop obvious tool lists from bullets when they are better expressed in `skills.tex`.
- Normalize tense and grammar.

### Skills

- Keep only skills the rest of the resume can support.
- Group skills so the target role is obvious in under five seconds.
- Remove stale, weak, or redundant entries when they dilute positioning.

## Output expectations

- For general resume improvements, update the authoritative master resume directly without a length limit.
- For JD-specific tailoring, synchronize confirmed facts into the master first, create a new folder under `JDs/`, save the JD information there, edit only the copied snapshot under `cv/`, and render only `JDs/<Job Name> - <Company>/cv/resume.pdf`.
- Ensure `JDs/<Job Name> - <Company>/cv/awesome-cv.cls` is a relative symlink to the repository-root `awesome-cv.cls`.
- Remove stale root-level resume artifacts and legacy `tex/` directories when migrating an existing workspace.
- In the final report, state:
  - what sections changed
  - which confirmed facts were added to the master resume
  - which JD folder was created, if any
  - how the resume was repositioned
  - any facts or metrics that still need user confirmation
