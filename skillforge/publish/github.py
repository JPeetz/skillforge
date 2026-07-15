"""GitHub commit, PR, and branch operations."""
import os
import subprocess
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional

logger = logging.getLogger(__name__)


class GitHubPublisher:
    """Handles GitHub operations: commit, push, and PR creation."""

    def __init__(self, repo_path: str, token: Optional[str] = None):
        self.repo_path = Path(repo_path)
        self.token = token or os.environ.get("GITHUB_TOKEN", "")
        self._ensure_repo()

    def _ensure_repo(self) -> None:
        """Ensure the path is a valid git repository."""
        if not (self.repo_path / ".git").exists():
            raise ValueError(f"Not a git repository: {self.repo_path}")

    def _git(self, *args: str) -> subprocess.CompletedProcess:
        """Run a git command in the repo directory."""
        cmd = ["git", "-C", str(self.repo_path)] + list(args)
        logger.debug("Running: %s", " ".join(cmd))
        return subprocess.run(cmd, capture_output=True, text=True)

    def commit(self, files: List[str], message: str) -> Dict[str, Any]:
        """Stage and commit files with the given message.

        Returns a dict with success status and commit hash.
        """
        if not files:
            return {"success": False, "error": "No files to commit"}

        for f in files:
            self._git("add", f)

        result = self._git("commit", "-m", message)
        if result.returncode != 0:
            logger.error("Commit failed: %s", result.stderr)
            return {"success": False, "error": result.stderr.strip()}

        # Get the commit hash
        hash_result = self._git("rev-parse", "HEAD")
        commit_hash = hash_result.stdout.strip() if hash_result.returncode == 0 else ""

        logger.info("Committed %d files: %s", len(files), commit_hash[:8])
        return {"success": True, "commit_hash": commit_hash}

    def push(self, branch: str = "main", remote: str = "origin") -> Dict[str, Any]:
        """Push commits to the remote repository."""
        result = self._git("push", remote, branch)
        if result.returncode != 0:
            logger.error("Push failed: %s", result.stderr)
            return {"success": False, "error": result.stderr.strip()}

        logger.info("Pushed to %s/%s", remote, branch)
        return {"success": True, "branch": branch, "remote": remote}

    def create_pr(self, title: str, body: str, base: str = "main",
                  head: str = None) -> Dict[str, Any]:
        """Create a pull request using the GitHub CLI (gh)."""
        if not head:
            # Use current branch
            branch_result = self._git("rev-parse", "--abbrev-ref", "HEAD")
            head = branch_result.stdout.strip()

        try:
            result = subprocess.run(
                ["gh", "pr", "create", "--title", title, "--body", body,
                 "--base", base, "--head", head],
                capture_output=True, text=True,
                cwd=str(self.repo_path),
                env={**os.environ, "GITHUB_TOKEN": self.token} if self.token else None,
            )
            if result.returncode != 0:
                logger.error("PR creation failed: %s", result.stderr)
                return {"success": False, "error": result.stderr.strip()}

            pr_url = result.stdout.strip()
            logger.info("Created PR: %s", pr_url)
            return {"success": True, "pr_url": pr_url}
        except FileNotFoundError:
            return {"success": False, "error": "GitHub CLI (gh) not found. Install from https://cli.github.com/"}

    def get_status(self) -> Dict[str, Any]:
        """Get current repository status."""
        status_result = self._git("status", "--porcelain")
        branch_result = self._git("rev-parse", "--abbrev-ref", "HEAD")

        files = [line[3:] for line in status_result.stdout.strip().split("\n") if line]

        return {
            "branch": branch_result.stdout.strip(),
            "modified_files": files,
            "has_changes": len(files) > 0,
        }
