#!/usr/bin/env python3
"""Minimal Project Agent: scan, manifest, create & push repos to GitHub

This is a conservative, self-contained implementation sufficient for
dry-run scans and pushing projects if `config.json` and `.github_token`
are configured.

Usage:
  python project_agent.py --dry-run
  python project_agent.py [--private]

Notes:
 - `config.json` must contain `github_username`, `scan_paths`, `output_dir`, and `max_scan_depth`.
 - `.github_token` should contain the Personal Access Token on a single line.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List

import requests

try:
    from git import Repo, GitCommandError
except Exception:
    Repo = None  # type: ignore


PROJECT_MARKERS = {
    "python": ["requirements.txt", "pyproject.toml", "setup.py"],
    "nodejs": ["package.json"],
    "java": ["pom.xml", "build.gradle"],
    "rust": ["Cargo.toml"],
    "go": ["go.mod"],
    "web": ["index.html"],
}


def load_config(path: Path) -> Dict:
    if not path.exists():
        raise FileNotFoundError(f"Config not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def load_token(path: Path) -> str | None:
    if not path.exists():
        return None
    content = path.read_text(encoding="utf-8").strip()
    # skip commented lines
    for line in content.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        return line
    return None


def detect_project_type(dir_path: Path) -> str | None:
    files = {p.name for p in dir_path.iterdir() if p.is_file()}
    for t, markers in PROJECT_MARKERS.items():
        for m in markers:
            if m in files:
                return t
    return None


def scan_paths(scan_paths: List[str], max_depth: int) -> List[Dict]:
    found = []
    visited = set()

    def walk(base: Path, depth: int):
        if depth < 0:
            return
        try:
            for entry in base.iterdir():
                if entry.is_dir():
                    # avoid revisiting mount points/symlink loops
                    real = str(entry.resolve())
                    if real in visited:
                        continue
                    visited.add(real)
                    proj_type = detect_project_type(entry)
                    if proj_type:
                        found.append({
                            "path": str(entry),
                            "name": entry.name,
                            "type": proj_type,
                            "detected_at": datetime.utcnow().isoformat() + "Z",
                        })
                    walk(entry, depth - 1)
        except PermissionError:
            return
        except FileNotFoundError:
            return

    for p in scan_paths:
        base = Path(p)
        if not base.exists():
            continue
        walk(base, max_depth)

    return found


def save_manifest(manifest: Dict, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def create_github_repo(token: str, username: str, repo_name: str, private: bool) -> Dict:
    url = "https://api.github.com/user/repos"
    headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github.v3+json"}
    payload = {"name": repo_name, "private": bool(private)}
    r = requests.post(url, headers=headers, json=payload, timeout=30)
    if r.status_code in (201,):
        return r.json()
    # 422 may indicate already exists
    r.raise_for_status()
    return r.json()


def initialize_and_push(path: str, remote_url: str) -> None:
    if Repo is None:
        raise RuntimeError("GitPython is not installed. Install GitPython to enable pushing.")

    repo = None
    try:
        repo = Repo(path)
    except Exception:
        repo = Repo.init(path)

    # Stage all files
    try:
        repo.git.add(all=True)
    except Exception:
        pass

    # Commit if there are changes
    try:
        if repo.index.entries:
            repo.index.commit("Initial commit by AI Project Agent")
    except Exception:
        # fallback: attempt commit anyway
        try:
            repo.index.commit("Initial commit by AI Project Agent")
        except Exception:
            pass

    # Setup remote and push
    try:
        if "origin" in [r.name for r in repo.remotes]:
            origin = repo.remotes.origin
            origin.set_url(remote_url)
        else:
            repo.create_remote("origin", remote_url)
        repo.remotes.origin.push(refspec="HEAD:refs/heads/main")
    except GitCommandError as e:
        # try pushing to master if main fails
        try:
            repo.remotes.origin.push(refspec="HEAD:refs/heads/master")
        except Exception:
            raise


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Detect projects and write manifest without pushing")
    parser.add_argument("--private", action="store_true", help="Create GitHub repositories as private")
    args = parser.parse_args(argv)

    here = Path.cwd()
    cfg_path = here / "config.json"
    token_path = here / ".github_token"

    try:
        cfg = load_config(cfg_path)
    except Exception as e:
        print(f"Error loading config.json: {e}")
        return 2

    username = cfg.get("github_username")
    if not username or username == "YOUR_GITHUB_USERNAME":
        print("Please set `github_username` in config.json (or run setup.py). Aborting.")
        return 3

    token = load_token(token_path)
    if not token and not args.dry_run:
        print("No .github_token found or token empty. Create .github_token with your PAT or run setup.py. Aborting.")
        return 4

    scan_roots = cfg.get("scan_paths", [])
    max_depth = int(cfg.get("max_scan_depth", 3))
    out_dir = Path(cfg.get("output_dir", "organized_projects"))

    print("Scanning paths for projects...")
    projects = scan_paths(scan_roots, max_depth)
    print(f"Detected {len(projects)} projects")

    manifest = {
        "total_projects": len(projects),
        "detected_at": datetime.utcnow().isoformat() + "Z",
        "projects": projects,
    }

    manifest_path = out_dir / "projects_manifest.json"
    save_manifest(manifest, manifest_path)
    print(f"Saved manifest to {manifest_path}")

    if args.dry_run:
        print("Dry run complete. No repositories were created or pushed.")
        return 0

    # Proceed to create & push each project
    for p in projects:
        name = p["name"]
        path = p["path"]
        print(f"Processing: {name} at {path}")
        try:
            repo_info = create_github_repo(token, username, name, args.private)
            repo_url = repo_info.get("clone_url")
            if not repo_url:
                # fallback: construct URL with username
                repo_url = f"https://github.com/{username}/{name}.git"
            # Build remote URL with token for push
            remote_with_token = repo_url.replace("https://", f"https://{username}:{token}@")
            initialize_and_push(path, remote_with_token)
            print(f"Pushed {name} to {repo_url}")
            p["github_url"] = repo_url
        except requests.HTTPError as e:
            print(f"GitHub API error for {name}: {e}")
        except Exception as e:
            print(f"Error processing {name}: {e}")

    # update manifest with repo URLs
    save_manifest(manifest, manifest_path)
    print("All done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
