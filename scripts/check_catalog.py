#!/usr/bin/env python3
"""Check every plugin listed in the catalog.

For each entry in .claude-plugin/marketplace.json:
  - fetch the plugin at the pinned commit (`sha`) or ref,
  - run `claude plugin validate` on it,
  - check that its plugin.json name and version match the catalog entry,
  - check that no skill description contains < or > (zip uploads reject them),
  - check that it has a license.
Also validates the catalog itself. Exits non-zero on any problem.

Usage: python3 scripts/check_catalog.py   (needs git and the `claude` CLI)
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
problems = []


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def fetch(source, dest):
    if isinstance(source, str):  # a path inside this repo
        return (ROOT / source).resolve()
    kind = source.get("source")
    if kind == "github":
        url = f"https://github.com/{source['repo']}.git"
    elif kind in ("git", "url"):
        url = source["url"]
    else:
        raise RuntimeError(f"unsupported source type {kind!r}")
    target = source.get("sha") or source.get("ref") or "HEAD"
    run(["git", "init", "-q", str(dest)])
    r = run(["git", "fetch", "-q", "--depth", "1", url, target], cwd=dest)
    if r.returncode != 0:
        raise RuntimeError(f"could not fetch {url} at {target}: {r.stderr.strip()[-300:]}")
    run(["git", "checkout", "-q", "FETCH_HEAD"], cwd=dest)
    return dest / source.get("path", "")


def main():
    r = run(["claude", "plugin", "validate", str(ROOT)])
    if r.returncode != 0:
        problems.append(f"catalog: validation failed\n{r.stdout}{r.stderr}")
    catalog = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    names = [p["name"] for p in catalog.get("plugins", [])]
    if len(names) != len(set(names)):
        problems.append("catalog: duplicate plugin names")
    for entry in catalog.get("plugins", []):
        name = entry["name"]
        src = entry["source"]
        if isinstance(src, dict) and src.get("source") in ("github", "git", "url") and not src.get("sha"):
            problems.append(f"{name}: pin it to a commit with \"sha\" so updates go through review")
        with tempfile.TemporaryDirectory() as tmp:
            try:
                d = fetch(src, pathlib.Path(tmp) / name)
            except RuntimeError as e:
                problems.append(f"{name}: {e}")
                continue
            r = run(["claude", "plugin", "validate", str(d)])
            if r.returncode != 0:
                problems.append(f"{name}: plugin validation failed\n{r.stdout}{r.stderr}")
            manifest = json.loads((d / ".claude-plugin" / "plugin.json").read_text())
            if manifest.get("name") != name:
                problems.append(f"{name}: plugin.json name is {manifest.get('name')!r}")
            if entry.get("version") and manifest.get("version") != entry["version"]:
                problems.append(f"{name}: catalog says version {entry['version']}, "
                                f"plugin.json says {manifest.get('version')}")
            if not (manifest.get("license") or any((d / f).exists() for f in ("LICENSE", "LICENSE.md", "LICENSE.txt"))):
                problems.append(f"{name}: no license")
            for skill in d.glob("**/SKILL.md"):
                m = re.search(r"^description:(.*)$", skill.read_text(), re.M)
                if m and re.search(r"[<>]", m.group(1)):
                    problems.append(f"{name}: {skill.relative_to(d)} description contains < or >")
        print(f"checked {name}")
    if problems:
        print("\nPROBLEMS:\n- " + "\n- ".join(problems))
        sys.exit(1)
    print("All catalog checks passed.")


if __name__ == "__main__":
    main()
