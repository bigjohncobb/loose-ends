#!/usr/bin/env python3
"""loose-ends findings: stable IDs, statuses, re-audit diffs, REPORT.md and issue files.

Stdlib only. All state lives in <project>/loose-ends/findings.json; REPORT.md and
issues/*.md are rendered from it, so never edit them by hand (edit the findings
through this script instead).

Usage:
  findings.py init                          create loose-ends/ and an empty findings file
  findings.py status                        counts, last audit, context present?
  findings.py keys [--feature F] [--lens L] list existing finding keys (reuse them!)
  findings.py check FILES...                validate findings files without merging (agents run this)
  findings.py dupes FILES...                flag likely duplicates among them and the open findings
  findings.py merge FILES... [--commit SHA] [--features A,B] [--lenses X,Y]
                                          merge an audit's findings, print the diff, render REPORT.md
  findings.py merge FILES... --filtered     an audit that reports only some findings in its scope (power,
                                          workarounds): recorded, but nothing is marked not re-found
  findings.py merge --partial FINDINGS.json add or correct some findings; no audit, no not-re-found
  findings.py approve IDS|all|drafts:SEV    approve drafts and write issue files
  findings.py dismiss IDS --reason "..."    won't fix / non-goal; never raised again
  findings.py done IDS [--note "..."]       fixed by `fix`; issue file updated
  findings.py resolve IDS [--note "..."]    no longer present (fixed elsewhere)
  findings.py reopen IDS                    back to draft
  findings.py decide --queue [--feature F] [--include-deferred]
                                          the build-decision interview: what needs a question, what doesn't
  findings.py decide IDS build|later|never [--reason "..."]
                                          record the user's decision: approve, defer, or dismiss
  findings.py question ID "..." [--answer "..."]   add a product question the fix depends on
  findings.py answer ID N "..."             answer question N
  findings.py tracker fetch [--repo OWNER/NAME | --from FILE]
                                          read the project's issue tracker into loose-ends/tracker.json
  findings.py tracker match [IDS] [--threshold X] [--top N]
                                          tracker issues that look like each finding (a reading list)
  findings.py tracker search [PATTERN] [--open] [--limit N]
                                          grep the issues, most-wanted first; no pattern: top open requests
  findings.py tracker show NUMBER          an issue and its comments, with each author's role (OWNER, MEMBER…)
  findings.py tracker link ID NUMBER --as requested|related|partly-done|done|declined [--note "..."]
  findings.py tracker unlink ID NUMBER
  findings.py tracker                       what was fetched, and the links by relation
  findings.py edit ID FIELD VALUE           change severity|effort|tracker|verified|risk or a text field
                                          (title|current|expected|context|scope|interpretations)
  findings.py plan [--suggest [--approved-only]|--set IDS [--approve]|--next|--clear]
                                          suggest a fix order in waves, accept it (PLAN.md), get the next item
  findings.py github IDS|approved [--repo OWNER/NAME] [--label L]... [--tracker-labels] [--dry-run]
                                          file approved issues on GitHub with `gh` and record the links
  findings.py github --close [IDS] [--dry-run]
                                          close the GitHub issues of done, resolved or dismissed findings
  findings.py show ID                       print the issue markdown
  findings.py report [--out PATH]           re-render REPORT.md (and copy it to PATH)

Global option: --dir PROJECT (default: current directory).
Exit codes: 0 ok, 1 usage/not found, 2 invalid input.
"""
import argparse
import datetime as _dt
import json
import math
import os
import re
import subprocess
import sys

ROOT = "loose-ends"
SEVERITIES = ["blocker", "high", "medium", "low"]
PRIORITY = {"blocker": "urgent", "high": "high", "medium": "normal", "low": "low"}
EFFORTS = ["low", "medium", "high", "xhigh"]
# the S/M/L scale of loose-ends 0.7 and earlier, still accepted and upgraded on load
OLD_EFFORTS = {"s": "low", "m": "medium", "l": "high", "x-high": "xhigh", "extra-high": "xhigh"}


def effort_value(v):
    v = str(v).strip().lower()
    return OLD_EFFORTS.get(v, v)
TRACKERS = ["Bug", "Feature", "Support"]
LENSES = ["bulk", "recurring", "team", "lifecycle", "import-export", "undo", "api",
          "exceptions", "presets", "history", "self-serve", "mobile",
          "keyboard", "search", "notifications", "customization", "scale", "surface", "adjacent", "serendipity"]
# lenses a full `audit` runs by default; serendipity is opt-in (its own command or lens=serendipity)
DEFAULT_LENSES = [l for l in LENSES if l != "serendipity"]
ROOT_CAUSES = ["intentional-scope", "admin-only", "tech-debt", "never-considered",
               "complexity-underestimated", "unknown"]
CHANGE_TYPES = ["ui", "api", "computation", "permissions", "architecture"]
# what users reach for instead (the `workaround` field)
WORKAROUND_TOOLS = {
    "spreadsheet": "Spreadsheets (export, filter, analyze, bulk-edit, re-import)",
    "automation-glue": "Zapier, Make, n8n or similar glue", "copy-paste": "Copy-paste between records or tools",
    "screenshot": "Screenshots and screen recordings", "external-docs": "External docs (Notion, Google Docs, Word)",
    "calendar": "Calendar and reminder tools", "email-chat": "Email and chat threads",
    "manual-reporting": "Hand-built reports", "shared-credentials": "Shared logins or duplicate accounts",
    "browser-extension": "Browser extensions and bookmarklets", "support-ticket": "Support tickets",
    "re-creation": "Re-entering or rebuilding from scratch", "script": "Custom scripts and scheduled jobs",
    "meeting": "Meetings and walk-throughs",
    "admin-console": "Admin panel, server shell or logs", "backup-restore": "Restoring a backup",
    "manual-repetition": "Repeating the step by hand, one record at a time",
    "switch-device": "Switching device, screen size or interface",
    "third-party-app": "A separate third-party app or service", "other": "Other"}
# repository permissions that mean the user maintains the issue tracker
MAINTAINER_PERMS = ("ADMIN", "MAINTAIN", "WRITE", "TRIAGE")
# GitHub's default labels, for `github --tracker-labels`
TRACKER_LABELS = {"Bug": "bug", "Feature": "enhancement", "Support": "documentation"}
# findings that plan puts first whatever their effort (the optional `risk` field)
RISKS = {"data-loss": "Data loss", "security": "Security"}
# report groupings for the `power`, `surface`, `serendipity` and `collab` commands, in report order
GROUPS = {
    "power": {"heading": "Power user findings by category", "label": "Power user",
              "file": "POWER.md", "what": "Readiness profile and capability inventory",
              "categories": ["speed-keyboard", "bulk-scale", "customization", "api", "import-export",
                             "notifications", "search-filtering", "collaboration", "performance"]},
    "surface": {"heading": "UI surface findings by category", "label": "UI surface",
                "file": "SURFACE.md", "what": "Surface gap profile and backend data inventory",
                "categories": ["fields", "system-state", "account", "configuration", "relationships",
                               "errors", "audit-trail", "communication", "usage"]},
    "collab": {"heading": "Collaboration exits by category", "label": "Collaboration",
               "file": "COLLAB.md", "what": "Collaboration boundary map",
               "categories": ["sharing", "conversation", "assignment", "approvals", "access-model",
                              "concurrency", "collab-activity"]},
    "serendipity": {"heading": "Serendipity opportunities by dimension", "label": "Serendipity",
                    "file": "SERENDIPITY.md", "what": "Discovery surface inventory",
                    "categories": ["discovery-architecture", "transitional", "filter-bubble", "ambient-social",
                                   "content-serendipity", "interaction", "discovery-measurement"]},
}
CATEGORIES = [c for g in GROUPS.values() for c in g["categories"]]
CATEGORY_GROUP = {c: k for k, g in GROUPS.items() for c in g["categories"]}
CATEGORY_NAMES = {
    "fields": "Data model fields with no UI representation", "system-state": "System state and health",
    "account": "User account and profile data", "configuration": "Configuration and settings",
    "relationships": "Relationship and association data", "errors": "Error and validation state",
    "audit-trail": "History and audit trail", "communication": "Notifications and communication state",
    "usage": "Performance and usage data",
    "discovery-architecture": "Discovery architecture", "transitional": "Contextual and transitional serendipity",
    "filter-bubble": "Personalization without the filter bubble", "ambient-social": "Social and ambient serendipity",
    "content-serendipity": "Content and item serendipity", "interaction": "Interface and interaction serendipity",
    "discovery-measurement": "Measurement and serendipity infrastructure",
    "sharing": "Sharing, guest access and live views", "conversation": "Comments, annotations and mentions",
    "assignment": "Assignment, ownership and delegation", "approvals": "Approval and review flows",
    "access-model": "Permission and data ownership model", "concurrency": "Concurrent editing and presence",
    "collab-activity": "Activity and catch-up visibility",
    "speed-keyboard": "Speed and keyboard efficiency", "bulk-scale": "Bulk operations and scale",
    "customization": "Customization and configuration", "api": "API and programmatic access",
    "import-export": "Import, export and data portability", "notifications": "Notification and alert control",
    "search-filtering": "Advanced search and filtering", "collaboration": "Collaboration at power user scale",
    "performance": "Performance at power user volume"}
OPEN = ("draft", "approved")
# open findings plus `deferred` (decided "later"): still real gaps, still re-checked by audits
LIVE = OPEN + ("deferred",)
STATUSES = ("draft", "approved", "deferred", "done", "resolved", "dismissed")
DECISIONS = {"build": "approved", "later": "deferred", "never": "dismissed"}
# how a tracker issue relates to a finding (`tracker link --as`)
RELATIONS = {"requested": "Requested", "partly-done": "Partly done", "done": "Done",
             "declined": "Declined", "related": "Related"}
# free-text fields `edit` may change (lists such as `done` go through `merge --partial`)
EDIT_TEXT = ["title", "current", "expected", "context", "scope", "interpretations"]
CLOSED = ("done", "resolved", "dismissed")
# `feature` is optional on input: it is always the key's area slug (see normalize)
REQUIRED = ["key", "title", "lens", "severity", "effort", "tracker",
            "current", "expected", "context", "scope", "done", "root_cause", "change_type"]
KEY_RE = re.compile(r"^[a-z0-9][a-z0-9-]*:[a-z-]+:[a-z0-9][a-z0-9-]*$")


# ---------------------------------------------------------------- storage

def paths(project):
    base = os.path.join(project, ROOT)
    return {
        "base": base,
        "findings": os.path.join(base, "findings.json"),
        "old_findings": os.path.join(base, "ledger.json"),  # the name before 0.8
        "report": os.path.join(base, "REPORT.md"),
        "issues": os.path.join(base, "issues"),
        "context": os.path.join(base, "CONTEXT.md"),
        "inventory": os.path.join(base, "inventory.md"),
        "plan": os.path.join(base, "PLAN.md"),
        "tracker": os.path.join(base, "tracker.json"),
    }


def rename_old_file(project):
    """Projects audited before 0.8 keep their findings in ledger.json: rename it once."""
    p, old = paths(project)["findings"], paths(project)["old_findings"]
    if not os.path.exists(p) and os.path.exists(old):
        os.replace(old, p)
        print(f"renamed {old} to {os.path.basename(p)}", file=sys.stderr)


def empty_findings():
    return {"version": 1, "next_id": 1, "audits": [], "findings": []}


def load(project, must_exist=True):
    p = paths(project)["findings"]
    if not os.path.exists(p):
        if must_exist:
            die(f"no findings file at {p}; run `findings.py init` (or an audit) first", 1)
        return empty_findings()
    with open(p, encoding="utf-8") as fh:
        led = json.load(fh)
    for f in led.get("findings", []):
        normalize(f)
    return led


def normalize(f):
    """Bring a finding to the current shape (also upgrades findings files written by older versions):
    `feature` is the key's area slug, and categories are kept per command in `categories`."""
    f["feature"] = f["key"].split(":")[0]
    if "effort" in f:
        f["effort"] = effort_value(f["effort"])
    c = f.pop("category", None)
    if c in CATEGORY_GROUP:
        f.setdefault("categories", {})[CATEGORY_GROUP[c]] = c
    if not f.get("categories"):
        f.pop("categories", None)
    return f


AREA_NAMES = {}


def read_area_names(project):
    """Area display names from inventory.md headers like `## Billing (`billing`)`."""
    names = {}
    try:
        with open(paths(project)["inventory"], encoding="utf-8") as fh:
            for line in fh:
                m = re.match(r"^##\s+(.+?)\s+\(`([a-z0-9][a-z0-9-]*)`\)\s*$", line)
                if m:
                    names[m.group(2)] = m.group(1)
    except OSError:
        pass
    return names


def area_label(f):
    return AREA_NAMES.get(f["feature"], f["feature"])


def save(project, led):
    p = paths(project)
    os.makedirs(p["base"], exist_ok=True)
    tmp = p["findings"] + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(led, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, p["findings"])


def die(msg, code=1):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def today():
    return _dt.date.today().isoformat()


def slug(text, n=50):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:n].rstrip("-") or "issue"


def by_id(led):
    return {f["id"]: f for f in led["findings"]}


def resolve_ids(led, spec):
    """IDS: comma/space list of LE-7, 7, 007; `all` = all drafts; `drafts:high` = drafts of that severity or worse."""
    idx = by_id(led)
    tokens = [t for t in re.split(r"[,\s]+", " ".join(spec)) if t]
    out = []
    for t in tokens:
        tl = t.lower()
        if tl == "all":
            out += [f["id"] for f in led["findings"] if f["status"] == "draft"]
            continue
        if tl.startswith("drafts:"):
            sev = tl.split(":", 1)[1]
            if sev not in SEVERITIES:
                die(f"unknown severity in {t}", 1)
            cut = SEVERITIES.index(sev)
            out += [f["id"] for f in led["findings"]
                    if f["status"] == "draft" and SEVERITIES.index(f["severity"]) <= cut]
            continue
        m = re.match(r"^(?:le-?)?0*(\d+)$", tl)
        if not m:
            die(f"not an ID: {t}", 1)
        fid = f"LE-{int(m.group(1)):03d}"
        if fid not in idx:
            die(f"no finding {fid}", 1)
        out.append(fid)
    seen = set()
    return [i for i in out if not (i in seen or seen.add(i))]


# ---------------------------------------------------------------- validation

TEXT_FIELDS = ["key", "title", "lens", "tracker", "current", "expected", "context", "scope",
               "root_cause"]


def validate_finding(f, i):
    if not isinstance(f, dict):
        return [f"finding {i}: must be a JSON object, got {type(f).__name__}"]
    errs = []
    for k in REQUIRED:
        if k not in f or f[k] in (None, "", []):
            errs.append(f"finding {i}: missing {k}")
    if errs:
        return errs
    for k in TEXT_FIELDS:
        if not isinstance(f[k], str) or not f[k].strip():
            errs.append(f"finding {i}: {k} must be non-empty text")
    if not isinstance(f["severity"], str) or not isinstance(f["effort"], str):
        errs.append(f"finding {i}: severity and effort must be text")
    if errs:
        return errs
    if not KEY_RE.match(f["key"]):
        errs.append(f"finding {i}: key {f['key']!r} must be feature-slug:lens:capability-slug (lowercase)")
    elif f["key"].split(":")[1] != f["lens"]:
        errs.append(f"finding {i}: key lens part does not match lens {f['lens']!r}")
    if f["lens"] not in LENSES:
        errs.append(f"finding {i}: lens {f['lens']!r} not one of {LENSES}")
    f["severity"] = str(f["severity"]).lower()
    if f["severity"] not in SEVERITIES:
        errs.append(f"finding {i}: severity {f['severity']!r} not one of {SEVERITIES}")
    f["effort"] = effort_value(f["effort"])
    if f["effort"] not in EFFORTS:
        errs.append(f"finding {i}: effort {f['effort']!r} not one of {EFFORTS}")
    if f["tracker"] not in TRACKERS:
        errs.append(f"finding {i}: tracker {f['tracker']!r} not one of {TRACKERS}")
    if not isinstance(f["done"], list) or not all(isinstance(c, str) and c.strip() for c in f["done"]):
        errs.append(f"finding {i}: done must be a list of acceptance criteria (text)")
    ev = f.get("evidence")
    if not ev or not isinstance(ev, list):
        errs.append(f"finding {i}: evidence must cite at least one file:line or UI observation")
    elif not all(isinstance(e, str) or (isinstance(e, dict) and isinstance(e.get("file") or e.get("ui"), str)
                                        and isinstance(e.get("note", ""), str)) for e in ev):
        errs.append(f"finding {i}: each evidence item must be text or {{file|ui: text, note: text}}")
    if f["root_cause"] not in ROOT_CAUSES:
        errs.append(f"finding {i}: root_cause {f['root_cause']!r} not one of {ROOT_CAUSES}")
    ct = f["change_type"]
    if isinstance(ct, str):
        ct = f["change_type"] = [ct]
    if not isinstance(ct, list):
        ct = [ct]
    bad = [c for c in ct if c not in CHANGE_TYPES]
    if bad:
        errs.append(f"finding {i}: change_type {bad} not in {CHANGE_TYPES}")
    if "category" in f and f["category"] not in CATEGORIES:
        errs.append(f"finding {i}: category {f['category']!r} not one of {CATEGORIES}")
    cats = f.get("categories")
    if cats is not None and (not isinstance(cats, dict)
                             or any(CATEGORY_GROUP.get(c) != g for g, c in cats.items())):
        errs.append(f"finding {i}: categories must map a command to one of its categories, "
                    f"e.g. {{\"power\": \"bulk-scale\"}}")
    if f.get("risk") is not None and f["risk"] not in RISKS:
        errs.append(f"finding {i}: risk {f['risk']!r} not one of {list(RISKS)}")
    if f.get("feature") is not None and not isinstance(f["feature"], str):
        errs.append(f"finding {i}: feature must be text (it is set from the key's area)")
    if "instances" in f and (not isinstance(f["instances"], list)
                             or not all(isinstance(x, str) for x in f["instances"])):
        errs.append(f"finding {i}: instances must be a list of text")
    if f.get("interpretations") is not None and not isinstance(f["interpretations"], str):
        errs.append(f"finding {i}: interpretations must be text")
    w = f.get("workaround")
    if w is not None:
        if (not isinstance(w, dict) or w.get("tool") not in WORKAROUND_TOOLS
                or not isinstance(w.get("description"), str) or not w["description"].strip()):
            errs.append(f"finding {i}: workaround must be {{tool: one of {list(WORKAROUND_TOOLS)}, "
                        f"description: str, load_bearing: bool}}")
        elif not isinstance(w.get("load_bearing", False), bool):
            errs.append(f"finding {i}: workaround.load_bearing must be true or false")
    if "verified" in f and not isinstance(f["verified"], bool):
        errs.append(f"finding {i}: verified must be true or false")
    return errs


def in_scope(f, scope):
    feats = [s.lower() for s in scope.get("features", ["*"])]
    lenses = scope.get("lenses", DEFAULT_LENSES)
    if "*" in lenses:
        lenses = DEFAULT_LENSES
    feat_ok = "*" in feats or f["feature"].lower() in feats or f["key"].split(":")[0] in feats
    return feat_ok and f["lens"] in lenses


# ---------------------------------------------------------------- commands

def cmd_init(args):
    p = paths(args.dir)
    os.makedirs(p["issues"], exist_ok=True)
    if os.path.exists(p["findings"]):
        print(f"findings file already exists: {p['findings']}")
    else:
        save(args.dir, empty_findings())
        print(f"created {p['findings']}")


def cmd_status(args):
    p = paths(args.dir)
    print(f"context: {'yes' if os.path.exists(p['context']) else 'no'} ({p['context']})")
    print(f"inventory: {'yes' if os.path.exists(p['inventory']) else 'no'}")
    if not os.path.exists(p["findings"]):
        print("findings: none (no audit yet)")
        return
    led = load(args.dir)
    if led["audits"]:
        a = led["audits"][-1]
        print(f"last audit: #{a['n']} on {a['date']} ({describe_scope(a['scope'])})"
              + (f" at {a['commit']}" if a.get("commit") else ""))
    else:
        print("last audit: none")
    counts = {s: 0 for s in STATUSES}
    sev = {s: 0 for s in SEVERITIES}
    for f in led["findings"]:
        counts[f["status"]] += 1
        if f["status"] in OPEN:
            sev[f["severity"]] += 1
    print("open by severity: " + ", ".join(f"{k} {v}" for k, v in sev.items()))
    print("by status: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    qw = quick_wins(led)
    print(f"quick wins: {len(qw)}" + (f" ({', '.join(f['id'] for f in qw[:8])})" if qw else ""))
    undecided = [f for f in led["findings"] if f["status"] == "draft" and not f.get("decision")]
    print(f"undecided drafts: {len(undecided)}" + (" (run `decide`)" if undecided else ""))
    t = load_tracker(args.dir)
    if t:
        linked = sum(bool(f.get("tracker_refs")) for f in led["findings"])
        print(f"tracker: {t.get('source')} fetched {t.get('fetched')}, {len(t['issues'])} issues; "
              f"{linked} finding(s) linked")
    else:
        print("tracker: not read (run `tracker fetch`)")


def cmd_keys(args):
    led = load(args.dir, must_exist=False)
    for f in led["findings"]:
        if args.feature and args.feature.lower() not in (f["feature"].lower(), f["key"].split(":")[0]):
            continue
        if args.lens and f["lens"] != args.lens:
            continue
        print(f"{f['id']}\t{f['status']}\t{f['key']}\t{f['title']}")


def read_findings(files):
    """Read one or more findings files (a list, or an object with `findings`).
    Returns (meta, findings, errors); meta holds scope/commit/date/note from the first file that has them."""
    meta, incoming, errs = {}, [], []
    for path in files:
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, json.JSONDecodeError) as e:
            errs.append(f"{path}: cannot read: {e}")
            continue
        if isinstance(data, list):
            data = {"findings": data}
        if not isinstance(data, dict) or not isinstance(data.get("findings", []), list):
            errs.append(f"{path}: must be a list of findings or an object with a findings list")
            continue
        for k in ("scope", "commit", "date", "note"):
            if data.get(k) and k not in meta:
                meta[k] = data[k]
        tag = os.path.basename(path) if len(files) > 1 else None
        for i, f in enumerate(data.get("findings", [])):
            errs += [f"{tag}: {e}" if tag else e for e in validate_finding(f, i)]
            incoming.append(f)
    keys = [f.get("key") for f in incoming if isinstance(f, dict)]
    dups = sorted({k for k in keys if keys.count(k) > 1})
    if dups:
        errs.append("duplicate keys (merge or drop one of each first): " + ", ".join(dups))
    return meta, incoming, errs


def cmd_check(args):
    _, incoming, errs = read_findings(args.files)
    if errs:
        die("invalid findings:\n  " + "\n  ".join(errs), 2)
    print(f"ok: {len(incoming)} finding(s) in {len(args.files)} file(s)")


def cmd_merge(args):
    data, incoming, errs = read_findings(args.files)
    if errs:
        die("invalid findings, nothing merged:\n  " + "\n  ".join(errs), 2)
    if args.commit:
        data["commit"] = args.commit
    scope = dict(data.get("scope") or {})
    if args.features:
        scope["features"] = [x.strip() for x in args.features.split(",") if x.strip()]
    if args.lenses:
        scope["lenses"] = [x.strip() for x in args.lenses.split(",") if x.strip()]
    scope.setdefault("features", ["*"])
    scope.setdefault("lenses", DEFAULT_LENSES)
    if args.filtered:
        scope["filtered"] = True
    bad = [l for l in scope["lenses"] if l != "*" and l not in LENSES]
    if bad:
        die(f"unknown lenses in scope: {bad}", 2)
    if args.partial and args.filtered:
        die("--partial and --filtered don't combine: --partial records no audit at all", 1)
    for f in incoming:
        normalize(f)

    led = load(args.dir, must_exist=False)
    partial = args.partial
    filtered = bool(scope.get("filtered"))
    if partial:
        # a correction, not an audit: no audit entry, nothing marked not re-found
        n = len(led["audits"])
    else:
        n = len(led["audits"]) + 1
        led["audits"].append({"n": n, "date": data.get("date") or today(), "scope": scope,
                              "commit": data.get("commit"), "note": data.get("note")})
    existing = {f["key"]: f for f in led["findings"]}
    diff = {"new": [], "still_open": [], "reopened": [], "suppressed": [], "changed": [], "differs": [],
            "not_refound": []}
    seen = set()
    for f in incoming:
        seen.add(f["key"])
        old = existing.get(f["key"])
        if old is None:
            rec = dict(f)
            rec.update(id=f"LE-{led['next_id']:03d}", status="draft", first_seen=n, last_seen=n,
                       history=[{"audit": n, "date": today(),
                                 "event": "added (partial merge)" if partial else "found"}])
            led["next_id"] += 1
            led["findings"].append(rec)
            diff["new"].append(rec)
            continue
        old_path = issue_path(args.dir, old)
        if not partial:
            old["last_seen"] = n
        if old["status"] == "dismissed":
            diff["suppressed"].append(old)
            continue
        if old["status"] in ("done", "resolved"):
            # a regression keeps its record: the tracker links, the product answers and the GitHub issue
            keep = {k: old[k] for k in ("id", "first_seen", "history", "tracker_refs", "questions", "github")
                    if k in old}
            cats = dict(old.get("categories") or {}, **(f.get("categories") or {}))
            old.clear()
            old.update(f)
            old.update(keep, status="draft", last_seen=n, regressed=True)
            if cats:
                old["categories"] = cats
            old["history"].append({"audit": n, "date": today(), "event": "reopened (found again)"})
            refresh_issue(args.dir, old, old_path)
            diff["reopened"].append(old)
            continue
        # A finding re-found by a command that reports only some findings (--filtered), or under a lens
        # outside this merge's scope (a surface audit re-finding an exceptions gap), adds to the stored
        # finding instead of replacing it: that command saw the gap from one angle only.
        enrich = not partial and (filtered or not in_scope(old, scope))
        ch = f"{old['severity']}/{old['effort']} -> {f['severity']}/{f['effort']}"
        if old["severity"] != f["severity"] or old["effort"] != f["effort"]:
            diff["differs" if enrich or old["status"] != "draft" else "changed"].append((old, ch))
        if f.get("categories"):
            old["categories"] = dict(old.get("categories") or {}, **f["categories"])
        if f.get("risk"):
            old["risk"] = f["risk"]
        if enrich:
            for k in ("evidence", "instances"):
                merged = list(old.get(k) or [])
                have = {json.dumps(x, sort_keys=True) for x in merged}
                merged += [x for x in f.get(k) or [] if json.dumps(x, sort_keys=True) not in have]
                if merged:
                    old[k] = merged
            if f.get("workaround") and old["status"] in ("draft", "deferred"):
                old["workaround"] = f["workaround"]
        elif old["status"] in ("draft", "deferred"):
            # drafts (and deferred ones) take the fresher wording; approved issues keep their filed text
            for k in REQUIRED + ["feature", "evidence", "confirmed_in_ui", "confidence", "verified", "instances",
                                 "workaround", "interpretations"]:
                if k in f and k != "key":
                    old[k] = f[k]
        else:
            old["evidence"] = f.get("evidence", old.get("evidence"))
        if partial:
            old["history"].append({"audit": n, "date": today(), "event": "updated (partial merge)"})
        else:
            old.pop("not_refound_in", None)
        refresh_issue(args.dir, old, old_path)
        diff["still_open"].append(old)
    if not partial:
        for f in led["findings"]:
            if filtered:
                break
            if f["status"] in LIVE and f["key"] not in seen and in_scope(f, scope):
                f["not_refound_in"] = n
                diff["not_refound"].append(f)
        led["audits"][-1]["summary"] = {k: len(v) for k, v in diff.items()}
    save(args.dir, led)
    render_report(args.dir, led)

    if partial:
        print(f"partial merge: {len(incoming)} finding(s) added or updated; no audit recorded")
    else:
        print(f"audit #{n} merged ({describe_scope(scope)})")
    for label, key in [("NEW", "new"), ("REOPENED (regressions)", "reopened"),
                       ("UPDATED" if partial else "STILL OPEN", "still_open"),
                       ("SUPPRESSED (dismissed earlier)", "suppressed")]:
        if diff[key]:
            print(f"\n{label}: {len(diff[key])}")
            for f in diff[key]:
                print(f"  {f['id']}  {f['severity']:<7} {f['effort']:<6}  {f['title']}")
    if diff["changed"]:
        print(f"\nSEVERITY/EFFORT CHANGED: {len(diff['changed'])}")
        for f, ch in diff["changed"]:
            print(f"  {f['id']}  {ch}  {f['title']}")
    if diff["differs"]:
        print(f"\nSEVERITY/EFFORT RATED DIFFERENTLY, KEPT (use `edit` to change): {len(diff['differs'])}")
        for f, ch in diff["differs"]:
            print(f"  {f['id']}  {ch}  {f['title']}")
    if diff["not_refound"]:
        print(f"\nNOT RE-FOUND (check the code, then `resolve` or keep): {len(diff['not_refound'])}")
        for f in diff["not_refound"]:
            print(f"  {f['id']}  {f['status']:<8} {f['key']}  {f['title']}")
    stale = plan_new_since(led)
    if stale and not partial:
        hi = [f for f in stale if f["severity"] in ("blocker", "high")]
        print(f"\nPLAN: {len(stale)} open finding(s) arrived since the plan was accepted"
              + (f", {len(hi)} Blocker/High ({', '.join(f['id'] for f in hi)})" if hi else "")
              + ". Run `plan` to revise it.")
    print(f"\nreport: {paths(args.dir)['report']}")


# which statuses each command may move a finding from
ALLOWED_FROM = {
    "approved": ("draft", "deferred"),
    "deferred": ("draft", "approved"),
    "done": ("approved",),
    "resolved": ("draft", "approved", "deferred"),
    "dismissed": ("draft", "approved", "deferred"),
    "draft": ("approved", "deferred", "done", "resolved", "dismissed"),  # reopen
}


def set_status(args, ids, status, event, note=None, decision=None):
    led = load(args.dir)
    idx = by_id(led)
    n = len(led["audits"])
    # a decision may confirm the status a finding already has (build on an approved one)
    bad = [i for i in ids if idx[i]["status"] not in ALLOWED_FROM[status]
           and not (decision and idx[i]["status"] == status)]
    if bad:
        die(f"cannot move to {status} from " + ", ".join(f"{i} ({idx[i]['status']})" for i in bad)
            + f"; allowed from: {', '.join(ALLOWED_FROM[status])}. Nothing changed.", 1)
    if not ids:
        print("nothing to change")
        return
    for fid in ids:
        f = idx[fid]
        f["status"] = status
        f.pop("not_refound_in", None)
        if status == "dismissed":
            f["dismiss_reason"] = note
        if decision:
            f["decision"] = {"value": decision, "reason": note or "", "date": today()}
        elif status == "draft":
            f.pop("decision", None)  # reopened: undecided again
        f["history"].append({"audit": n, "date": today(), "event": event + (f": {note}" if note else "")})
        if status in ("approved", "done") or os.path.exists(issue_path(args.dir, f)):
            write_issue(args.dir, f)
        print(f"{fid} -> {status}  {f['title']}")
    save(args.dir, led)
    render_report(args.dir, led)


def cmd_approve(args):
    led = load(args.dir)
    ids = resolve_ids(led, args.ids)
    if not ids:
        print("nothing to approve")
        return
    set_status(args, ids, "approved", "approved")
    print(f"issue files: {paths(args.dir)['issues']}")


def cmd_dismiss(args):
    led = load(args.dir)
    set_status(args, resolve_ids(led, args.ids), "dismissed", "dismissed", args.reason)


def cmd_done(args):
    led = load(args.dir)
    set_status(args, resolve_ids(led, args.ids), "done", "done", args.note)


def cmd_resolve(args):
    led = load(args.dir)
    set_status(args, resolve_ids(led, args.ids), "resolved", "resolved", args.note)


def cmd_reopen(args):
    led = load(args.dir)
    set_status(args, resolve_ids(led, args.ids), "draft", "reopened")


def cmd_edit(args):
    led = load(args.dir)
    fid = resolve_ids(led, [args.id])[0]
    f = by_id(led)[fid]
    field, value = args.field, args.value
    if field in EDIT_TEXT and not value.strip():
        die(f"{field} cannot be empty", 2)
    if field == "verified":
        if value.lower() not in ("true", "false"):
            die("verified must be true or false", 2)
        value = value.lower() == "true"
    if field == "severity" and value.lower() not in SEVERITIES:
        die(f"severity must be one of {SEVERITIES}", 2)
    if field == "effort" and effort_value(value) not in EFFORTS:
        die(f"effort must be one of {EFFORTS}", 2)
    if field == "tracker" and value not in TRACKERS:
        die(f"tracker must be one of {TRACKERS}", 2)
    if field == "risk":
        if value not in list(RISKS) + ["none"]:
            die(f"risk must be one of {list(RISKS)} or none", 2)
        value = None if value == "none" else value
    if field in ("severity", "effort"):
        value = value.lower() if field == "severity" else effort_value(value)
    old = f.get(field)
    old_path = issue_path(args.dir, f)
    if value is None:
        f.pop(field, None)
    else:
        f[field] = value
    short = lambda v: (str(v)[:60] + "…") if len(str(v)) > 60 else v
    f["history"].append({"audit": len(led["audits"]), "date": today(),
                         "event": f"edit {field}: {short(old)} -> {short(value)}"})
    refresh_issue(args.dir, f, old_path)
    save(args.dir, led)
    render_report(args.dir, led)
    print(f"{fid} {field}: {short(old)} -> {short(value)}")


# ---------------------------------------------------------------- decide

def ask_flags(f):
    """Why a finding needs its own question in the decision interview, rather than a batch answer.
    `interpretations` alone isn't a reason: audits give most findings one (see `notes`)."""
    out = []
    if f.get("risk"):
        out.append(f["risk"])
    if f.get("root_cause") == "intentional-scope":
        out.append("maybe intentional")
    if f.get("verified") is False:
        out.append("unverified")
    if f["effort"] == "xhigh":
        out.append("effort xhigh")
    if (f.get("workaround") or {}).get("load_bearing"):
        out.append("load-bearing workaround")
    for r in f.get("tracker_refs") or []:
        if r["relation"] in ("declined", "done", "partly-done"):
            out.append(f"{r['relation']} in {ref_label(r)}")
    if any(not q.get("a") for q in f.get("questions") or []):
        out.append("open product questions")
    return out


def needs_question(f):
    """Low findings are batched unless they risk data or the tracker disagrees with them."""
    flags = ask_flags(f)
    if f["severity"] == "low":
        return bool(f.get("risk") or any(r["relation"] in ("done", "partly-done")
                                         for r in f.get("tracker_refs") or []))
    return bool(flags)


def notes(f):
    return ask_flags(f) + (["several readings"] if f.get("interpretations") else []) + ([demand(f)] if demand(f) else [])


def demand(f):
    """The tracker demand for a finding, for the queue: `requested #68 (40 +1)`."""
    reqs = [r for r in f.get("tracker_refs") or [] if r["relation"] == "requested"]
    if not reqs:
        return ""
    thumbs = sum(r.get("thumbs") or 0 for r in reqs)
    return "requested " + ", ".join(ref_label(r) for r in reqs) + (f" ({thumbs} +1)" if thumbs else "")


def decide_queue(led, feature=None, include_deferred=False):
    want = ("draft", "deferred") if include_deferred else ("draft",)
    rows = [f for f in led["findings"] if f["status"] in want and not (f["status"] == "draft" and f.get("decision"))]
    if feature:
        fl = feature.lower()
        rows = [f for f in rows if fl in (f["feature"].lower(), f["key"].split(":")[0])]
    rows.sort(key=sort_key)
    pre = [f for f in rows if any(r["relation"] in ("declined", "done") for r in f.get("tracker_refs") or [])]
    ask = [f for f in rows if f not in pre and needs_question(f)]
    clear = [f for f in rows if f not in pre and f not in ask]
    # classes: one answer may settle several findings
    classes = []
    for label, test in (
            [(f"lens {l}", (lambda l: lambda f: f["lens"] == l)(l)) for l in LENSES]
            + [(f"root cause {c}", (lambda c: lambda f: f.get("root_cause") == c)(c))
               for c in ("intentional-scope", "admin-only")]
            + [(f"change {c}", (lambda c: lambda f: c in (f.get("change_type") or []))(c))
               for c in ("architecture", "permissions")]
            + [(f"area {area_label({'feature': a})}", (lambda a: lambda f: f["feature"] == a)(a))
               for a in sorted({f["feature"] for f in rows})]):
        hit = [f for f in rows if f not in pre and test(f)]
        if len(hit) >= (2 if label.startswith(("root cause", "change")) else 4 if label.startswith("area") else 3):
            classes.append((label, hit))
    classes.sort(key=lambda c: -len(c[1]))
    return rows, pre, classes, ask, clear


def cmd_decide(args):
    led = load(args.dir)
    if args.queue or not args.ids:
        rows, pre, classes, ask, clear = decide_queue(led, args.feature, args.include_deferred)
        if not rows:
            print("nothing to decide: no undecided drafts" + ("" if args.include_deferred else
                  " (add --include-deferred to revisit deferred findings)"))
            return
        line = lambda f, extra="": (f"  {f['id']}  {f['status']:<8} {f['severity']:<7} {f['effort']:<6}  "
                                    f"{f['title']}" + (f"  [{extra}]" if extra else ""))
        print(f"TO DECIDE: {len(rows)} ({len(pre)} pre-answered by the tracker, {len(ask)} need a question, "
              f"{len(clear)} clear-cut)")
        if pre:
            print("\nPRE-ANSWERED BY THE TRACKER (confirm as one batch):")
            for f in pre:
                refs = [r for r in f["tracker_refs"] if r["relation"] in ("declined", "done")]
                print(line(f, "; ".join(f"{r['relation']} in {ref_label(r)}" + (f": {r['note']}" if r.get("note") else "")
                                        for r in refs)))
        if classes:
            print("\nCLASSES (one product answer may settle several; ask the biggest first):")
            for label, hit in classes[:8]:
                print(f"  {label}: {len(hit)}  {', '.join(f['id'] for f in hit)}")
        if ask:
            print("\nNEED A QUESTION EACH:")
            for f in ask:
                print(line(f, "; ".join(notes(f))))
        if clear:
            print("\nCLEAR-CUT (batch them by wave):")
            for key, name, _ in WAVES:
                hit = [f for f in clear if wave_of(f) == key]
                if hit:
                    print(f"  {name}: {len(hit)}")
                    for f in hit:
                        print(line(f, "; ".join(notes(f))))
        return
    if len(args.ids) < 2:
        die("usage: decide IDS build|later|never [--reason \"...\"]", 1)
    *spec, value = args.ids
    value = value.lower()
    if value not in DECISIONS:
        die(f"decision must be one of {list(DECISIONS)}", 1)
    if value in ("later", "never") and not (args.reason or "").strip():
        die(f"`{value}` needs --reason, in the user's words", 1)
    ids = resolve_ids(led, spec)
    set_status(args, ids, DECISIONS[value], f"decided {value}", args.reason, decision=value)


def cmd_question(args):
    led = load(args.dir)
    fid = resolve_ids(led, [args.id])[0]
    f = by_id(led)[fid]
    if not args.text.strip():
        die("the question is empty", 2)
    q = {"q": args.text.strip()}
    if args.answer:
        q["a"] = args.answer.strip()
    old_path = issue_path(args.dir, f)
    f.setdefault("questions", []).append(q)
    f["history"].append({"audit": len(led["audits"]), "date": today(),
                         "event": f"question {len(f['questions'])}" + (" answered" if q.get("a") else " (open)")})
    refresh_issue(args.dir, f, old_path)
    save(args.dir, led)
    render_report(args.dir, led)
    print(f"{fid} question {len(f['questions'])}: {q['q']}" + (f" -> {q['a']}" if q.get("a") else " (open)"))


def cmd_answer(args):
    led = load(args.dir)
    fid = resolve_ids(led, [args.id])[0]
    f = by_id(led)[fid]
    qs = f.get("questions") or []
    if not 1 <= args.n <= len(qs):
        die(f"{fid} has {len(qs)} question(s); `findings.py show {fid}` lists them", 1)
    if not args.text.strip():
        die("the answer is empty", 2)
    old_path = issue_path(args.dir, f)
    qs[args.n - 1]["a"] = args.text.strip()
    f["history"].append({"audit": len(led["audits"]), "date": today(), "event": f"question {args.n} answered"})
    refresh_issue(args.dir, f, old_path)
    save(args.dir, led)
    render_report(args.dir, led)
    print(f"{fid} question {args.n}: {qs[args.n - 1]['q']} -> {qs[args.n - 1]['a']}")


# ---------------------------------------------------------------- tracker

def load_tracker(project):
    p = paths(project)["tracker"]
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def ref_label(r):
    n = r["number"]
    return f"#{n}" if isinstance(n, int) else str(n)


def norm_number(v):
    v = str(v).strip().lstrip("#")
    return int(v) if v.isdigit() else v


TRACKER_JQ = ('.[] | select(.pull_request | not) | {number, title, state, state_reason, url: .html_url, '
              'labels: [.labels[].name], thumbs: .reactions["+1"], comments, closed_at, '
              'body: ((.body // "") | .[0:1500])}')


def cmd_tracker(args):
    sub = args.action
    if sub == "fetch":
        return tracker_fetch(args)
    if sub == "match":
        return tracker_match(args)
    if sub == "search":
        return tracker_search(args)
    if sub == "show":
        return tracker_show(args)
    if sub in ("link", "unlink"):
        return tracker_link(args, sub == "unlink")
    t = load_tracker(args.dir)
    if not t:
        print("tracker: not read; run `findings.py tracker fetch`")
        return
    print(f"tracker: {t.get('source')} fetched {t.get('fetched')}: {len(t['issues'])} issues "
          f"({sum(i.get('state') == 'open' for i in t['issues'])} open)")
    if os.path.exists(paths(args.dir)["findings"]):
        led = load(args.dir)
        for rel in RELATIONS:
            hit = [f for f in led["findings"] if any(r["relation"] == rel for r in f.get("tracker_refs") or [])]
            if hit:
                print(f"  {rel}: {len(hit)}  {', '.join(f['id'] for f in hit)}")


def tracker_fetch(args):
    p = paths(args.dir)
    if args.from_file:
        try:
            with open(args.from_file, encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, json.JSONDecodeError) as e:
            die(f"cannot read {args.from_file}: {e}", 2)
        data = data.get("issues", data) if isinstance(data, dict) else data
        if not isinstance(data, list) or not all(isinstance(i, dict) and i.get("number") is not None
                                                 and isinstance(i.get("title"), str) for i in data):
            die("--from needs a JSON list of issues, each with number and title "
                "(optional: body, state, state_reason, url, labels, thumbs, comments)", 2)
        issues, source = data, os.path.basename(args.from_file)
    else:
        repo = args.repo
        if not repo:
            r = run_gh(args.dir, ["repo", "view", "--json", "nameWithOwner", "-q", ".nameWithOwner"])
            if r.returncode != 0:
                die("gh can't see the repository (run `gh auth status`, or pass --repo OWNER/NAME): "
                    + r.stderr.strip(), 1)
            repo = (r.stdout.split() or [""])[0]
        # `gh api` with REST pagination works on old gh releases; pull requests are dropped by the jq filter
        r = run_gh(args.dir, ["api", f"repos/{repo}/issues?state=all&per_page=100", "--paginate",
                              "--jq", TRACKER_JQ])
        if r.returncode != 0:
            die(f"gh failed reading the issues of {repo}: {r.stderr.strip()}", 1)
        issues = [json.loads(l) for l in r.stdout.splitlines() if l.strip()]
        source = repo
    for i in issues:
        i["number"] = norm_number(i["number"])
        i.setdefault("state", "open")
        i["state"] = str(i["state"]).lower()
        if i.get("state_reason"):
            i["state_reason"] = str(i["state_reason"]).lower()
    os.makedirs(p["base"], exist_ok=True)
    with open(p["tracker"], "w", encoding="utf-8") as fh:
        json.dump({"source": source, "fetched": today(), "issues": issues}, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    n_open = sum(i["state"] == "open" for i in issues)
    print(f"read {len(issues)} issues from {source} ({n_open} open) into {p['tracker']}")


def _tokens(text):
    counts = {}
    for w in re.findall(r"[a-z][a-z0-9_]+", text.lower()):
        if w not in STOP and len(w) > 2:
            counts[w] = counts.get(w, 0) + 1
    return counts


def _weigh(counts, idf):
    v = {w: (1 + math.log(c)) * idf.get(w, 0) for w, c in counts.items()}
    norm = math.sqrt(sum(x * x for x in v.values())) or 1
    return {w: x / norm for w, x in v.items()}


def _issue_text(i):
    # the title says what is asked; the body adds the words a user would use
    return " ".join([i["title"]] * 3 + [i.get("body") or ""])


def _finding_text(f):
    return " ".join([f["title"]] * 2 + [f["key"].split(":")[2].replace("-", " "), f["current"], f["expected"]])


def tracker_match(args):
    t = load_tracker(args.dir)
    if not t:
        die("no tracker read yet; run `findings.py tracker fetch` first", 1)
    led = load(args.dir)
    rows = ([by_id(led)[i] for i in resolve_ids(led, args.ids)] if args.ids
            else sorted([f for f in led["findings"] if f["status"] in LIVE], key=lambda f: f["id"]))
    issues = t["issues"]
    docs = [_tokens(_finding_text(f)) for f in rows] + [_tokens(_issue_text(i)) for i in issues]
    n = len(docs)
    df = {}
    for c in docs:
        for w in c:
            df[w] = df.get(w, 0) + 1
    idf = {w: math.log((1 + n) / (1 + k)) + 1 for w, k in df.items()}
    fv = [_weigh(c, idf) for c in docs[:len(rows)]]
    iv = [_weigh(c, idf) for c in docs[len(rows):]]
    shown = 0
    for f, a in zip(rows, fv):
        linked = {r["number"] for r in f.get("tracker_refs") or []}
        scored = []
        for i, b in zip(issues, iv):
            if i["number"] in linked:
                continue
            x, y = (a, b) if len(a) < len(b) else (b, a)
            sim = sum(v * y.get(w, 0) for w, v in x.items())
            if sim >= args.threshold:
                scored.append((sim, i))
        scored.sort(key=lambda s: -s[0])
        if not scored:
            continue
        shown += 1
        print(f"{f['id']}  {f['title']}" + (f"  (linked: {', '.join(ref_label(r) for r in f['tracker_refs'])})"
                                            if f.get("tracker_refs") else ""))
        for sim, i in scored[:args.top]:
            state = i.get("state", "?") + (f", {i['state_reason']}" if i.get("state_reason") else "")
            extra = (f", {i['thumbs']} +1" if i.get("thumbs") else "") + (f", {i['comments']} comments" if i.get("comments") else "")
            print(f"    {sim:.2f}  {ref_label(i)}  {i['title']}  ({state}{extra})")
    if not shown:
        print("no likely matches")
        return
    print(f"\n{shown} finding(s) with candidates. A candidate is a lead, not a verdict: read the issue and its "
          "comments (`tracker show N`), then `tracker link ID N --as RELATION`.")


def tracker_search(args):
    """Issues whose title or body matches a regular expression, most-wanted first. With no pattern:
    the most-wanted open issues, to check against the findings the other way round."""
    t = load_tracker(args.dir)
    if not t:
        die("no tracker read yet; run `findings.py tracker fetch` first", 1)
    pattern = " ".join(args.ids)
    try:
        rx = re.compile(pattern, re.I) if pattern else None
    except re.error as e:
        die(f"bad pattern: {e}", 2)
    hits = [i for i in t["issues"] if (not args.open or i.get("state") == "open")
            and (rx is None or rx.search(i["title"] + "\n" + (i.get("body") or "")))]
    if rx is None:
        hits = [i for i in hits if i.get("state") == "open"]
    hits.sort(key=lambda i: (-(i.get("thumbs") or 0), -(i.get("comments") or 0)))
    linked = {}
    if os.path.exists(paths(args.dir)["findings"]):
        for f in load(args.dir)["findings"]:
            for r in f.get("tracker_refs") or []:
                linked.setdefault(r["number"], []).append(f["id"])
    for i in hits[:args.limit]:
        state = i.get("state", "?") + (f", {i['state_reason']}" if i.get("state_reason") else "")
        extra = (f", {i['thumbs']} +1" if i.get("thumbs") else "") + (f", {i['comments']} comments" if i.get("comments") else "")
        print(f"{ref_label(i):>6}  {i['title']}  ({state}{extra})"
              + (f"  [linked: {', '.join(linked[i['number']])}]" if i["number"] in linked else ""))
    print(f"{len(hits)} match(es)" + (f", first {args.limit} shown" if len(hits) > args.limit else ""))


def tracker_show(args):
    """One issue with its comments, through `gh api` (`gh issue view` fails on some gh releases)."""
    t = load_tracker(args.dir) or {}
    num = norm_number(args.number)
    repo = args.repo or t.get("source")
    issue = next((i for i in t.get("issues", []) if i["number"] == num), None)
    if not isinstance(num, int) or not repo or "/" not in repo:
        if issue:  # an imported tracker: show what was imported
            print(json.dumps(issue, indent=1, ensure_ascii=False))
            return
        die(f"{num} isn't a GitHub issue in tracker.json; pass --repo OWNER/NAME", 1)
    r = run_gh(args.dir, ["api", f"repos/{repo}/issues/{num}", "--jq",
                          '"#\\(.number) \\(.title) (\\(.state)\\(if .state_reason then ", " + .state_reason else "" end), '
                          '\\(.reactions["+1"]) +1) by \\(.user.login) [\\(.author_association)]\\n\\(.html_url)\\n\\n\\(.body // "")"'])
    if r.returncode != 0:
        die(f"gh failed reading {repo}#{num}: {r.stderr.strip()}", 1)
    print(r.stdout.rstrip())
    r = run_gh(args.dir, ["api", f"repos/{repo}/issues/{num}/comments?per_page=100", "--paginate", "--jq",
                          '.[] | "\\n--- \\(.user.login) [\\(.author_association)] \\(.created_at[0:10])\\n\\(.body)"'])
    if r.returncode != 0:
        die(f"gh failed reading the comments of {repo}#{num}: {r.stderr.strip()}", 1)
    print(r.stdout.rstrip() or "\n(no comments)")


def tracker_link(args, unlink):
    led = load(args.dir)
    fid = resolve_ids(led, [args.id])[0]
    f = by_id(led)[fid]
    num = norm_number(args.number)
    refs = [r for r in f.get("tracker_refs") or [] if r["number"] != num]
    old_path = issue_path(args.dir, f)
    if unlink:
        if len(refs) == len(f.get("tracker_refs") or []):
            die(f"{fid} isn't linked to {num}", 1)
        event = f"tracker unlinked: {num}"
    else:
        if args.relation not in RELATIONS:
            die(f"--as must be one of {list(RELATIONS)}", 1)
        t = load_tracker(args.dir) or {"issues": [], "source": None}
        issue = next((i for i in t["issues"] if i["number"] == num), None)
        if issue is None and not args.title:
            die(f"{num} isn't in tracker.json; run `tracker fetch` again, or pass --title (and --url)", 1)
        ref = {"number": num, "relation": args.relation, "source": t.get("source")}
        for k in ("title", "url", "state", "state_reason", "thumbs"):
            if issue and issue.get(k) is not None:
                ref[k] = issue[k]
        if args.title:
            ref["title"] = args.title
        if args.url:
            ref["url"] = args.url
        if args.note:
            ref["note"] = args.note.strip()
        refs.append(ref)
        event = f"tracker {args.relation}: {ref_label(ref)}"
    if refs:
        f["tracker_refs"] = refs
    else:
        f.pop("tracker_refs", None)
    f["history"].append({"audit": len(led["audits"]), "date": today(), "event": event})
    refresh_issue(args.dir, f, old_path)
    save(args.dir, led)
    render_report(args.dir, led)
    print(f"{fid} {event}")


# ---------------------------------------------------------------- plan

WAVES = [
    ("risk", "Data loss and security", "Findings marked data-loss or security, whatever their effort"),
    ("quick-wins", "Quick wins", "Blocker, High or Medium with low effort"),
    ("high-larger", "High impact, larger", "Blocker or High with medium, high or xhigh effort"),
    ("medium-larger", "Medium, larger", "Medium with medium, high or xhigh effort"),
    ("low", "Low", "Low severity; deferred unless asked for"),
]


def wave_of(f):
    if f.get("risk"):
        return "risk"
    if f["severity"] == "low":
        return "low"
    if f["effort"] == "low":
        return "quick-wins"
    return "high-larger" if f["severity"] in ("blocker", "high") else "medium-larger"


def plan_sort_key(f):
    # approved first (the user already said yes), regressions next, then severity,
    # bugs before features, and findings of one feature together so a fix session stays in one area
    return (f["status"] != "approved", not f.get("regressed"), SEVERITIES.index(f["severity"]),
            f["tracker"] != "Bug", f["feature"].lower(), EFFORTS.index(f["effort"]), f["id"])


def suggest_plan(led, feature=None, include_low=False, limit=None, approved_only=False):
    rows = [f for f in led["findings"] if f["status"] in (("approved",) if approved_only else OPEN)]
    if feature:
        fl = feature.lower()
        rows = [f for f in rows if fl in (f["feature"].lower(), f["key"].split(":")[0])]
    waves = []
    for key, name, rule in WAVES:
        items = sorted([f for f in rows if wave_of(f) == key], key=plan_sort_key)
        waves.append({"key": key, "name": name, "rule": rule, "items": items,
                      "deferred": key == "low" and not (include_low or approved_only)})
    if limit:
        left = limit
        for w in waves:
            if w["deferred"]:
                continue
            w["items"], over = w["items"][:left], w["items"][left:]
            left -= len(w["items"])
            w["cut"] = len(over)
    return waves


def plan_items(led):
    plan = led.get("plan") or {}
    idx = by_id(led)
    return [idx[i] for i in plan.get("items", []) if i in idx]


def plan_new_since(led):
    """Open findings outside the plan that were found (or reopened) after it was accepted."""
    plan = led.get("plan")
    if not plan:
        return []
    since, inplan = plan.get("audit", 0), set(plan.get("items", []))
    return sorted([f for f in led["findings"] if f["status"] in OPEN and f["id"] not in inplan
                   and (f.get("first_seen", 0) > since
                        or any(h.get("audit", 0) > since and h["event"].startswith("reopened")
                               for h in f.get("history", [])))], key=sort_key)


def plan_next(led):
    return next((f for f in plan_items(led) if f["status"] in OPEN), None)


def effort_mix(items):
    return " · ".join(f"{sum(f['effort'] == e for f in items)} {e}" for e in EFFORTS
                      if any(f["effort"] == e for f in items))


def plan_line(f, n=None):
    mark = {"done": "[x]", "resolved": "[x]", "dismissed": "[-]"}.get(f["status"], "[ ]")
    num = f"{n}. " if n is not None else ""
    return (f"{num}{mark} {f['id']} · {f['title']} ({area_label(f)} · {f['severity']} · effort {f['effort']})"
            + (f" — {f['status']}" if f["status"] not in ("approved", "done") else ""))


def render_plan(project, led):
    p = paths(project)
    items = plan_items(led)
    if not items:
        if os.path.exists(p["plan"]):
            os.remove(p["plan"])
        return
    done = [f for f in items if f["status"] in CLOSED]
    nxt = plan_next(led)
    L = ["# Fix plan", "",
         "_Rendered by `findings.py` from `findings.json`. Change it with `/loose-ends plan`; work it with `/loose-ends next`._", "",
         f"Accepted {led['plan'].get('created', '?')}. Progress: {len(done)} of {len(items)} closed"
         + (f". Next: {nxt['id']} · {nxt['title']}." if nxt else ". Plan complete."), ""]
    stale = plan_new_since(led)
    if stale:
        L += [f"**Out of date:** {len(stale)} open finding(s) arrived after this plan was accepted "
              f"({', '.join(f['id'] + ' ' + f['severity'] for f in stale[:8])}"
              + (", …" if len(stale) > 8 else "") + "). Run `/loose-ends plan` to revise it.", ""]
    for i, f in enumerate(items, 1):
        L.append(plan_line(f, i))
    L.append("")
    with open(p["plan"], "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))


def cmd_plan(args):
    led = load(args.dir)
    if args.clear:
        led.pop("plan", None)
        save(args.dir, led)
        render_report(args.dir, led)
        print("plan cleared")
        return
    if args.set:
        ids = resolve_ids(led, args.set)
        idx = by_id(led)
        closed = [i for i in ids if idx[i]["status"] not in OPEN]
        if closed:
            die("plan items must be open: " + ", ".join(f"{i} ({idx[i]['status']})" for i in closed), 1)
        drafts = [i for i in ids if idx[i]["status"] == "draft"]
        if drafts and not args.approve:
            die("these are drafts; accepting a plan approves them, so pass --approve: " + ", ".join(drafts), 1)
        led["plan"] = {"created": today(), "audit": len(led["audits"]), "items": ids}
        save(args.dir, led)
        if drafts:
            set_status(args, drafts, "approved", "approved (in fix plan)")
            led = load(args.dir)
        render_report(args.dir, led)
        print(f"plan set: {len(ids)} items ({effort_mix([idx[i] for i in ids])}); {paths(args.dir)['plan']}")
        return
    if args.next:
        f = plan_next(led)
        if not led.get("plan"):
            die("no plan; run `findings.py plan --suggest` and `plan --set` first", 1)
        if f is None:
            print("plan complete")
            return
        items = plan_items(led)
        closed = sum(x["status"] in CLOSED for x in items)
        print(f"{f['id']}\t{f['status']}\t{closed} of {len(items)} closed\t{f['title']}")
        return
    if led.get("plan") and not args.suggest:
        items = plan_items(led)
        closed = sum(f["status"] in CLOSED for f in items)
        print(f"plan accepted {led['plan'].get('created')}: {closed} of {len(items)} closed")
        for i, f in enumerate(items, 1):
            print("  " + plan_line(f, i))
        nxt = plan_next(led)
        print(f"next: {nxt['id']} · {nxt['title']}" if nxt else "plan complete")
        return
    waves = suggest_plan(led, args.feature, args.include_low, args.limit, args.approved_only)
    n = 0
    total = []
    for w in waves:
        if not w["items"] and not w.get("cut"):
            continue
        if w["deferred"]:
            print(f"\n{w['name']}: {len(w['items'])} deferred (add --include-low to plan them)")
            continue
        if not w["items"]:
            print(f"\nWave: {w['name']}: {w['cut']} cut by --limit")
            continue
        print(f"\nWave: {w['name']} ({w['rule']}): {len(w['items'])}, effort {effort_mix(w['items'])}")
        for f in w["items"]:
            n += 1
            total.append(f)
            print(f"  {n}. {f['id']}  {f['status']:<8} {f['severity']:<7} {f['effort']:<6}  {area_label(f)}: {f['title']}")
        if w.get("cut"):
            print(f"  … {w['cut']} more cut by --limit")
    if not total:
        print("nothing open to plan")
        return
    print(f"\nsuggested: {len(total)} items, effort {effort_mix(total)}")
    print("ids: " + ",".join(f["id"] for f in total))


STOP = set("a an and the of to for in on from with by or at as is are be its it this that via new".split())


def _doc_vector(f, idf):
    text = " ".join([f["title"], f["key"].split(":")[2].replace("-", " "), f["current"], f["expected"],
                     " ".join(f["done"])])
    counts = {}
    for w in re.findall(r"[a-z][a-z0-9_]+", text.lower()):
        if w not in STOP and len(w) > 2:
            counts[w] = counts.get(w, 0) + 1
    if idf is None:
        return counts
    v = {w: (1 + math.log(c)) * idf.get(w, 0) for w, c in counts.items()}
    norm = math.sqrt(sum(x * x for x in v.values())) or 1
    return {w: x / norm for w, x in v.items()}


def likely_dupes(rows, threshold=0.25, same_area=False):
    """Pairs of findings that probably describe the same gap, by TF-IDF cosine similarity of their text.

    Each audit agent already de-duplicates within its own area, so new findings are compared across areas
    only (unless same_area); a new finding is compared with every open finding, since a re-audit may
    name an existing gap with a different key. Rows from findings.json carry an `id`."""
    counts = [_doc_vector(f, None) for f in rows]
    n = len(rows)
    df = {}
    for c in counts:
        for w in c:
            df[w] = df.get(w, 0) + 1
    idf = {w: math.log((1 + n) / (1 + k)) + 1 for w, k in df.items()}  # smoothed: never zero
    vecs = [_doc_vector(f, idf) for f in rows]
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            a, b = rows[i], rows[j]
            if a["key"] == b["key"] or (a.get("id") and b.get("id")):
                continue  # two stored findings were already reviewed
            if not same_area and not (a.get("id") or b.get("id")) \
                    and a["key"].split(":")[0] == b["key"].split(":")[0]:
                continue
            va, vb = (vecs[i], vecs[j]) if len(vecs[i]) < len(vecs[j]) else (vecs[j], vecs[i])
            sim = sum(x * vb.get(w, 0) for w, x in va.items())
            if sim >= threshold:
                out.append((sim, a, b))
    return sorted(out, key=lambda x: -x[0])


def cmd_dupes(args):
    _, incoming, errs = read_findings(args.files)
    if errs:
        die("invalid findings:\n  " + "\n  ".join(errs), 2)
    rows = list(incoming)
    if not args.incoming_only and os.path.exists(paths(args.dir)["findings"]):
        keys = {f["key"] for f in incoming}
        rows += [f for f in load(args.dir)["findings"] if f["status"] in OPEN and f["key"] not in keys]
    pairs = likely_dupes(rows, args.threshold, args.same_area)
    if not pairs:
        print("no likely duplicates")
        return
    print(f"{len(pairs)} pair(s) worth comparing, most alike first. Read both; if they share a root cause,"
          " keep the finding that names the real need and fold the other in (or reuse the stored key):")
    name = lambda f: f.get("id") or f["key"]
    for sim, a, b in pairs:
        print(f"  {sim:.2f}  {name(a)}  <->  {name(b)}\n        {a['title']}\n        {b['title']}")


# ---------------------------------------------------------------- github

def gh_cmd():
    """The gh executable; LOOSE_ENDS_GH overrides it (the tests use a fake)."""
    return os.environ.get("LOOSE_ENDS_GH", "gh")


def run_gh(project, argv, stdin=None):
    try:
        # run in the project, so gh finds the project's repository
        r = subprocess.run([gh_cmd()] + argv, input=stdin, capture_output=True, text=True, cwd=project)
    except FileNotFoundError:
        die("the GitHub CLI `gh` isn't installed (https://cli.github.com); nothing changed", 1)
    return r


def github_body(f):
    """The issue file without its heading and title line (GitHub shows the title), plus a footer
    that names the finding so the issue can be traced back and found by search."""
    lines = issue_markdown(f).split("\n")
    lines = [l for l in lines[2:] if not l.startswith("Title: ")]
    body = "\n".join(lines).strip()
    return (body + f"\n\n---\nFiled from loose-ends: {f['id']} · `{f['key']}`\n")


def cmd_github(args):
    led = load(args.dir)
    idx = by_id(led)
    repo_args = ["--repo", args.repo] if args.repo else []
    if args.close:
        ids = resolve_ids(led, args.ids) if args.ids else [f["id"] for f in led["findings"]]
        rows = [idx[i] for i in ids if idx[i].get("github") and not idx[i]["github"].get("closed")
                and idx[i]["status"] in CLOSED]
        skipped = [i for i in ids if args.ids and idx[i]["status"] not in CLOSED]
        if skipped:
            print("still open in loose-ends, not closed: " + ", ".join(skipped))
        if not rows:
            print("nothing to close")
            return
        for f in rows:
            gh = f["github"]
            note = {"done": "Fixed", "resolved": "No longer present", "dismissed": "Won't fix"}[f["status"]]
            events = [h["event"] for h in f.get("history", []) if not h["event"].startswith(("filed on GitHub", "closed on GitHub"))]
            last = events[-1] if events else ""
            comment = f"{note} ({f['id']}, loose-ends): {last}"
            if args.dry_run:
                print(f"would close {gh['repo']}#{gh['number']}  {f['id']}  {comment}")
                continue
            # comment, then close: older gh releases have no `issue close --comment`
            r = run_gh(args.dir, ["issue", "comment", str(gh["number"]), "--repo", gh["repo"], "--body", comment])
            if r.returncode == 0:
                r = run_gh(args.dir, ["issue", "close", str(gh["number"]), "--repo", gh["repo"]])
            if r.returncode != 0:
                save(args.dir, led)
                render_report(args.dir, led)
                die(f"gh failed closing {gh['url']} for {f['id']}: {r.stderr.strip()}", 1)
            gh["closed"] = today()
            f["history"].append({"audit": len(led["audits"]), "date": today(),
                                 "event": f"closed on GitHub: {gh['url']}"})
            if os.path.exists(issue_path(args.dir, f)):
                write_issue(args.dir, f)
            print(f"closed {gh['url']}  {f['id']}")
        if not args.dry_run:
            save(args.dir, led)
            render_report(args.dir, led)
        return

    if not args.ids:
        die("name the findings to file: IDS or `approved`", 1)
    tokens = [t for t in re.split(r"[,\s]+", " ".join(args.ids)) if t]
    want_all = any(t.lower() == "approved" for t in tokens)
    rest = [t for t in tokens if t.lower() != "approved"]
    ids = [f["id"] for f in led["findings"] if f["status"] == "approved"] if want_all else []
    ids += [i for i in resolve_ids(led, rest) if i not in ids] if rest else []
    not_approved = [i for i in ids if idx[i]["status"] != "approved"]
    if not_approved:
        die("only approved issues are filed; approve these first (or leave them out): "
            + ", ".join(f"{i} ({idx[i]['status']})" for i in not_approved) + ". Nothing filed.", 1)
    already = [idx[i] for i in ids if idx[i].get("github")]
    for f in already:
        print(f"already filed: {f['id']}  {f['github']['url']}")
    rows = [idx[i] for i in ids if not idx[i].get("github")]
    if not args.include_tracked:
        # an issue that already asks for this (or declined it) gets a comment, not a duplicate
        tracked = [f for f in rows if any(r["relation"] in ("requested", "partly-done", "done", "declined")
                                          for r in f.get("tracker_refs") or [])]
        for f in tracked:
            refs = ", ".join(f"{r['relation']} {ref_label(r)}" for r in f["tracker_refs"]
                             if r["relation"] in ("requested", "partly-done", "done", "declined"))
            print(f"already in the tracker, not filed: {f['id']}  ({refs}); comment there instead, "
                  "or pass --include-tracked")
        rows = [f for f in rows if f not in tracked]
    if not rows:
        print("nothing to file")
        return

    # read-only checks, also on a dry run, so problems show before anyone confirms
    r = run_gh(args.dir, ["repo", "view", "--json", "nameWithOwner,viewerPermission",
                          "-q", '.nameWithOwner + " " + .viewerPermission'] + ([args.repo] if args.repo else []))
    if r.returncode != 0:
        die("gh can't see the repository (run `gh auth status`, or pass --repo OWNER/NAME): "
            + r.stderr.strip(), 1)
    repo, _, perm = r.stdout.strip().partition(" ")
    if perm not in MAINTAINER_PERMS:
        # in a clone of someone else's project, gh defaults to the upstream repository
        msg = (f"{repo} isn't yours to triage (your access: {perm or 'unknown'}): these issues would go to "
               f"another project's maintainers. Pass --repo for your own repository, or --not-mine if "
               f"filing there is really intended.")
        if args.dry_run:
            print("WARNING: " + msg)
        elif not args.not_mine:
            die(msg + " Nothing filed.", 1)
    wanted = set(args.label or []) | ({TRACKER_LABELS[f["tracker"]] for f in rows} if args.tracker_labels else set())
    if wanted:
        # `gh api` rather than `gh label list`, which older gh releases (still in distros) lack
        r = run_gh(args.dir, ["api", f"repos/{repo}/labels", "--paginate", "--jq", ".[].name"])
        if r.returncode != 0:
            die(f"gh failed listing labels: {r.stderr.strip()}", 1)
        missing = sorted(wanted - set(r.stdout.split("\n")))
        if missing:
            die(f"labels missing in {repo}: {', '.join(missing)}. Create them (on the repository's Labels page, "
                f"or `gh label create NAME --repo {repo}` with gh 2.13 or later) or leave them out. Nothing filed.", 1)

    filed = 0
    for f in rows:
        labels = list(args.label or []) + ([TRACKER_LABELS[f["tracker"]]] if args.tracker_labels else [])
        if args.dry_run:
            print(f"would file in {repo}: {f['id']}  {f['title']}"
                  + (f"  [labels: {', '.join(labels)}]" if labels else "")
                  + f"  ({len(github_body(f))} chars)")
            continue
        argv = ["issue", "create", "--repo", repo, "--title", f["title"], "--body-file", "-"]
        for l in labels:
            argv += ["--label", l]
        r = run_gh(args.dir, argv, stdin=github_body(f))
        url = (r.stdout.strip().splitlines() or [""])[-1]
        m = re.search(r"/issues/(\d+)$", url)
        if r.returncode != 0 or not m:
            if filed:
                save(args.dir, led)
                render_report(args.dir, led)
            die(f"gh failed filing {f['id']} after {filed} filed (those are recorded): "
                + (r.stderr.strip() or r.stdout.strip()), 1)
        f["github"] = {"repo": repo, "number": int(m.group(1)), "url": url, "filed": today()}
        f["history"].append({"audit": len(led["audits"]), "date": today(), "event": f"filed on GitHub: {url}"})
        write_issue(args.dir, f)
        filed += 1
        print(f"filed {url}  {f['id']}  {f['title']}")
    if filed:
        save(args.dir, led)
        render_report(args.dir, led)


def cmd_show(args):
    led = load(args.dir)
    fid = resolve_ids(led, [args.id])[0]
    print(issue_markdown(by_id(led)[fid]))


def cmd_report(args):
    led = load(args.dir)
    render_report(args.dir, led)
    print(paths(args.dir)["report"])
    if args.out:
        out = os.path.abspath(os.path.expanduser(args.out))
        if os.path.isdir(out):
            out = os.path.join(out, "REPORT.md")
        with open(paths(args.dir)["report"], encoding="utf-8") as src, open(out, "w", encoding="utf-8") as dst:
            dst.write(src.read())
        print(f"copied to {out}")


# ---------------------------------------------------------------- rendering

def describe_scope(scope):
    feats = scope.get("features", ["*"])
    lenses = scope.get("lenses", DEFAULT_LENSES)
    f = "all features" if "*" in feats else "features: " + ", ".join(feats)
    if sorted(lenses) == sorted(LENSES):
        l = "all lenses incl. serendipity"
    elif "*" in lenses or sorted(lenses) == sorted(DEFAULT_LENSES):
        l = "all core lenses"
    else:
        l = "lenses: " + ", ".join(lenses)
    return f"{f}; {l}" + ("; filtered" if scope.get("filtered") else "")


def sort_key(f):
    return (SEVERITIES.index(f["severity"]), EFFORTS.index(f["effort"]), f["id"])


def quick_wins(led):
    return sorted([f for f in led["findings"] if f["status"] in OPEN
                   and f["severity"] in ("blocker", "high", "medium") and f["effort"] == "low"], key=sort_key)


def issue_path(project, f):
    return os.path.join(paths(project)["issues"], f"{f['id']}-{slug(f['title'])}.md")


def evidence_lines(f):
    out = []
    for e in f.get("evidence", []):
        if isinstance(e, dict):
            loc = e.get("file") or e.get("ui") or ""
            note = e.get("note", "")
            out.append(f"- `{loc}`" + (f": {note}" if note else "") if e.get("file") else f"- UI: {loc}" + (f": {note}" if note else ""))
        else:
            out.append(f"- {e}")
    return out


def issue_markdown(f):
    done_box = "x" if f["status"] == "done" else " "
    meta = (f"Severity: {f['severity'].capitalize()} · Effort: {f['effort']} · Lens: {f['lens']} · "
            f"Feature: {area_label(f)} · Status: {f['status']}")
    if f.get("risk"):
        meta += f" · Risk: {RISKS[f['risk']]}"
    gh = f.get("github")
    if gh:
        meta += f" · GitHub: {gh['url']}" + (" (closed)" if gh.get("closed") else "")
    if f.get("regressed"):
        meta += " · Regressed"
    if f.get("confirmed_in_ui"):
        meta += " · Confirmed in UI"
    if f.get("verified") is False:
        meta += " · UNVERIFIED"
    why = f"Root cause: {f.get('root_cause', 'unknown')} · Change: {', '.join(f.get('change_type') or [])}"
    for g, c in (f.get("categories") or {}).items():
        why += f" · {GROUPS[g]['label']}: {CATEGORY_NAMES[c]}"
    d = f.get("decision")
    if d:
        why += f"\nDecision: {d['value']}" + (f" ({d['reason']})" if d.get("reason") else "") + f", {d['date']}"
    lines = [
        f"# {f['id']} · {f['title']}", "",
        f"Title: {f['title']}",
        f"Priority: {PRIORITY[f['severity']]}",
        f"Tracker: {f['tracker']}",
        meta, why, "",
        "## Current behavior", f["current"].strip(), "",
        "## Expected behavior", f["expected"].strip(), "",
        "## Context", f["context"].strip(), "",
    ]
    ev = evidence_lines(f)
    if ev:
        lines += ["Evidence:"] + ev + [""]
    w = f.get("workaround")
    if w:
        lines += [f"Workaround today: {WORKAROUND_TOOLS[w['tool']]}: {w['description'].strip()}"
                  + (" **Load-bearing**: retiring it needs a migration plan." if w.get("load_bearing") else ""), ""]
    refs = f.get("tracker_refs") or []
    if refs:
        lines += ["In the issue tracker:"]
        for r in refs:
            name = f"[{ref_label(r)}]({r['url']})" if r.get("url") else ref_label(r)
            state = ", ".join(x for x in (r.get("state"), r.get("state_reason"),
                                          f"{r['thumbs']} +1" if r.get("thumbs") else None) if x)
            lines.append(f"- {RELATIONS[r['relation']]}: {name}" + (f" {r['title']}" if r.get("title") else "")
                         + (f" ({state})" if state else "") + (f". {r['note']}" if r.get("note") else ""))
        lines.append("")
    if f.get("instances"):
        lines += ["Instances (same root cause):"] + [f"- {x}" for x in f["instances"]] + [""]
    if f.get("interpretations"):
        lines += ["Other readings: " + f["interpretations"].strip(), ""]
    if f.get("verified") is False:
        lines += ["Unverified: absence could not be confirmed from the code; check before building.", ""]
    lines += ["## Scope", f["scope"].strip(), ""]
    qs = f.get("questions") or []
    if qs:
        lines += ["## Product decisions"]
        lines += [f"{n}. {q['q']} " + (f"**{q['a']}**" if q.get("a") else "**Open: ask before building.**")
                  for n, q in enumerate(qs, 1)]
        lines.append("")
    lines += ["## What Done Looks Like"]
    lines += [f"- [{done_box}] {c}" for c in f["done"]]
    if f.get("dismiss_reason") and f["status"] == "dismissed":
        lines += ["", f"Dismissed: {f['dismiss_reason']}"]
    lines += ["", f"<!-- loose-ends key: {f['key']} -->", ""]
    return "\n".join(lines)


def write_issue(project, f):
    p = paths(project)
    os.makedirs(p["issues"], exist_ok=True)
    with open(issue_path(project, f), "w", encoding="utf-8") as fh:
        fh.write(issue_markdown(f))


def refresh_issue(project, f, old_path):
    """Keep an existing issue file in step with findings.json (title changes rename it)."""
    if os.path.exists(old_path):
        os.remove(old_path)
        write_issue(project, f)


def table(rows):
    out = ["| ID | Title | Feature | Lens | Effort | Status |", "|---|---|---|---|---|---|"]
    for f in rows:
        title = (f["title"].replace("|", "\\|") + (" (regressed)" if f.get("regressed") else "")
                 + (" (unverified)" if f.get("verified") is False else ""))
        feature = area_label(f).replace("|", "\\|")
        out.append(f"| {f['id']} | {title} | {feature} | {f['lens']} | {f['effort']} | {f['status']} |")
    return out


def render_report(project, led):
    p = paths(project)
    os.makedirs(p["base"], exist_ok=True)
    openf = sorted([f for f in led["findings"] if f["status"] in OPEN], key=sort_key)
    last = led["audits"][-1] if led["audits"] else None
    L = ["# Loose ends report", ""]
    L.append("_Rendered by `findings.py` from `findings.json`; edits here are overwritten. "
             "Use `/loose-ends approve|dismiss|fix` instead._")
    L.append("")
    if last:
        L.append(f"Last audit: #{last['n']} on {last['date']}, {describe_scope(last['scope'])}"
                 + (f", commit `{last['commit']}`" if last.get("commit") else "") + ".")
        L.append("")

    L += ["## Summary", "", "| Severity | Open | Draft | Approved |", "|---|---|---|---|"]
    for s in SEVERITIES:
        o = [f for f in openf if f["severity"] == s]
        L.append(f"| {s.capitalize()} | {len(o)} | {sum(f['status'] == 'draft' for f in o)} | "
                 f"{sum(f['status'] == 'approved' for f in o)} |")
    L.append(f"| **Total** | **{len(openf)}** | **{sum(f['status'] == 'draft' for f in openf)}** | "
             f"**{sum(f['status'] == 'approved' for f in openf)}** |")
    closed = {s: sum(f["status"] == s for f in led["findings"]) for s in CLOSED}
    deferred = sorted([f for f in led["findings"] if f["status"] == "deferred"], key=sort_key)
    undecided = sum(f["status"] == "draft" and not f.get("decision") for f in openf)
    L += ["", (f"Deferred: {len(deferred)}. " if deferred else "")
          + "Closed: " + ", ".join(f"{v} {k}" for k, v in closed.items()) + "."
          + (f" Undecided drafts: {undecided} (`/loose-ends decide`)." if undecided else ""), ""]

    if last and last.get("summary") and len(led["audits"]) > 1:
        s = last["summary"]
        L += ["## Since the previous audit", "",
              f"- New: {s.get('new', 0)}", f"- Reopened (regressions): {s.get('reopened', 0)}",
              f"- Still open: {s.get('still_open', 0)}",
              f"- Not re-found, to check: {s.get('not_refound', 0)}",
              f"- Suppressed because dismissed earlier: {s.get('suppressed', 0)}", ""]
    stale = [f for f in openf if f.get("not_refound_in")]
    if stale:
        L += ["### Not re-found in the last audit", "",
              "Check each in the code; `resolve` it if the gap is gone, keep it if the audit missed it.", ""]
        L += table(stale) + [""]

    pitems = plan_items(led)
    if pitems:
        nxt = plan_next(led)
        pc = sum(f["status"] in CLOSED for f in pitems)
        stale = plan_new_since(led)
        L += ["## Fix plan", "", f"{pc} of {len(pitems)} closed"
              + (f"; next: {nxt['id']} · {nxt['title']}" if nxt else "; complete") + ". See `PLAN.md`."
              + (f" Out of date: {len(stale)} open finding(s) arrived since it was accepted." if stale else ""), ""]

    qw = quick_wins(led)
    if qw:
        L += ["## Quick wins", "", "Blocker, High or Medium impact with low effort.", ""] + table(qw) + [""]

    L += ["## Findings by severity", ""]
    for s in SEVERITIES:
        rows = [f for f in openf if f["severity"] == s]
        L.append(f"### {s.capitalize()} ({len(rows)})")
        L.append("")
        L += (table(rows) if rows else ["None."]) + [""]

    worked = [f for f in openf if f.get("workaround")]
    if worked:
        L += ["## Findings by workaround", "",
              "What users reach for today instead. Each is demand that already exists.", ""]
        for tool, name in WORKAROUND_TOOLS.items():
            rows = [f for f in worked if f["workaround"]["tool"] == tool]
            if rows:
                lb = sum(bool(f["workaround"].get("load_bearing")) for f in rows)
                L += [f"### {name} ({len(rows)}" + (f", {lb} load-bearing" if lb else "") + ")", ""]
                L += table(rows) + [""]

    for gk, g in GROUPS.items():
        grouped = [f for f in openf if (f.get("categories") or {}).get(gk)]
        if not grouped:
            continue
        L += [f"## {g['heading']}", ""]
        for c in g["categories"]:
            rows = [f for f in grouped if f["categories"][gk] == c]
            if rows:
                L += [f"### {CATEGORY_NAMES[c]} ({len(rows)})", ""] + table(rows) + [""]
        L += [f"{g['what']}: `{g['file']}`.", ""]

    tracked = [f for f in sorted(led["findings"], key=sort_key) if f.get("tracker_refs") and f["status"] in LIVE]
    if tracked:
        L += ["## In the issue tracker", "",
              "Open findings that the project's issue tracker already discusses. A request is demand; "
              "a decline is a decision already made.", "",
              "| ID | Title | Status | Tracker |", "|---|---|---|---|"]
        for f in tracked:
            refs = ", ".join(f"{r['relation']} " + (f"[{ref_label(r)}]({r['url']})" if r.get("url") else ref_label(r))
                             + (f" ({r['thumbs']} +1)" if r.get("thumbs") else "") for r in f["tracker_refs"])
            L.append(f"| {f['id']} | {f['title'].replace('|', '/')} | {f['status']} | {refs} |")
        L.append("")

    if deferred:
        L += ["## Deferred", "", "Decided \"later\": still real, re-checked by audits, revisited with "
              "`/loose-ends decide --include-deferred`.", "", "| ID | Title | Severity | Reason |", "|---|---|---|---|"]
        for f in deferred:
            reason = (f.get("decision") or {}).get("reason", "")
            L.append(f"| {f['id']} | {f['title'].replace('|', '/')} | {f['severity']} | {reason.replace('|', '/')} |")
        L.append("")

    lens_counts = {}
    for f in openf:
        lens_counts[f["lens"]] = lens_counts.get(f["lens"], 0) + 1
    if lens_counts:
        L += ["## Open findings by lens", "", "| Lens | Open |", "|---|---|"]
        for lens in LENSES:
            if lens in lens_counts:
                L.append(f"| {lens} | {lens_counts[lens]} |")
        L.append("")

    drafts = [f for f in openf if f["status"] == "draft"]
    if drafts:
        L += ["## Draft issues for review", "",
              "Decide them in one interview with `/loose-ends decide`, or approve with "
              "`/loose-ends approve LE-001,LE-004` (or `all`, or `drafts:high`) and dismiss with "
              "`/loose-ends dismiss LE-002 \"reason\"`.", ""]
        for f in drafts:
            body = issue_markdown(f).replace(f"# {f['id']} ·", f"### {f['id']} ·", 1)
            body = re.sub(r"^## ", "#### ", body, flags=re.M)
            L += [body.rstrip(), "", "---", ""]

    approved = [f for f in openf if f["status"] == "approved"]
    if approved:
        L += ["## Approved issues", ""]
        for f in approved:
            L.append(f"- [{f['id']} · {f['title']}](issues/{os.path.basename(issue_path(project, f))})"
                     + (f" · GitHub [#{f['github']['number']}]({f['github']['url']})" if f.get("github") else ""))
        L.append("")

    gone = sorted([f for f in led["findings"] if f["status"] in CLOSED], key=lambda f: f["id"])
    if gone:
        L += ["## Closed", "", "| ID | Title | Status | Note |", "|---|---|---|---|"]
        for f in gone:
            events = [h["event"] for h in f.get("history", []) if not h["event"].startswith(("filed on GitHub", "closed on GitHub"))]
            note = f.get("dismiss_reason") if f["status"] == "dismissed" else (events[-1] if events else "")
            gh = f.get("github")
            if gh:
                note = (note or "") + f" · GitHub [#{gh['number']}]({gh['url']})" + (" (closed)" if gh.get("closed") else "")
            L.append(f"| {f['id']} | {f['title'].replace('|', '/')} | {f['status']} | {(note or '').replace('|', '/')} |")
        L.append("")

    if led["audits"]:
        L += ["## Audit history", "", "| # | Date | Scope | New | Reopened | Not re-found |", "|---|---|---|---|---|---|"]
        for a in led["audits"]:
            s = a.get("summary", {})
            L.append(f"| {a['n']} | {a['date']} | {describe_scope(a['scope'])} | {s.get('new', 0)} | "
                     f"{s.get('reopened', 0)} | {s.get('not_refound', 0)} |")
        L.append("")

    with open(p["report"], "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    render_plan(project, led)


# ---------------------------------------------------------------- cli

def main(argv=None):
    ap = argparse.ArgumentParser(description="loose-ends findings")
    ap.add_argument("--dir", default=".", help="project directory (default: cwd)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").set_defaults(fn=cmd_init)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    k = sub.add_parser("keys")
    k.add_argument("--feature")
    k.add_argument("--lens")
    k.set_defaults(fn=cmd_keys)
    c = sub.add_parser("check")
    c.add_argument("files", nargs="+")
    c.set_defaults(fn=cmd_check)
    du = sub.add_parser("dupes")
    du.add_argument("files", nargs="+")
    du.add_argument("--threshold", type=float, default=0.25, help="text similarity 0-1 (default 0.25)")
    du.add_argument("--same-area", action="store_true", help="also compare new findings within one area")
    du.add_argument("--incoming-only", action="store_true", help="don't compare with open findings")
    du.set_defaults(fn=cmd_dupes)
    m = sub.add_parser("merge")
    m.add_argument("files", nargs="+")
    m.add_argument("--commit")
    m.add_argument("--features", help="scope: comma-separated features (default *)")
    m.add_argument("--lenses", help="scope: comma-separated lenses (default the core lenses)")
    m.add_argument("--filtered", action="store_true",
                   help="the command reports only some findings in its scope (power, workarounds): "
                        "record the audit but mark nothing not re-found")
    m.add_argument("--partial", action="store_true",
                   help="add or correct the given findings only: no audit recorded, nothing marked not re-found")
    m.set_defaults(fn=cmd_merge)
    for name, fn in [("approve", cmd_approve), ("reopen", cmd_reopen)]:
        s = sub.add_parser(name)
        s.add_argument("ids", nargs="+")
        s.set_defaults(fn=fn)
    d = sub.add_parser("dismiss")
    d.add_argument("ids", nargs="+")
    d.add_argument("--reason", required=True)
    d.set_defaults(fn=cmd_dismiss)
    for name, fn in [("done", cmd_done), ("resolve", cmd_resolve)]:
        s = sub.add_parser(name)
        s.add_argument("ids", nargs="+")
        s.add_argument("--note")
        s.set_defaults(fn=fn)
    de = sub.add_parser("decide")
    de.add_argument("ids", nargs="*", help="IDS then build|later|never; nothing with --queue")
    de.add_argument("--reason", help="in the user's words; required for later and never")
    de.add_argument("--queue", action="store_true", help="print the interview queue")
    de.add_argument("--feature")
    de.add_argument("--include-deferred", action="store_true", help="with --queue: revisit deferred findings")
    de.set_defaults(fn=cmd_decide)
    q = sub.add_parser("question")
    q.add_argument("id")
    q.add_argument("text")
    q.add_argument("--answer")
    q.set_defaults(fn=cmd_question)
    an = sub.add_parser("answer")
    an.add_argument("id")
    an.add_argument("n", type=int)
    an.add_argument("text")
    an.set_defaults(fn=cmd_answer)
    t = sub.add_parser("tracker")
    t.add_argument("action", nargs="?", choices=["fetch", "match", "search", "show", "link", "unlink"])
    t.add_argument("rest", nargs="*", help="match: IDS; search: PATTERN (a regular expression); link/unlink: ID NUMBER")
    t.add_argument("--open", action="store_true", help="search: open issues only")
    t.add_argument("--limit", type=int, default=25, help="search: issues shown (default 25)")
    t.add_argument("--repo", help="fetch: OWNER/NAME (default: the repository gh sees from the project)")
    t.add_argument("--from", dest="from_file", help="fetch: a JSON list of issues from another tracker")
    t.add_argument("--threshold", type=float, default=0.2, help="match: text similarity 0-1 (default 0.2)")
    t.add_argument("--top", type=int, default=3, help="match: candidates per finding (default 3)")
    t.add_argument("--as", dest="relation", help="link: " + "|".join(RELATIONS))
    t.add_argument("--note", help="link: what the issue or its maintainer says, briefly")
    t.add_argument("--title", help="link: the issue title, for an issue not in tracker.json")
    t.add_argument("--url", help="link: the issue URL, for an issue not in tracker.json")
    t.set_defaults(fn=cmd_tracker)
    e = sub.add_parser("edit")
    e.add_argument("id")
    e.add_argument("field", choices=["severity", "effort", "tracker", "verified", "risk"] + EDIT_TEXT)
    e.add_argument("value")
    e.set_defaults(fn=cmd_edit)
    pl = sub.add_parser("plan")
    pl.add_argument("--suggest", action="store_true", help="suggest an order even if a plan exists")
    pl.add_argument("--feature")
    pl.add_argument("--include-low", action="store_true")
    pl.add_argument("--approved-only", action="store_true",
                    help="suggest from approved findings only (after `decide`: what the user chose to build)")
    pl.add_argument("--limit", type=int)
    pl.add_argument("--set", nargs="+", metavar="IDS", help="accept a plan in this order")
    pl.add_argument("--approve", action="store_true", help="with --set: approve the drafts in it")
    pl.add_argument("--next", action="store_true", help="print the next open plan item")
    pl.add_argument("--clear", action="store_true")
    pl.set_defaults(fn=cmd_plan)
    g = sub.add_parser("github")
    g.add_argument("ids", nargs="*", help="IDS, or `approved` for every approved issue not yet filed")
    g.add_argument("--repo", help="OWNER/NAME (default: the repository gh sees from the project)")
    g.add_argument("--label", action="append", help="add this label to every issue (repeatable)")
    g.add_argument("--tracker-labels", action="store_true",
                   help="also label by tracker: Bug -> bug, Feature -> enhancement, Support -> documentation")
    g.add_argument("--not-mine", action="store_true",
                   help="allow filing on a repository where you lack triage access (someone else's project)")
    g.add_argument("--close", action="store_true",
                   help="close the GitHub issues of done, resolved or dismissed findings")
    g.add_argument("--include-tracked", action="store_true",
                   help="also file findings already requested, done or declined in the issue tracker")
    g.add_argument("--dry-run", action="store_true", help="print what would happen; change nothing")
    g.set_defaults(fn=cmd_github)
    sh = sub.add_parser("show")
    sh.add_argument("id")
    sh.set_defaults(fn=cmd_show)
    rp = sub.add_parser("report")
    rp.add_argument("--out", help="also copy REPORT.md to this file or folder")
    rp.set_defaults(fn=cmd_report)
    # `tracker search --limit 10 PATTERN`: argparse won't take a positional after an option there, so
    # leftovers of the tracker command are its positionals
    args, extra = ap.parse_known_args(argv)
    if extra:
        if args.cmd != "tracker" or any(x.startswith("-") for x in extra):
            ap.error("unrecognized arguments: " + " ".join(extra))
        args.rest = list(args.rest) + extra
    args.dir = os.path.abspath(args.dir)
    if args.cmd == "tracker":
        rest = args.rest
        if args.action == "show":
            if len(rest) != 1:
                ap.error("tracker show takes NUMBER")
            args.number = rest[0]
        elif args.action in ("link", "unlink"):
            if len(rest) != 2:
                ap.error(f"tracker {args.action} takes ID NUMBER")
            args.id, args.number = rest
        else:
            if rest and args.action not in ("match", "search"):
                ap.error("unexpected arguments: " + " ".join(rest))
            args.ids = rest
    rename_old_file(args.dir)
    AREA_NAMES.update(read_area_names(args.dir))
    args.fn(args)


if __name__ == "__main__":
    main()
