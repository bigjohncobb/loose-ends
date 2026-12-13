import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "findings.py")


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


class FindingsTest(unittest.TestCase):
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

    def stored(self):
        with open(os.path.join(self.dir, "loose-ends", "findings.json")) as fh:
            return json.load(fh)

    def test_ids_are_stable_and_report_rendered(self):
        self.merge([finding("invoices:bulk:archive", "high"), finding("invoices:history:audit-log", "low", "L")])
        self.merge([finding("invoices:bulk:archive", "high"), finding("invoices:history:audit-log", "low", "L"),
                    finding("users:team:invite", "medium", "M")])
        led = self.stored()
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
        self.assertEqual(self.stored()["findings"][0]["status"], "dismissed")

    def test_done_then_found_again_reopens(self):
        self.merge([finding("invoices:bulk:archive")])
        self.run_cli("approve", "all")
        self.run_cli("done", "LE-001")
        r = self.merge([finding("invoices:bulk:archive")])
        self.assertIn("REOPENED", r.stdout)
        f = self.stored()["findings"][0]
        self.assertEqual(f["status"], "draft")
        self.assertTrue(f["regressed"])

    def test_not_refound_only_within_scope(self):
        self.merge([finding("invoices:bulk:archive"), finding("users:team:invite")])
        r = self.merge([], scope={"features": ["invoices"], "lenses": ["bulk"]})
        self.assertIn("NOT RE-FOUND", r.stdout)
        led = self.stored()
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
        self.assertFalse(os.path.exists(os.path.join(self.dir, "loose-ends", "findings.json")))

    def test_edit_severity(self):
        self.merge([finding("invoices:bulk:archive")])
        self.run_cli("edit", "LE-001", "severity", "High")
        self.assertEqual(self.stored()["findings"][0]["severity"], "high")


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
        led = self.stored()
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
        self.assertEqual(self.stored()["findings"][0]["change_type"], ["ui"])


    # --- regressions for 0.5.1

    def test_bad_types_rejected_before_saving(self):
        self.merge([finding("invoices:bulk:archive")])
        bad = finding("invoices:undo:restore", current=["not", "text"])
        r = self.merge([bad, "oops"], ok=False)
        self.assertEqual(r.returncode, 2)
        self.assertIn("current must be non-empty text", r.stderr)
        self.assertIn("must be a JSON object", r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(len(self.stored()["findings"]), 1)
        self.run_cli("report")

    def test_partial_merge_marks_nothing_not_refound(self):
        self.merge([finding("invoices:bulk:archive"), finding("users:undo:restore")])
        r = self.run_cli("merge", "--partial", self._write([finding("invoices:bulk:archive", title="Fixed title")]))
        self.assertNotIn("NOT RE-FOUND", r.stdout)
        led = self.stored()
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
        self.assertEqual(self.stored()["findings"][1]["status"], "draft")

    def test_edit_text_and_verified(self):
        self.merge([finding("invoices:bulk:archive", verified=False)])
        self.run_cli("approve", "LE-001")
        self.run_cli("edit", "LE-001", "interpretations", "Checked: no batch path exists.")
        self.run_cli("edit", "LE-001", "verified", "true")
        f = self.stored()["findings"][0]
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
        led = self.stored()
        self.assertEqual([f["feature"] for f in led["findings"]], ["invoices", "users"])
        report = self._report()
        self.assertIn("| LE-001 | archive for invoices | Billing |", report)
        self.assertIn("Feature: Billing", report)
        out = self.run_cli("plan", "--suggest").stdout
        self.assertIn("Billing: archive for invoices", out)

    def test_categories_kept_per_command(self):
        self.merge([finding("invoices:bulk:archive", category="bulk-scale")])
        self.run_cli("merge", self._write([finding("invoices:bulk:archive", category="sharing")]), "--partial")
        f = self.stored()["findings"][0]
        self.assertEqual(f["categories"], {"power": "bulk-scale", "collab": "sharing"})
        self.assertNotIn("category", f)
        report = self._report()
        self.assertIn("## Power user findings by category", report)
        self.assertIn("## Collaboration exits by category", report)

    def test_old_single_category_is_upgraded_on_load(self):
        self.merge([finding("invoices:bulk:archive")])
        p = os.path.join(self.dir, "loose-ends", "findings.json")
        led = self.stored()
        led["findings"][0]["category"] = "errors"
        led["findings"][0]["feature"] = "Invoices"
        with open(p, "w") as fh:
            json.dump(led, fh)
        self.run_cli("report")
        self.assertIn("## UI surface findings by category", self._report())
        self.run_cli("edit", "LE-001", "title", "Bulk archive")
        f = self.stored()["findings"][0]
        self.assertEqual((f["categories"], f["feature"]), ({"surface": "errors"}, "invoices"))

    def test_filtered_merge_marks_nothing_not_refound(self):
        self.merge([finding("invoices:bulk:archive"), finding("invoices:history:audit-log")])
        r = self.run_cli("merge", self._write([finding("invoices:bulk:archive")]), "--filtered")
        self.assertNotIn("NOT RE-FOUND", r.stdout)
        led = self.stored()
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
        f = self.stored()["findings"][0]
        self.assertEqual(f["current"], "Only one at a time.")
        self.assertEqual((f["severity"], f["effort"]), ("medium", "low"))
        self.assertEqual([e["file"] for e in f["evidence"]], ["a.py:1", "b.py:2"])
        self.assertEqual(f["instances"], ["one", "two"])
        self.assertEqual(f["categories"], {"surface": "errors"})
        self.assertEqual(f["workaround"]["tool"], "admin-console")
        self.assertIn("Admin panel, server shell or logs", self._report())
        # a regular re-audit of the same lens still takes the fresh text
        self.merge([finding("invoices:exceptions:retry", current="Fresh wording.")])
        f = self.stored()["findings"][0]
        self.assertEqual(f["current"], "Fresh wording.")
        self.assertEqual(f["categories"], {"surface": "errors"})

    def test_risk_goes_first_in_plan(self):
        self.merge([finding("invoices:bulk:archive", "medium", "S"),
                    finding("invoices:undo:restore", "high", "L", risk="data-loss")])
        out = self.run_cli("plan", "--suggest").stdout
        self.assertLess(out.index("Data loss and security"), out.index("Quick wins"))
        self.assertLess(out.index("LE-002"), out.index("LE-001"))
        self.run_cli("edit", "LE-002", "risk", "none")
        self.assertNotIn("risk", self.stored()["findings"][1])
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
        led = self.stored()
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
        self.assertFalse(os.path.exists(os.path.join(self.dir, "loose-ends", "findings.json")))
        self.run_cli("merge", a, b, "--lenses", "bulk,undo")
        led = self.stored()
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



    def test_effort_scale_and_old_values(self):
        self.merge([finding("a:bulk:one", "medium", "S"), finding("a:undo:two", "high", "xhigh"),
                    finding("a:api:three", "medium", "Medium")])
        self.assertEqual([f["effort"] for f in self.stored()["findings"]], ["low", "xhigh", "medium"])
        self.run_cli("edit", "LE-001", "effort", "L")
        self.assertEqual(self.stored()["findings"][0]["effort"], "high")
        self.run_cli("edit", "LE-001", "effort", "xhigh")
        r = self.run_cli("edit", "LE-001", "effort", "huge", ok=False)
        self.assertNotEqual(r.returncode, 0)
        # a findings file written with S/M/L is upgraded when it is read
        path = os.path.join(self.dir, "loose-ends", "findings.json")
        with open(path) as fh:
            led = json.load(fh)
        led["findings"][2]["effort"] = "S"
        with open(path, "w") as fh:
            json.dump(led, fh)
        self.run_cli("report")
        self.assertIn("| LE-003 | three for a | a | api | low |", self._report())
        self.run_cli("approve", "LE-002")
        self.assertEqual(self.stored()["findings"][2]["effort"], "low")

    def test_old_ledger_json_is_renamed(self):
        self.merge([finding("a:bulk:one")])
        base = os.path.join(self.dir, "loose-ends")
        os.rename(os.path.join(base, "findings.json"), os.path.join(base, "ledger.json"))
        r = self.run_cli("status")
        self.assertIn("renamed", r.stderr)
        self.assertTrue(os.path.exists(os.path.join(base, "findings.json")))
        self.assertFalse(os.path.exists(os.path.join(base, "ledger.json")))
        self.assertEqual(self.stored()["findings"][0]["id"], "LE-001")

FAKE_GH = r'''
import json, os, sys
log = os.environ["FAKE_GH_LOG"]
args = sys.argv[1:]
stdin = sys.stdin.read() if "--body-file" in args else ""
with open(log, "a") as fh:
    fh.write(json.dumps({"args": args, "stdin": stdin}) + "\n")
if args[:2] == ["repo", "view"]:
    if os.environ.get("FAKE_GH_NOREPO"):
        sys.stderr.write("no git remotes found\n"); sys.exit(1)
    repo = args[-1] if len(args) > 6 else "acme/app"
    print(repo + " " + ("READ" if repo.startswith("upstream/") else "ADMIN"))
elif args[0] == "api" and args[1].endswith("/labels"):
    print("bug\nenhancement\nloose-ends")
elif args[0] == "api" and args[1] == "repos/acme/app/issues/9":
    print("#9 Team invites (closed, not_planned, 0 +1) by owner [OWNER]\nhttps://github.com/acme/app/issues/9\n\nInvite teammates")
elif args[0] == "api" and args[1].startswith("repos/acme/app/issues/9/comments"):
    print("\n--- owner [OWNER] 2026-01-01\nNo plans to add teams.")
elif args[0] == "api" and "/issues?" in args[1]:
    # already shaped, as the --jq filter would print it; pull requests already dropped
    print(json.dumps({"number": 7, "title": "Bulk archive invoices please", "state": "open", "thumbs": 12,
                      "url": "https://github.com/acme/app/issues/7", "body": "Archiving invoices one by one is slow"}))
    print(json.dumps({"number": 9, "title": "Team invites", "state": "closed", "state_reason": "not_planned",
                      "url": "https://github.com/acme/app/issues/9", "body": "Invite teammates by email"}))
elif args[:2] == ["issue", "create"]:
    n = sum(1 for l in open(log) if '"create"' in l)
    if os.environ.get("FAKE_GH_FAIL_AT") == str(n):
        sys.stderr.write("HTTP 502\n"); sys.exit(1)
    repo = args[args.index("--repo") + 1]
    print(f"https://github.com/{repo}/issues/{100 + n}")
elif args[:2] in (["issue", "close"], ["issue", "comment"]):
    print("ok")
'''


class GithubTest(unittest.TestCase):
    # FindingsTest's helpers, without inheriting (and re-running) its tests
    run_cli, merge, stored, _report = FindingsTest.run_cli, FindingsTest.merge, FindingsTest.stored, FindingsTest._report
    tearDown = FindingsTest.tearDown

    def setUp(self):
        FindingsTest.setUp(self)
        self.gh = os.path.join(self.dir, "fake_gh.py")
        with open(self.gh, "w") as fh:
            fh.write(FAKE_GH)
        self.log = os.path.join(self.dir, "gh.log")
        self.env = {"LOOSE_ENDS_GH": "", "FAKE_GH_LOG": self.log}
        # a wrapper so the script can exec it directly
        self.wrapper = os.path.join(self.dir, "gh")
        with open(self.wrapper, "w") as fh:
            fh.write(f"#!/bin/sh\nexec {sys.executable} {self.gh} \"$@\"\n")
        os.chmod(self.wrapper, 0o755)
        self.env["LOOSE_ENDS_GH"] = self.wrapper
        self.merge([finding("invoices:bulk:archive", "high"), finding("invoices:undo:restore", tracker="Bug"),
                    finding("users:team:invite", "low")])
        self.run_cli("approve", "LE-001,LE-002")

    def gh_cli(self, *args, ok=True, **env):
        e = {**os.environ, **self.env, **env}
        r = subprocess.run([sys.executable, SCRIPT, "--dir", self.dir, "github", *args],
                           capture_output=True, text=True, env=e)
        if ok:
            self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def calls(self, verb=None):
        if not os.path.exists(self.log):
            return []
        with open(self.log) as fh:
            rows = [json.loads(l) for l in fh]
        return [c for c in rows if verb is None or c["args"][:2] == verb]

    def test_files_approved_issues_once_and_records_links(self):
        r = self.gh_cli("approved")
        self.assertIn("filed https://github.com/acme/app/issues/101  LE-001", r.stdout)
        creates = self.calls(["issue", "create"])
        self.assertEqual(len(creates), 2)
        first = creates[0]
        self.assertEqual(first["args"][first["args"].index("--title") + 1], "archive for invoices")
        self.assertNotIn("# LE-001", first["stdin"])
        self.assertNotIn("Title: ", first["stdin"])
        self.assertIn("## What Done Looks Like", first["stdin"])
        self.assertIn("Filed from loose-ends: LE-001 · `invoices:bulk:archive`", first["stdin"])
        f = self.stored()["findings"][0]
        self.assertEqual(f["github"]["number"], 101)
        self.assertEqual(f["github"]["repo"], "acme/app")
        self.assertIn("filed on GitHub", f["history"][-1]["event"])
        self.assertIn("GitHub [#101](https://github.com/acme/app/issues/101)", self._report())
        issue = [n for n in os.listdir(os.path.join(self.dir, "loose-ends", "issues")) if n.startswith("LE-001")][0]
        with open(os.path.join(self.dir, "loose-ends", "issues", issue)) as fh:
            self.assertIn("GitHub: https://github.com/acme/app/issues/101", fh.read())
        # filing again changes nothing
        r = self.gh_cli("approved", "LE-001")
        self.assertIn("already filed: LE-001", r.stdout)
        self.assertIn("nothing to file", r.stdout)
        self.assertEqual(len(self.calls(["issue", "create"])), 2)

    def test_drafts_are_refused(self):
        r = self.gh_cli("LE-001,LE-003", ok=False)
        self.assertEqual(r.returncode, 1)
        self.assertIn("LE-003 (draft)", r.stderr)
        self.assertEqual(self.calls(["issue", "create"]), [])

    def test_dry_run_checks_but_files_nothing(self):
        r = self.gh_cli("approved", "--dry-run", "--tracker-labels")
        self.assertIn("would file in acme/app: LE-001", r.stdout)
        self.assertIn("[labels: bug]", r.stdout)
        self.assertEqual(self.calls(["issue", "create"]), [])
        self.assertNotIn("github", self.stored()["findings"][0])
        r = self.gh_cli("approved", "--dry-run", "--label", "triage", ok=False)
        self.assertIn("labels missing in acme/app: triage", r.stderr)

    def test_labels_and_repo(self):
        self.gh_cli("LE-002", "--repo", "other/repo", "--label", "loose-ends", "--tracker-labels")
        a = self.calls(["issue", "create"])[0]["args"]
        self.assertEqual(a[a.index("--repo") + 1], "other/repo")
        labels = [a[i + 1] for i, x in enumerate(a) if x == "--label"]
        self.assertEqual(labels, ["loose-ends", "bug"])

    def test_failure_midway_keeps_what_was_filed(self):
        r = self.gh_cli("approved", ok=False, FAKE_GH_FAIL_AT="2")
        self.assertIn("after 1 filed", r.stderr)
        led = self.stored()["findings"]
        self.assertIn("github", led[0])
        self.assertNotIn("github", led[1])
        self.gh_cli("approved")
        self.assertEqual(self.stored()["findings"][1]["github"]["number"], 103)

    def test_no_repository_or_no_gh(self):
        r = self.gh_cli("approved", ok=False, FAKE_GH_NOREPO="1")
        self.assertIn("gh can't see the repository", r.stderr)
        r = self.gh_cli("approved", ok=False, LOOSE_ENDS_GH=os.path.join(self.dir, "missing-gh"))
        self.assertIn("isn't installed", r.stderr)
        self.assertEqual(self.calls(["issue", "create"]), [])

    def test_close_done_findings(self):
        self.gh_cli("approved")
        self.run_cli("done", "LE-001", "--note", "branch fix-archive")
        r = self.gh_cli("--close", "--dry-run")
        self.assertIn("would close acme/app#101", r.stdout)
        self.assertEqual(self.calls(["issue", "close"]), [])
        r = self.gh_cli("--close")
        self.assertIn("closed https://github.com/acme/app/issues/101", r.stdout)
        a = self.calls(["issue", "comment"])[0]["args"]
        self.assertEqual(a[2], "101")
        self.assertIn("Fixed (LE-001, loose-ends): done: branch fix-archive", a[a.index("--body") + 1])
        self.assertEqual(self.calls(["issue", "close"])[0]["args"][:3], ["issue", "close", "101"])
        self.assertEqual(self.stored()["findings"][0]["github"]["closed"][:4], self.stored()["audits"][0]["date"][:4])
        self.assertIn("(closed)", self._report())
        r = self.gh_cli("--close", "LE-001,LE-002")
        self.assertIn("still open in loose-ends, not closed: LE-002", r.stdout)
        self.assertIn("nothing to close", r.stdout)
        self.assertEqual(len(self.calls(["issue", "close"])), 1)

    def test_someone_elses_repository_needs_not_mine(self):
        r = self.gh_cli("approved", "--repo", "upstream/project", "--dry-run")
        self.assertIn("WARNING: upstream/project isn't yours to triage (your access: READ)", r.stdout)
        r = self.gh_cli("approved", "--repo", "upstream/project", ok=False)
        self.assertIn("Nothing filed", r.stderr)
        self.assertEqual(self.calls(["issue", "create"]), [])
        self.gh_cli("LE-001", "--repo", "upstream/project", "--not-mine")
        self.assertEqual(self.stored()["findings"][0]["github"]["repo"], "upstream/project")


class DecideTest(unittest.TestCase):
    run_cli, merge, stored, _report = FindingsTest.run_cli, FindingsTest.merge, FindingsTest.stored, FindingsTest._report
    setUp, tearDown = FindingsTest.setUp, FindingsTest.tearDown

    def test_queue_sorts_findings_into_questions_and_batches(self):
        self.merge([finding("a:bulk:one", "high", root_cause="intentional-scope"),
                    finding("a:bulk:two", "medium", interpretations="maybe deliberate"),
                    finding("a:undo:three", "low", risk="data-loss"),
                    finding("b:api:four", "low"),
                    finding("b:api:five", "medium", "xhigh")])
        out = self.run_cli("decide", "--queue").stdout
        need = out.split("NEED A QUESTION EACH:")[1].split("CLEAR-CUT")[0]
        clear = out.split("CLEAR-CUT")[1]
        self.assertIn("LE-001", need)   # intentional scope
        self.assertIn("LE-003", need)   # low, but data-loss
        self.assertIn("LE-005", need)   # xhigh
        self.assertIn("LE-002", clear)  # interpretations alone isn't a question
        self.assertIn("several readings", clear)
        self.assertIn("LE-004", clear)  # low goes in a batch
        self.assertIn("TO DECIDE: 5", out)

    def test_decisions_set_status_and_render(self):
        self.merge([finding("a:bulk:one", "high"), finding("a:bulk:two"), finding("a:bulk:three")])
        self.run_cli("decide", "LE-1", "build", "--reason", "core workflow")
        r = self.run_cli("decide", "LE-2", "later", ok=False)
        self.assertIn("needs --reason", r.stderr)
        self.run_cli("decide", "LE-2", "later", "--reason", "after the billing rewrite")
        self.run_cli("decide", "LE-3", "never", "--reason", "single-user product")
        st = {f["id"]: f for f in self.stored()["findings"]}
        self.assertEqual(st["LE-001"]["status"], "approved")
        self.assertEqual(st["LE-001"]["decision"]["value"], "build")
        self.assertEqual(st["LE-002"]["status"], "deferred")
        self.assertEqual(st["LE-003"]["status"], "dismissed")
        self.assertEqual(st["LE-003"]["dismiss_reason"], "single-user product")
        self.assertIn("Decision: build (core workflow)", self.run_cli("show", "LE-1").stdout)
        report = self._report()
        self.assertIn("## Deferred", report)
        self.assertIn("after the billing rewrite", report)
        self.assertIn("nothing to decide", self.run_cli("decide", "--queue").stdout)
        self.assertIn("LE-002", self.run_cli("decide", "--queue", "--include-deferred").stdout)
        # build on an approved finding records the decision; deferred can be approved later
        self.run_cli("decide", "LE-1", "build", "--reason", "still yes")
        self.run_cli("decide", "LE-2", "build")
        self.assertEqual(self.stored()["findings"][1]["status"], "approved")
        # plan --suggest never includes deferred findings
        self.run_cli("decide", "LE-2", "later", "--reason", "again")
        self.assertNotIn("LE-002", self.run_cli("plan", "--suggest").stdout)
        self.run_cli("reopen", "LE-2")
        self.assertNotIn("decision", self.stored()["findings"][1])

    def test_deferred_is_re_checked_by_audits(self):
        self.merge([finding("a:bulk:one"), finding("a:bulk:two")])
        self.run_cli("decide", "LE-1", "later", "--reason", "next quarter")
        r = self.merge([finding("a:bulk:one", "high")])
        self.assertEqual(self.stored()["findings"][0]["status"], "deferred")
        self.assertEqual(self.stored()["findings"][0]["severity"], "high")  # fresher wording, like a draft
        self.merge([finding("a:bulk:two")])
        self.assertEqual(self.stored()["findings"][0]["not_refound_in"], 3)

    def test_questions_and_answers(self):
        self.merge([finding("a:undo:trash", "high")])
        self.run_cli("question", "LE-1", "How long are deleted records kept?")
        self.run_cli("question", "LE-1", "Who can empty the trash?", "--answer", "Admins only")
        issue = self.run_cli("show", "LE-1").stdout
        self.assertIn("## Product decisions", issue)
        self.assertIn("1. How long are deleted records kept? **Open: ask before building.**", issue)
        self.assertIn("2. Who can empty the trash? **Admins only**", issue)
        self.assertIn("open product questions", self.run_cli("decide", "--queue").stdout)
        self.run_cli("answer", "LE-1", "1", "30 days")
        self.assertIn("**30 days**", self.run_cli("show", "LE-1").stdout)
        self.assertNotEqual(self.run_cli("answer", "LE-1", "3", "x", ok=False).returncode, 0)

    def test_plan_approved_only_includes_chosen_low(self):
        self.merge([finding("a:bulk:one", "medium", "low"), finding("a:bulk:two", "low", "low")])
        self.run_cli("decide", "LE-2", "build", "--reason", "cheap")
        out = self.run_cli("plan", "--suggest", "--approved-only").stdout
        self.assertIn("LE-002", out)
        self.assertNotIn("LE-001", out)

    def test_regression_keeps_answers_and_links(self):
        self.merge([finding("a:bulk:one")])
        self.run_cli("question", "LE-1", "Scope?", "--answer", "Admins")
        self.run_cli("approve", "LE-1")
        self.run_cli("done", "LE-1")
        self.merge([finding("a:bulk:one")])
        f = self.stored()["findings"][0]
        self.assertEqual(f["status"], "draft")
        self.assertEqual(f["questions"][0]["a"], "Admins")


class TrackerTest(unittest.TestCase):
    run_cli, merge, stored, _report = FindingsTest.run_cli, FindingsTest.merge, FindingsTest.stored, FindingsTest._report
    tearDown = FindingsTest.tearDown
    gh_cli, calls = GithubTest.gh_cli, GithubTest.calls

    def setUp(self):
        GithubTest.setUp(self)  # fake gh; LE-001 archive (approved), LE-002 restore (approved), LE-003 invite

    def tracker(self, *args, ok=True):
        r = subprocess.run([sys.executable, SCRIPT, "--dir", self.dir, "tracker", *args],
                           capture_output=True, text=True, env={**os.environ, **self.env})
        if ok:
            self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def test_fetch_match_search_link(self):
        r = self.tracker("fetch")
        self.assertIn("read 2 issues from acme/app (1 open)", r.stdout)
        a = self.calls(["api", "repos/acme/app/issues?state=all&per_page=100"])[0]["args"]
        self.assertIn("--paginate", a)
        out = self.tracker("match").stdout
        self.assertIn("LE-001", out)
        self.assertIn("#7  Bulk archive invoices please  (open, 12 +1)", out)
        self.assertIn("#9", self.tracker("search", "invite|teammate").stdout)
        self.assertIn("#7", self.tracker("search").stdout)          # no pattern: top open requests
        self.assertNotIn("#9", self.tracker("search").stdout)
        self.tracker("link", "LE-1", "7", "--as", "requested")
        self.tracker("link", "LE-3", "#9", "--as", "declined", "--note", "single-user by design")
        f = self.stored()["findings"]
        self.assertEqual(f[0]["tracker_refs"][0]["thumbs"], 12)
        issue = self.run_cli("show", "LE-1").stdout
        self.assertIn("- Requested: [#7](https://github.com/acme/app/issues/7) Bulk archive invoices please (open, 12 +1)", issue)
        self.assertIn("## In the issue tracker", self._report())
        q = self.run_cli("decide", "--queue").stdout
        self.assertIn("PRE-ANSWERED BY THE TRACKER", q)
        self.assertIn("declined in #9: single-user by design", q)
        self.assertNotIn("#7  Bulk archive", self.tracker("match", "LE-1").stdout)  # linked: not suggested again
        self.assertIn("[linked: LE-001]", self.tracker("search", "archive").stdout)
        self.assertNotEqual(self.tracker("link", "LE-1", "55", "--as", "requested", ok=False).returncode, 0)
        self.tracker("link", "LE-1", "PROJ-5", "--as", "related", "--title", "Jira ticket")
        self.tracker("unlink", "LE-1", "PROJ-5")
        self.assertEqual(len(self.stored()["findings"][0]["tracker_refs"]), 1)
        self.assertIn("requested: 1  LE-001", self.tracker().stdout)

    def test_show_reads_issue_and_comments_through_the_api(self):
        self.tracker("fetch")
        out = self.tracker("show", "9").stdout
        self.assertIn("[OWNER]", out)
        self.assertIn("No plans to add teams.", out)
        self.assertEqual(self.calls(["issue", "view"]), [])

    def test_github_skips_findings_already_requested(self):
        self.tracker("fetch")
        self.tracker("link", "LE-1", "7", "--as", "requested")
        r = self.gh_cli("approved")
        self.assertIn("already in the tracker, not filed: LE-001", r.stdout)
        self.assertEqual(len(self.calls(["issue", "create"])), 1)
        self.gh_cli("LE-001", "--include-tracked")
        self.assertEqual(len(self.calls(["issue", "create"])), 2)

    def test_fetch_from_file(self):
        p = os.path.join(self.dir, "jira.json")
        with open(p, "w") as fh:
            json.dump([{"number": "APP-12", "title": "Archive many invoices", "state": "Open"}], fh)
        self.assertIn("read 1 issues from jira.json", self.tracker("fetch", "--from", p).stdout)
        self.tracker("link", "LE-1", "APP-12", "--as", "requested")
        self.assertIn("- Requested: APP-12 Archive many invoices (open)", self.run_cli("show", "LE-1").stdout)
        with open(p, "w") as fh:
            json.dump([{"title": "no number"}], fh)
        self.assertEqual(self.tracker("fetch", "--from", p, ok=False).returncode, 2)


if __name__ == "__main__":
    unittest.main()
