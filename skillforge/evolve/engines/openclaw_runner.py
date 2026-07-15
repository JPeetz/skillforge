"""Subprocess management for OpenClaw runner."""
import subprocess
import logging
from pathlib import Path
from typing import Dict, Any, Optional, List

logger = logging.getLogger(__name__)


class OpenClawRunner:
    """Manages OpenClaw as a subprocess for agent-driven evolution."""

    def __init__(self, openclaw_path: Optional[str] = None):
        """Initialize with path to OpenClaw executable."""
        self.openclaw_path = openclaw_path or "openclaw"
        self._process: Optional[subprocess.Popen] = None

    def run_evolution(self, skills_dir: str, sessions_dir: str) -> Dict[str, Any]:
        """Run OpenClaw evolution on a set of sessions.

        Returns a dict with stdout, stderr, and return code.
        """
        cmd = [
            self.openclaw_path,
            "evolve",
            "--skills-dir", skills_dir,
            "--sessions-dir", sessions_dir,
        ]

        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300,
            )
            return {
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode,
            }
        except FileNotFoundError:
            logger.error("OpenClaw not found at %s", self.openclaw_path)
            return {"stdout": "", "stderr": "OpenClaw not found", "returncode": 1}
        except subprocess.TimeoutExpired:
            logger.error("OpenClaw evolution timed out")
            return {"stdout": "", "stderr": "Timeout", "returncode": 124}

    def is_available(self) -> bool:
        """Check if OpenClaw is available on the system."""
        try:
            result = subprocess.run(
                [self.openclaw_path, "--version"],
                capture_output=True, text=True, timeout=5
            )
            return result.returncode == 0
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False
