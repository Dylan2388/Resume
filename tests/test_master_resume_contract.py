from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class MasterResumeContractTests(unittest.TestCase):
    def test_cv_skill_defines_master_first_snapshot_workflow(self) -> None:
        skill = (ROOT / ".agents/skills/bmad-cv-editor/SKILL.md").read_text()

        self.assertIn("authoritative master resume", skill)
        self.assertIn("no page or length limit", skill)
        self.assertIn("update the master resume before creating", skill)
        self.assertIn("snapshot", skill)
        self.assertNotIn("never modify `resume/resume_Dylan.tex`", skill)

    def test_application_workflow_persists_confirmed_facts_before_tailoring(self) -> None:
        skill = (
            ROOT / ".agents/skills/bmad-job-application-workflow/SKILL.md"
        ).read_text()

        self.assertIn("persist every newly confirmed durable fact", skill.lower())
        self.assertIn("before creating or refreshing the JD-specific snapshot", skill)
        self.assertNotIn("Avoid modifying `resume/resume_Dylan.tex`", skill)
        self.assertNotIn("canonical `resume/resume_Dylan.tex` and `resume/sections/*.tex` were not modified", skill)

    def test_master_resume_contains_confirmed_cross_application_facts(self) -> None:
        experience = (ROOT / "resume/sections/experience.tex").read_text()
        skills = (ROOT / "resume/sections/skills.tex").read_text()
        education = (ROOT / "resume/sections/education.tex").read_text()
        summary = (ROOT / "resume/sections/summary.tex").read_text()
        interests = (ROOT / "resume/sections/interests.tex").read_text()
        entrypoint = (ROOT / "resume/resume_Dylan.tex").read_text()

        for fact in (
            "Amazon Bedrock",
            "LLM APIs",
            "RAG",
            "Go and gRPC",
            "Grafana and Prometheus",
            "hyperparameter tuning",
            "internal EWS web service",
            "mentor newcomers",
            "voice recognition",
            "Kiro with Claude Opus daily",
            "mission-critical network applications",
            "proactive maintenance",
            "product direction",
            "operational trade-offs",
        ):
            self.assertIn(fact, experience)

        for skill in (
            "Amazon Bedrock",
            "LLM APIs",
            "RAG",
            "gRPC",
            "Prometheus",
            "Hyperparameter Tuning",
            "ETL/ELT Process Design",
            "Robot Test Framework",
            "Stakeholder Translation",
            "Operational Reporting",
            "Model Evaluation",
            "Backend Automation",
        ):
            self.assertIn(skill, skills)

        self.assertIn("more than five years", summary)
        self.assertIn("long-time game enthusiast", interests.lower())
        self.assertIn("English (Fluent)", skills)
        self.assertIn("Master in Data Science", education)
        self.assertIn("Aalto University and University of Twente", education)
        self.assertIn("Authorized to work in Finland", entrypoint)

        self.assertRegex(
            entrypoint,
            re.compile(r"^\\input\{sections/projects\.tex\}$", re.MULTILINE),
        )
        self.assertRegex(
            entrypoint,
            re.compile(r"^\\input\{sections/interests\.tex\}$", re.MULTILINE),
        )


if __name__ == "__main__":
    unittest.main()
