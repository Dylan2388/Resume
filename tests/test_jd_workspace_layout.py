from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
JDS = ROOT / "JDs"


class JDWorkspaceLayoutTests(unittest.TestCase):
    def test_skill_contract_uses_cv_and_cover_letter_directories(self) -> None:
        cv_skill = (ROOT / ".agents/skills/bmad-cv-editor/SKILL.md").read_text()
        cover_skill = (
            ROOT / ".agents/skills/bmad-cover-letter-writer/SKILL.md"
        ).read_text()
        workflow_skill = (
            ROOT / ".agents/skills/bmad-job-application-workflow/SKILL.md"
        ).read_text()

        self.assertIn("cv/resume.pdf", cv_skill)
        self.assertNotIn("/tex/", cv_skill)
        self.assertIn("cover-letter/", cover_skill)
        self.assertIn("cv/resume.pdf", workflow_skill)
        self.assertIn("cover-letter/", workflow_skill)

    def test_existing_jd_workspaces_follow_layout_contract(self) -> None:
        if not JDS.exists():
            self.skipTest("No local JDs directory")

        violations: list[str] = []
        for workspace in sorted(path for path in JDS.iterdir() if path.is_dir()):
            if (workspace / "tex").exists():
                violations.append(f"{workspace.name}: legacy tex/ directory exists")

            root_cv_artifacts = sorted(workspace.glob("resume_Dylan.*"))
            if root_cv_artifacts:
                violations.append(
                    f"{workspace.name}: root CV artifacts: "
                    + ", ".join(path.name for path in root_cv_artifacts)
                )

            root_cover_artifacts = sorted(workspace.glob("Cover Letter*"))
            if root_cover_artifacts:
                violations.append(
                    f"{workspace.name}: root cover artifacts: "
                    + ", ".join(path.name for path in root_cover_artifacts)
                )

            cv_dir = workspace / "cv"
            if cv_dir.exists():
                pdfs = sorted(path.name for path in cv_dir.glob("*.pdf"))
                if pdfs != ["resume.pdf"]:
                    violations.append(
                        f"{workspace.name}: cv/ PDFs must be exactly resume.pdf; got {pdfs}"
                    )

                build_artifacts = sorted(
                    path.name
                    for path in cv_dir.iterdir()
                    if path.suffix
                    in {".aux", ".fdb_latexmk", ".fls", ".log", ".out", ".xdv"}
                    or path.name.endswith(".synctex.gz")
                )
                if build_artifacts:
                    violations.append(
                        f"{workspace.name}: cv/ build artifacts: "
                        + ", ".join(build_artifacts)
                    )

            cover_dir = workspace / "cover-letter"
            if cover_dir.exists():
                build_artifacts = sorted(
                    path.name
                    for path in cover_dir.iterdir()
                    if path.suffix
                    in {".aux", ".fdb_latexmk", ".fls", ".log", ".out", ".xdv"}
                    or path.name.endswith(".synctex.gz")
                )
                if build_artifacts:
                    violations.append(
                        f"{workspace.name}: cover-letter/ build artifacts: "
                        + ", ".join(build_artifacts)
                    )

        self.assertEqual([], violations, "\n" + "\n".join(violations))


if __name__ == "__main__":
    unittest.main()
