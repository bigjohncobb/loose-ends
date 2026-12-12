import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ledger.py")


def finding(key, sev="medium", effort="S", **kw):
    feat, lens, cap = key.split(":")
    f = {
        "key": key, "title": f"{cap} for {feat}", "feature": feat.capitalize(), "lens": lens,
        "severity": sev, "effort": effort, "tracker": "Feature",
        "current": "Only one at a time.", "expected": "Many at once.",
        "context": "See controller.", "scope": "Invoices list.",
        "done": ["User can select many", "Action applies to all"],
        "evidence": [{"file": "app/x.rb:10", "note": "single-record only"}],
        "root_cause": "never-considered", "change_type": ["ui", "api"],
    }
    f.update(kw)
    return f


class LedgerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args, ok=True):
        r = subprocess.run([sys.executable, SCRIPT, "--dir", self.dir, *args], capture_output=True, text=True)
        if ok:
            self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def merge(self, findings, scope=None, ok=True):
        data = {"findings": findings}
        if scope:
            data["scope"] = scope
        p = os.path.join(self.dir, "in.json")
        with open(p, "w") as fh:
            json.dump(data, fh)
        return self.run_cli("merge", p, ok=ok)

    def ledger(self):
        with open(os.path.join(self.dir, "loose-ends", "ledger.json")) as fh:
            return json.load(fh)

    def test_ids_are_stable_and_report_rendered(self):
        self.merge([finding("invoices:bulk:archive", "high"), finding("invoices:history:audit-log", "low", "L")])
        self.merge([finding("invoices:bulk:archive", "high"), finding("invoices:history:audit-log", "low", "L"),
                    finding("users:team:invite", "medium", "M")])
        led = self.ledger()
        ids = {f["key"]: f["id"] for f in led["findings"]}
        self.assertEqual(ids["invoices:bulk:archive"], "LE-001")
        self.assertEqual(ids["users:team:invite"], "LE-003")
        report = open(os.path.join(self.dir, "loose-ends", "REPORT.md")).read()
        self.assertIn("Quick wins", report)
        self.assertIn("LE-001", report)
        self.assertIn("Draft issues for review", report)

    def test_dismissed_is_suppressed(self):
        self.merge([finding("invoices:bulk:archive")])
        self.run_cli("dismiss", "LE-1", "--reason", "non-goal")
        r = self.merge([finding("invoices:bulk:archive")])
        self.assertIn("SUPPRESSED", r.stdout)
        self.assertEqual(self.ledger()["findings"][0]["status"], "dismissed")

    def test_done_then_found_again_reopens(self):
        self.merge([finding("invoices:bulk:archive")])
        self.run_cli("approve", "all")
        self.run_cli("done", "LE-001")
        r = self.merge([finding("invoices:bulk:archive")])
        self.assertIn("REOPENED", r.stdout)
        f = self.ledger()["findings"][0]
        self.assertEqual(f["status"], "draft")
        self.assertTrue(f["regressed"])

    def test_not_refound_only_within_scope(self):
        self.merge([finding("invoices:bulk:archive"), finding("users:team:invite")])
        r = self.merge([], scope={"features": ["invoices"], "lenses": ["bulk"]})
        self.assertIn("NOT RE-FOUND", r.stdout)
        led = self.ledger()
        flagged = [f["id"] for f in led["findings"] if f.get("not_refound_in")]
        self.assertEqual(flagged, ["LE-001"])

    def test_approve_writes_issue_file(self):
        self.merge([finding("invoices:bulk:archive", "blocker"), finding("users:team:invite", "low")])
        self.run_cli("approve", "drafts:high")
        issues = os.listdir(os.path.join(self.dir, "loose-ends", "issues"))
        self.assertEqual(len(issues), 1)
        body = open(os.path.join(self.dir, "loose-ends", "issues", issues[0])).read()
        self.assertIn("Priority: urgent", body)
        self.assertIn("## What Done Looks Like", body)

    def test_invalid_input_rejected(self):
        bad = finding("invoices:bulk:archive")
        del bad["done"]
        r = self.merge([bad, finding("Invoices:bulk:x")], ok=False)
        self.assertEqual(r.returncode, 2)
        self.assertFalse(os.path.exists(os.path.join(self.dir, "loose-ends", "ledger.json")))

    def test_edit_severity(self):
        self.merge([finding("invoices:bulk:archive")])
        self.run_cli("edit", "LE-001", "severity", "High")
        self.assertEqual(self.ledger()["findings"][0]["severity"], "high")


    def test_power_category_and_unverified_render(self):
        self.merge([finding("billing:keyboard:shortcuts", "medium", "M", category="speed-keyboard",
                            verified=False, instances=["/invoices list", "/tickets list"],
                            interpretations="May be deliberate: the product targets occasional users.")])
        report = open(os.path.join(self.dir, "loose-ends", "REPORT.md")).read()
        self.assertIn("## Power user findings by category", report)
        self.assertIn("### Speed and keyboard efficiency (1)", report)
        self.assertIn("(unverified)", report)
        self.run_cli("approve", "all")
        issue = os.listdir(os.path.join(self.dir, "loose-ends", "issues"))[0]
        body = open(os.path.join(self.dir, "loose-ends", "issues", issue)).read()
        self.assertIn("Root cause: never-considered · Change: ui, api · Power user: Speed", body)
        self.assertIn("Instances (same root cause):", body)
        self.assertIn("Other readings:", body)
        self.assertIn("UNVERIFIED", body)

    def test_new_fields_validated(self):
        r = self.merge([finding("billing:scale:paging", root_cause="laziness"),
                        finding("billing:search:global", category="nope", change_type="database")], ok=False)
        self.assertEqual(r.returncode, 2)
        self.assertIn("root_cause", r.stderr)
        self.assertIn("category", r.stderr)
        self.assertIn("change_type", r.stderr)

    def test_surface_category_renders_own_section(self):
        self.merge([finding("billing:surface:job-status", "high", "S", category="system-state",
                            change_type=["ui", "computation"], root_cause="admin-only"),
                    finding("billing:keyboard:shortcuts", category="speed-keyboard")])
        report = open(os.path.join(self.dir, "loose-ends", "REPORT.md")).read()
        self.assertIn("## UI surface findings by category", report)
        self.assertIn("### System state and health (1)", report)
        self.assertIn("## Power user findings by category", report)
        self.assertIn("`SURFACE.md`", report)
        out = self.run_cli("show", "LE-001").stdout
        self.assertIn("Root cause: admin-only · Change: ui, computation · UI surface: System state", out)

    def test_serendipity_is_opt_in_for_not_refound(self):
        self.merge([finding("library:serendipity:empty-search", "low", "S", category="transitional",
                            change_type=["ui", "computation"]),
                    finding("library:bulk:tag-books")])
        r = self.merge([])  # a default full audit finds nothing
        led = self.ledger()
        flagged = {f["key"] for f in led["findings"] if f.get("not_refound_in")}
        self.assertEqual(flagged, {"library:bulk:tag-books"})
        self.assertIn("all core lenses", r.stdout)
        report = open(os.path.join(self.dir, "loose-ends", "REPORT.md")).read()
        self.assertIn("## Serendipity opportunities by dimension", report)

    def test_workaround_and_collab(self):
        self.merge([finding("billing:team:comment-threads", "medium", "M", category="conversation",
                            workaround={"tool": "email-chat", "description": "Invoice questions go to email.",
                                        "load_bearing": True}),
                    finding("billing:adjacent:send-to-accounting", "high", "M",
                            workaround={"tool": "spreadsheet", "description": "Weekly CSV to the accountant."})])
        report = open(os.path.join(self.dir, "loose-ends", "REPORT.md")).read()
        self.assertIn("## Findings by workaround", report)
        self.assertIn("### Email and chat threads (1, 1 load-bearing)", report)
        self.assertIn("## Collaboration exits by category", report)
        out = self.run_cli("show", "LE-001").stdout
        self.assertIn("Workaround today: Email and chat threads: Invoice questions go to email. **Load-bearing**", out)
        bad = self.merge([finding("billing:bulk:x", workaround={"tool": "fax", "description": "x"})], ok=False)
        self.assertEqual(bad.returncode, 2)
        self.assertIn("workaround", bad.stderr)

    def test_change_type_string_accepted(self):
        self.merge([finding("billing:scale:paging", change_type="ui")])
        self.assertEqual(self.ledger()["findings"][0]["change_type"], ["ui"])


if __name__ == "__main__":
    unittest.main()
