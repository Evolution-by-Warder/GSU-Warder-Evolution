#!/usr/bin/env python3
"""Fail-closed gate for the existing Warder IPK builders. No build side effects."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

OWNER = 44697180
ORG = "Evolution-by-Warder"
PRODUCTS = {"FullHDGlass", "GSU", "PiconHub", "Radio", "YouTube"}
REV = re.compile(r"[0-9a-f]{40}")
HASH = re.compile(r"[0-9a-f]{64}")
RUNTIME_SUFFIX = {".py", ".sh", ".xml", ".so", ".c", ".h", ".cpp", ".hpp"}
DATA_SEGMENTS = {
    "artwork", "assets", "catalog", "catalogue", "catalogs", "catalogues", "checkpoint",
    "checkpoints", "data", "design", "docs", "documentation", "graphics", "images", "locale",
    "logos", "manifests", "master", "master-v9", "picons", "previews", "recent_black",
    "reports", "screenshots", "templates", "tests", "translations", "workflows",
}
DATA_STEMS = re.compile(
    r"(?i)(?:^|[_-])(?:recent[_-]?black|master[_-]?v9|catalog(?:ue)?|manifest|checkpoint)(?:[_.-]|$)"
    r"|(?:source[_-]?watch|sat[_-]?manager|scan[_-]?engine|warder[_-]?recent[_-]?seed)"
)


def product_for_repo(repo):
    for name in PRODUCTS:
        if repo == ORG + "/" + name + "-Warder-Evolution":
            return name
    raise ValueError("Not a configured Warder software repository")


def software_path(path, product, central=False):
    """Only explicit installed runtime roots can authorize a build."""
    p = PurePosixPath(path)
    if p.is_absolute() or ".." in p.parts or not path or "\\" in path:
        return False
    if central:
        prefix = "products/" + product + "/"
        if not path.startswith(prefix):
            return False
        path = path[len(prefix):]
        if path.startswith("tree/"):
            path = path[len("tree/"):]
    elif path.startswith("products/"):
        return False
    if product == "FullHDGlass":
        if path in {"source/control/" + name for name in ("preinst", "postinst", "prerm", "postrm")}:
            return True
        roots = ("source/package-root/usr/lib/enigma2/python/",
                 "source/package-root/usr/share/enigma2/", "package-root/usr/lib/enigma2/python/",
                 "package-root/usr/share/enigma2/", "payload/usr/lib/enigma2/python/",
                 "payload/usr/share/enigma2/")
    else:
        runtime = {
            "GSU": ("plugin/src/GlassSysUtil/",),
            "Radio": ("plugin/src/WarderRadio/", "src/WarderRadio/"),
            "YouTube": ("plugin/src/WarderYouTube/", "plugin/Plugins/"),
            "PiconHub": ("plugin/src/WarderPiconHub/", "plugin/src/PiconHubWarderEvolution/"),
        }
        roots = runtime[product] + ("plugin/src/Plugins/", "plugin/src/Components/",
                 "plugin/src/Tools/", "plugin/native/", "native/", "src/Plugins/",
                 "usr/lib/enigma2/python/", "package-root/usr/lib/enigma2/python/",
                 "payload/usr/lib/enigma2/python/")
    root = next((r for r in roots if path.startswith(r)), None)
    if root is None:
        return False
    rel = PurePosixPath(path[len(root):])
    return (not any(part.lower() in DATA_SEGMENTS for part in rel.parts)
            and not DATA_STEMS.search(str(rel))
            and rel.suffix.lower() in RUNTIME_SUFFIX
            and not rel.name.lower().startswith(("test_", "test-"))
            and rel.name.lower() not in {"version.py", "__version__.py", "setup.py"})


def classify(changed, product, central=False):
    paths = sorted(set(changed))
    installed = [p for p in paths if software_path(p, product, central)]
    return dict(software=installed, other=[p for p in paths if p not in installed],
                software_sha256=hashlib.sha256(
                    json.dumps(installed, separators=(",", ":"), ensure_ascii=True).encode()
                ).hexdigest())


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.DEVNULL)


def git_paths(root, base, head):
    if not REV.fullmatch(base) or not REV.fullmatch(head) or base == head:
        raise ValueError("Two distinct full Git SHAs are required")
    # No renames: a move out of an installed runtime root also changes the package.
    git(root, "merge-base", "--is-ancestor", base, head)
    raw = git(root, "diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", base, head)
    return [s.decode("utf-8", "surrogateescape") for s in raw.split(b"\0") if s]


def check_approval(event, env, root, product=None):
    """Require the owner-dispatched, exact commit and separately approved runtime plan."""
    repo = env.get("GITHUB_REPOSITORY", "")
    central = repo == ORG + "/Trezor"
    if central:
        if product not in PRODUCTS:
            raise ValueError("Explicit central product is required")
    else:
        inferred = product_for_repo(repo)
        if product and product != inferred:
            raise ValueError("Approval belongs to another product")
        product = inferred
    if (env.get("GITHUB_ACTIONS") != "true" or env.get("GITHUB_EVENT_NAME") != "workflow_dispatch"
            or env.get("GITHUB_ACTOR_ID") != str(OWNER)
            or event.get("sender", {}).get("id") != OWNER
            or event.get("repository", {}).get("full_name") != repo):
        raise ValueError("IPK requires an explicit owner workflow dispatch")
    try:
        approval = json.loads(event["inputs"]["warder_software_approval"])
    except (KeyError, TypeError, json.JSONDecodeError):
        raise ValueError("Missing or invalid exact software approval") from None
    if central:
        if not isinstance(approval, dict) or set(approval) - PRODUCTS:
            raise ValueError("Central approval must identify the approved products independently")
        approval = approval.get(product)
    if not isinstance(approval, dict) or set(approval) != {"base", "head", "software_sha256"}:
        raise ValueError("Expected exact base, head and software_sha256 approval")
    base, head, signature = (approval[k] for k in ("base", "head", "software_sha256"))
    if not all(isinstance(v, str) for v in (base, head, signature)) or not HASH.fullmatch(signature):
        raise ValueError("Invalid exact software approval")
    if head != env.get("GITHUB_SHA") or git(root, "rev-parse", "HEAD").decode().strip() != head:
        raise ValueError("Checked out source does not match approved revision")
    if git(root, "status", "--porcelain", "--untracked-files=no"):
        raise ValueError("Tracked source differs from the approved revision")
    paths = classify(git_paths(root, base, head), product, central)
    if not paths["software"]:
        raise ValueError("No changed installed software; IPK build is forbidden")
    if paths["software_sha256"] != signature:
        raise ValueError("Installed software changed since the scope was approved")
    return paths


def require_approval(root, product=None):
    try:
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        return check_approval(event, os.environ, Path(root).resolve(), product)
    except (OSError, KeyError, TypeError, AttributeError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit("IPK BUILD BLOCKED: " + str(exc)) from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--product", choices=sorted(PRODUCTS))
    parser.add_argument("--plan", nargs=2, metavar=("BASE_SHA", "HEAD_SHA"))
    parser.add_argument("--central", action="store_true", help="Classify Trezor product paths in a read-only plan")
    args = parser.parse_args()
    if args.plan:
        if not args.product:
            parser.error("--plan requires --product")
        plan = classify(git_paths(args.root, *args.plan), args.product, args.central)
        print(json.dumps(plan, indent=2))
    else:
        plan = require_approval(args.root, args.product)
        print("IPK BUILD AUTHORIZED: " + plan["software_sha256"])


if __name__ == "__main__":
    main()
