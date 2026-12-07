"""Template repository CI tests (S24, S30, S33, S35, S37)."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS_DIR = REPO_ROOT / ".github" / "workflows"
ISSUE_TEMPLATE_DIR = REPO_ROOT / ".github" / "ISSUE_TEMPLATE"

REQUIRED_WORKFLOWS = (
    "daily.yml",
    "on-comment.yml",
    "on-add-link.yml",
    "index.yml",
    "on-setup.yml",
    "setup-check.yml",
    "update-check.yml",
    "template-ci.yml",
)


class TestScripTemplate(unittest.TestCase):
    def test_all_yaml_files_parse_and_required_workflows_exist(self) -> None:
        for name in REQUIRED_WORKFLOWS:
            wf_path = WORKFLOWS_DIR / name
            self.assertTrue(wf_path.exists(), f"Missing workflow: {name}")
            data = yaml.safe_load(wf_path.read_text(encoding="utf-8"))
            self.assertIsInstance(data, dict)

        # S30: only add-link.yml issue form in template
        forms = sorted(p.name for p in ISSUE_TEMPLATE_DIR.glob("*.yml"))
        self.assertEqual(forms, ["add-link.yml"])

    def test_every_workflow_validates_scrip_version_sets_workflow_api_and_timeouts(self) -> None:
        for name in REQUIRED_WORKFLOWS:
            raw = (WORKFLOWS_DIR / name).read_text(encoding="utf-8")
            wf = yaml.safe_load(raw)
            self.assertEqual(str((wf.get("env") or {}).get("WORKFLOW_API")), "1", name)
            self.assertIn("grep -Eq '^v[0-9]+\\.[0-9]+\\.[0-9]+$'", raw, name)
            self.assertIn(
                'scrip @ git+https://github.com/AaditJain11/scrip-core@${VERSION}', raw, name
            )
            self.assertIn("actions/checkout@v4", raw, name)
            self.assertIn("actions/setup-python@v5", raw, name)
            self.assertIn("cache-dependency-path: SCRIP_VERSION", raw, name)

            for job_name, job in wf["jobs"].items():
                expected_timeout = 15 if name == "on-setup.yml" else 10
                self.assertEqual(
                    job.get("timeout-minutes"),
                    expected_timeout,
                    f"{name}:{job_name} timeout mismatch",
                )

            if name != "template-ci.yml":
                self.assertEqual(wf["concurrency"]["group"], "scrip-state", name)
                self.assertIs(wf["concurrency"]["cancel-in-progress"], False, name)

    def test_template_ci_guarded_to_template_repo_only(self) -> None:
        wf = yaml.safe_load((WORKFLOWS_DIR / "template-ci.yml").read_text(encoding="utf-8"))
        job = wf["jobs"]["validate-template"]
        self.assertEqual(job["if"], "github.repository == 'AaditJain11/scrip-template'")

    def test_s28_committing_workflows_stage_profile_yaml(self) -> None:
        for name in ("daily.yml", "on-comment.yml", "on-add-link.yml", "index.yml", "on-setup.yml"):
            raw = (WORKFLOWS_DIR / name).read_text(encoding="utf-8")
            self.assertIn("profile.yaml", raw, f"{name} must stage profile.yaml per S28")
        # on-comment must also stage SCRIP_VERSION for /update (S36)
        self.assertIn(
            "SCRIP_VERSION",
            (WORKFLOWS_DIR / "on-comment.yml").read_text(encoding="utf-8"),
        )

    def test_moved_daily_workflow_schedule_and_dry_run_gate(self) -> None:
        wf = yaml.safe_load((WORKFLOWS_DIR / "daily.yml").read_text(encoding="utf-8"))
        triggers = wf.get("on") or wf.get(True)
        self.assertEqual(triggers["schedule"], [{"cron": "27 1 * * *"}])
        steps = wf["jobs"]["daily"]["steps"]
        run_step = next(s for s in steps if s.get("name") == "Run Scrip daily pipeline")
        commit_step = next(s for s in steps if s.get("name") == "Commit run log and state updates")
        self.assertIn("github.event_name == 'workflow_dispatch'", run_step["env"]["DRY_RUN"])
        self.assertIn("inputs.dry_run", run_step["env"]["DRY_RUN"])
        self.assertIn("python -m scrip.daily --dry-run", run_step["run"])
        self.assertIn("python -m scrip.daily", run_step["run"])
        self.assertIn("github.event_name == 'workflow_dispatch'", commit_step["if"])

    def test_moved_index_workflow_matches_b13_1_spec(self) -> None:
        raw = (WORKFLOWS_DIR / "index.yml").read_text(encoding="utf-8")
        wf = yaml.safe_load(raw)
        self.assertEqual(wf["name"], "Scrip Index")
        triggers = wf.get("on") or wf.get(True)
        self.assertEqual(triggers["schedule"], [{"cron": "27 2 * * 0"}])
        self.assertIn("workflow_dispatch", triggers)
        self.assertEqual(wf["permissions"]["contents"], "write")
        self.assertEqual(wf["permissions"]["issues"], "write")
        self.assertNotIn("GEMINI_API_KEY", raw)
        self.assertIn("python -m scrip.index", raw)

    def test_moved_add_link_form_and_workflow_schemas(self) -> None:
        tpl = yaml.safe_load((ISSUE_TEMPLATE_DIR / "add-link.yml").read_text(encoding="utf-8"))
        self.assertEqual(tpl["name"], "Add Link")
        self.assertEqual(tpl["labels"], ["scrip", "add-link"])
        ids = [f["id"] for f in tpl["body"]]
        self.assertEqual(ids, ["url", "track", "mode", "region", "kind", "understood", "gaps"])

        wf = yaml.safe_load((WORKFLOWS_DIR / "on-add-link.yml").read_text(encoding="utf-8"))
        self.assertEqual(wf["name"], "Scrip On Add Link")
        self.assertEqual(wf["concurrency"]["group"], "scrip-state")

    def test_s6_s37_config_no_comments_and_empty_state_files(self) -> None:
        sv = (REPO_ROOT / "SCRIP_VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(sv, r"^v[0-9]+\.[0-9]+\.[0-9]+$")

        for cfg_name in ("profile.yaml", "sources.yaml"):
            lines = (REPO_ROOT / cfg_name).read_text(encoding="utf-8").splitlines()
            for ln in lines:
                self.assertFalse(
                    ln.lstrip().startswith("#"),
                    f"{cfg_name} must contain no comment lines (S6)",
                )

        prof = yaml.safe_load((REPO_ROOT / "profile.yaml").read_text(encoding="utf-8"))
        self.assertEqual(prof["owner_github_username"], "AUTO")
        self.assertEqual(prof["schema_version"], 2)
        self.assertEqual(prof["track_mix"], {"finance": 1.0})
        self.assertEqual(len(prof["tracks"]["finance"]["topics"]), 13)

        srcs = yaml.safe_load((REPO_ROOT / "sources.yaml").read_text(encoding="utf-8"))
        self.assertEqual(len(srcs), 7)
        self.assertTrue(all(s["enabled"] for s in srcs))

        expected_json = {
            "threads.json": [],
            "seen.json": {},
            "queue.json": [],
            "stats.json": {"days": {}},
            "topics.json": {},
            "steering.json": {"more": {}, "mute": {}},
            "source_state.json": {},
        }
        for fn, val in expected_json.items():
            self.assertEqual(json.loads((REPO_ROOT / fn).read_text(encoding="utf-8")), val)

        self.assertFalse((REPO_ROOT / "LICENSE").exists())



    def test_on_setup_workflow_structure_t28_t32(self) -> None:
        import yaml

        wf = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "on-setup.yml").read_text(encoding="utf-8"))
        steps = wf["jobs"]["setup"]["steps"]
        by_id = {s.get("id"): (idx, s) for idx, s in enumerate(steps) if s.get("id")}
        for req_id in ("apply", "daily", "commit", "finish"):
            self.assertIn(req_id, by_id, f"Missing step id={req_id} in on-setup.yml")

        # Exact step order: apply < daily < commit < finish
        self.assertLess(by_id["apply"][0], by_id["daily"][0])
        self.assertLess(by_id["daily"][0], by_id["commit"][0])
        self.assertLess(by_id["commit"][0], by_id["finish"][0])

        # Exact if conditions
        self.assertEqual(by_id["daily"][1].get("if"), "steps.apply.outcome == 'success'")
        self.assertEqual(by_id["commit"][1].get("if"), "always() && steps.apply.outcome == 'success'")
        self.assertEqual(by_id["finish"][1].get("if"), "always()")

        # Exact env vars passed to finish
        f_env = by_id["finish"][1].get("env", {})
        self.assertEqual(f_env.get("APPLY_OUTCOME"), "${{ steps.apply.outcome }}")
        self.assertEqual(f_env.get("DAILY_OUTCOME"), "${{ steps.daily.outcome }}")
        self.assertEqual(f_env.get("COMMIT_OUTCOME"), "${{ steps.commit.outcome }}")


    def test_non_ci_workflows_guard_against_template_repo_and_never_allow_public_t36(self) -> None:
        import yaml

        wf_dir = REPO_ROOT / ".github" / "workflows"
        for wf_path in sorted(wf_dir.glob("*.yml")):
            raw = wf_path.read_text(encoding="utf-8")
            self.assertNotIn("SCRIP_ALLOW_PUBLIC", raw, f"{wf_path.name} must never set SCRIP_ALLOW_PUBLIC")
            if wf_path.name == "template-ci.yml":
                continue
            wf = yaml.safe_load(raw)
            for job_name, job in (wf.get("jobs") or {}).items():
                cond = str(job.get("if") or "")
                self.assertIn(
                    "github.repository != 'AaditJain11/scrip-template'",
                    cond,
                    f"{wf_path.name}:{job_name} missing T36 repository guard",
                )


    def test_markdown_relative_links_resolve_s64(self) -> None:
        import re

        link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
        for md_path in sorted(REPO_ROOT.rglob("*.md")):
            if any(part.startswith(".") for part in md_path.relative_to(REPO_ROOT).parts):
                continue
            for raw in link_re.findall(md_path.read_text(encoding="utf-8")):
                target = raw.strip().split("#", 1)[0]
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (md_path.parent / target).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"Broken relative link in {md_path.relative_to(REPO_ROOT)}: {raw}",
                )

if __name__ == "__main__":
    unittest.main()
