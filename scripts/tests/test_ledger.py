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


    # --- regressions for 0.5.1

    def test_bad_types_rejected_before_saving(self):
        self.merge([finding("invoices:bulk:archive")])
        bad = finding("invoices:undo:restore", current=["not", "text"])
        r = self.merge([bad, "oops"], ok=False)
        self.assertEqual(r.returncode, 2)
        self.assertIn("current must be non-empty text", r.stderr)
        self.assertIn("must be a JSON object", r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(len(self.ledger()["findings"]), 1)
        self.run_cli("report")

    def test_partial_merge_marks_nothing_not_refound(self):
        self.merge([finding("invoices:bulk:archive"), finding("users:undo:restore")])
        r = self.run_cli("merge", "--partial", self._write([finding("invoices:bulk:archive", title="Fixed title")]))
        self.assertNotIn("NOT RE-FOUND", r.stdout)
        led = self.ledger()
        self.assertEqual(len(led["audits"]), 1)
        self.assertFalse(any(f.get("not_refound_in") for f in led["findings"]))
        self.assertEqual(led["findings"][0]["title"], "Fixed title")

    def test_regression_rewrites_issue_file(self):
        self.merge([finding("invoices:bulk:archive")])
        self.run_cli("approve", "LE-001")
        self.run_cli("done", "LE-001")
        self.merge([finding("invoices:bulk:archive", title="Archive again")])
        issues = os.listdir(os.path.join(self.dir, "loose-ends", "issues"))
        self.assertEqual(issues, ["LE-001-archive-again.md"])
        body = open(os.path.join(self.dir, "loose-ends", "issues", issues[0])).read()
        self.assertIn("Status: draft", body)
        self.assertNotIn("[x]", body)

    def test_status_transitions_enforced(self):
        self.merge([finding("invoices:bulk:archive"), finding("users:undo:restore")])
        r = self.run_cli("done", "LE-001", ok=False)
        self.assertEqual(r.returncode, 1)
        self.assertIn("allowed from: approved", r.stderr)
        self.run_cli("dismiss", "LE-002", "--reason", "non-goal")
        self.assertEqual(self.run_cli("resolve", "LE-002", ok=False).returncode, 1)
        self.assertEqual(self.run_cli("reopen", "LE-001", ok=False).returncode, 1)
        self.run_cli("reopen", "LE-002")
        self.assertEqual(self.ledger()["findings"][1]["status"], "draft")

    def test_edit_text_and_verified(self):
        self.merge([finding("invoices:bulk:archive", verified=False)])
        self.run_cli("approve", "LE-001")
        self.run_cli("edit", "LE-001", "interpretations", "Checked: no batch path exists.")
        self.run_cli("edit", "LE-001", "verified", "true")
        f = self.ledger()["findings"][0]
        self.assertTrue(f["verified"])
        issue = os.listdir(os.path.join(self.dir, "loose-ends", "issues"))[0]
        body = open(os.path.join(self.dir, "loose-ends", "issues", issue)).read()
        self.assertIn("Checked: no batch path exists.", body)
        self.assertNotIn("UNVERIFIED", body)

    def _inventory(self, text):
        os.makedirs(os.path.join(self.dir, "loose-ends"), exist_ok=True)
        with open(os.path.join(self.dir, "loose-ends", "inventory.md"), "w") as fh:
            fh.write(text)

    def _report(self):
        with open(os.path.join(self.dir, "loose-ends", "REPORT.md")) as fh:
            return fh.read()

    def test_pipe_in_area_name_escaped(self):
        self._inventory("# Inventory\n\n## Users | Teams (`invoices`)\n")
        self.merge([finding("invoices:bulk:archive")])
        self.assertIn("| Users \\| Teams |", self._report())

    def test_feature_comes_from_key_and_shows_inventory_name(self):
        self._inventory("# Inventory\n\n## Billing (`invoices`)\n\n## Users (`users`)\n")
        self.merge([finding("invoices:bulk:archive", feature="Invoices and billing"),
                    finding("users:team:invite", feature=None)])
        led = self.ledger()
        self.assertEqual([f["feature"] for f in led["findings"]], ["invoices", "users"])
        report = self._report()
        self.assertIn("| LE-001 | archive for invoices | Billing |", report)
        self.assertIn("Feature: Billing", report)
        out = self.run_cli("plan", "--suggest").stdout
        self.assertIn("Billing: archive for invoices", out)

    def test_categories_kept_per_command(self):
        self.merge([finding("invoices:bulk:archive", category="bulk-scale")])
        self.run_cli("merge", self._write([finding("invoices:bulk:archive", category="sharing")]), "--partial")
        f = self.ledger()["findings"][0]
        self.assertEqual(f["categories"], {"power": "bulk-scale", "collab": "sharing"})
        self.assertNotIn("category", f)
        report = self._report()
        self.assertIn("## Power user findings by category", report)
        self.assertIn("## Collaboration exits by category", report)

    def test_old_single_category_is_upgraded_on_load(self):
        self.merge([finding("invoices:bulk:archive")])
        p = os.path.join(self.dir, "loose-ends", "ledger.json")
        led = self.ledger()
        led["findings"][0]["category"] = "errors"
        led["findings"][0]["feature"] = "Invoices"
        with open(p, "w") as fh:
            json.dump(led, fh)
        self.run_cli("report")
        self.assertIn("## UI surface findings by category", self._report())
        self.run_cli("edit", "LE-001", "title", "Bulk archive")
        f = self.ledger()["findings"][0]
        self.assertEqual((f["categories"], f["feature"]), ({"surface": "errors"}, "invoices"))

    def test_filtered_merge_marks_nothing_not_refound(self):
        self.merge([finding("invoices:bulk:archive"), finding("invoices:history:audit-log")])
        r = self.run_cli("merge", self._write([finding("invoices:bulk:archive")]), "--filtered")
        self.assertNotIn("NOT RE-FOUND", r.stdout)
        led = self.ledger()
        self.assertEqual(len(led["audits"]), 2)
        self.assertTrue(led["audits"][1]["scope"]["filtered"])
        self.assertNotIn("not_refound_in", led["findings"][1])
        self.assertIn("filtered", self._report())
        # an unfiltered merge of the same file does flag it
        r = self.run_cli("merge", self._write([finding("invoices:bulk:archive")]))
        self.assertIn("NOT RE-FOUND", r.stdout)

    def test_filtered_or_out_of_scope_refind_adds_evidence(self):
        first = finding("invoices:exceptions:retry", "medium", "S", instances=["one"],
                        evidence=[{"file": "a.py:1", "note": "first"}])
        self.merge([first])
        again = finding("invoices:exceptions:retry", "low", "M", current="Narrower wording.", category="errors",
                        instances=["two"], evidence=[{"file": "b.py:2", "note": "second"}],
                        workaround={"tool": "admin-console", "description": "Read the logs.", "load_bearing": False})
        r = self.run_cli("merge", self._write([again]), "--lenses", "surface")
        self.assertIn("RATED DIFFERENTLY, KEPT", r.stdout)
        f = self.ledger()["findings"][0]
        self.assertEqual(f["current"], "Only one at a time.")
        self.assertEqual((f["severity"], f["effort"]), ("medium", "S"))
        self.assertEqual([e["file"] for e in f["evidence"]], ["a.py:1", "b.py:2"])
        self.assertEqual(f["instances"], ["one", "two"])
        self.assertEqual(f["categories"], {"surface": "errors"})
        self.assertEqual(f["workaround"]["tool"], "admin-console")
        self.assertIn("Admin panel, server shell or logs", self._report())
        # a regular re-audit of the same lens still takes the fresh text
        self.merge([finding("invoices:exceptions:retry", current="Fresh wording.")])
        f = self.ledger()["findings"][0]
        self.assertEqual(f["current"], "Fresh wording.")
        self.assertEqual(f["categories"], {"surface": "errors"})

    def test_risk_goes_first_in_plan(self):
        self.merge([finding("invoices:bulk:archive", "medium", "S"),
                    finding("invoices:undo:restore", "high", "L", risk="data-loss")])
        out = self.run_cli("plan", "--suggest").stdout
        self.assertLess(out.index("Data loss and security"), out.index("Quick wins"))
        self.assertLess(out.index("LE-002"), out.index("LE-001"))
        self.run_cli("edit", "LE-002", "risk", "none")
        self.assertNotIn("risk", self.ledger()["findings"][1])
        self.run_cli("edit", "LE-001", "risk", "security")
        self.assertIn("Risk: Security", self._report())
        self.assertEqual(self.run_cli("edit", "LE-001", "risk", "bad", ok=False).returncode, 2)
        self.assertEqual(self.merge([finding("x:bulk:y", risk="maybe")], ok=False).returncode, 2)

    def _write(self, findings):
        p = os.path.join(self.dir, "part.json")
        with open(p, "w") as fh:
            json.dump(findings, fh)
        return p


    # --- plan
    def test_plan_suggest_orders_waves(self):
        self.merge([finding("a:bulk:low", "low"), finding("a:undo:big", "high", "L"),
                    finding("a:api:quick", "medium", "S"), finding("b:api:bug", "medium", "S", tracker="Bug"),
                    finding("a:search:mid", "medium", "M")])
        r = self.run_cli("plan")
        ids = r.stdout.strip().splitlines()[-1]
        # quick wins (bug first), then high larger, then medium larger; low deferred
        self.assertEqual(ids, "ids: LE-004,LE-003,LE-002,LE-005")
        self.assertIn("1 deferred", r.stdout)
        self.assertIn("LE-001", self.run_cli("plan", "--include-low").stdout.splitlines()[-1])

    def test_plan_set_approve_and_next(self):
        self.merge([finding("a:bulk:one"), finding("a:undo:two"), finding("a:api:three")])
        self.assertEqual(self.run_cli("plan", "--set", "LE-002,LE-001", ok=False).returncode, 1)
        self.run_cli("plan", "--set", "LE-002,LE-001", "--approve")
        led = self.ledger()
        self.assertEqual([f["status"] for f in led["findings"]], ["approved", "approved", "draft"])
        self.assertTrue(self.run_cli("plan", "--next").stdout.startswith("LE-002\tapproved\t0 of 2"))
        self.run_cli("done", "LE-002")
        self.assertTrue(self.run_cli("plan", "--next").stdout.startswith("LE-001"))
        plan = open(os.path.join(self.dir, "loose-ends", "PLAN.md")).read()
        self.assertIn("[x] LE-002", plan)
        self.assertIn("Next: LE-001", plan)
        self.run_cli("dismiss", "LE-001", "--reason", "later")
        self.assertIn("plan complete", self.run_cli("plan", "--next").stdout)
        self.run_cli("plan", "--clear")
        self.assertFalse(os.path.exists(os.path.join(self.dir, "loose-ends", "PLAN.md")))

    # --- 0.6.0-rc2: file hand-back, dupes, plan staleness, report copy
    def _file(self, name, findings):
        p = os.path.join(self.dir, name)
        with open(p, "w") as fh:
            json.dump(findings, fh)
        return p

    def test_check_and_multi_file_merge(self):
        a = self._file("a.json", [finding("invoices:bulk:archive")])
        b = self._file("b.json", {"findings": [finding("users:undo:restore")], "commit": "abc123"})
        self.assertIn("ok: 2 finding(s) in 2 file(s)", self.run_cli("check", a, b).stdout)
        dup = self._file("c.json", [finding("invoices:bulk:archive")])
        r = self.run_cli("check", a, dup, ok=False)
        self.assertEqual(r.returncode, 2)
        self.assertIn("duplicate keys", r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.dir, "loose-ends", "ledger.json")))
        self.run_cli("merge", a, b, "--lenses", "bulk,undo")
        led = self.ledger()
        self.assertEqual(len(led["findings"]), 2)
        self.assertEqual(led["audits"][0]["commit"], "abc123")
        self.assertEqual(led["audits"][0]["scope"]["lenses"], ["bulk", "undo"])
        self.assertEqual(self.run_cli("merge", a, "--lenses", "nope", ok=False).returncode, 2)

    def test_dupes_flags_cross_area_overlap(self):
        x = finding("billing:undo:void-invoice", title="Void a sent invoice and notify the customer",
                    current="Sent invoices cannot be voided or corrected; the customer is never told.",
                    expected="Void a sent invoice with a reason and email the customer a correction notice.",
                    done=["Void with reason", "Customer gets a correction email"])
        y = finding("email:undo:retract-invoice-email", title="Retract or correct an emailed invoice",
                    current="Once an invoice email is sent it cannot be voided or corrected.",
                    expected="Send a correction notice when an invoice is voided.",
                    done=["Correction email sent on void"])
        z = finding("users:bulk:invite", title="Invite many users from a CSV",
                    current="Users are invited one at a time.", expected="Upload a CSV of emails.",
                    done=["CSV upload invites each row"])
        out = self.run_cli("dupes", self._file("d.json", [x, y, z])).stdout
        self.assertIn("billing:undo:void-invoice  <->  email:undo:retract-invoice-email", out)
        self.assertNotIn("users:bulk:invite", out)
        same = finding("billing:undo:void-again", title=x["title"], current=x["current"],
                       expected=x["expected"], done=x["done"])
        self.assertIn("no likely duplicates", self.run_cli("dupes", self._file("e.json", [x, same])).stdout)
        self.assertIn("<->", self.run_cli("dupes", "--same-area", self._file("e.json", [x, same])).stdout)

    def test_plan_flags_new_findings_after_acceptance(self):
        self.merge([finding("a:bulk:one"), finding("a:undo:two")])
        self.run_cli("plan", "--set", "LE-001", "--approve")
        r = self.merge([finding("a:bulk:one"), finding("a:undo:two"), finding("b:api:new", "high")])
        self.assertIn("PLAN: 1 open finding(s) arrived since the plan was accepted, 1 Blocker/High (LE-003)",
                      r.stdout)
        plan = open(os.path.join(self.dir, "loose-ends", "PLAN.md")).read()
        self.assertIn("Out of date: 1 open finding(s)", plan.replace("**", ""))
        self.run_cli("plan", "--set", "LE-001,LE-002,LE-003", "--approve")
        self.assertNotIn("Out of date", open(os.path.join(self.dir, "loose-ends", "PLAN.md")).read())

    def test_report_copy(self):
        self.merge([finding("a:bulk:one")])
        out = os.path.join(self.dir, "copies")
        os.makedirs(out)
        self.run_cli("report", "--out", out)
        self.assertTrue(open(os.path.join(out, "REPORT.md")).read().startswith("# Loose ends report"))

if __name__ == "__main__":
    unittest.main()
