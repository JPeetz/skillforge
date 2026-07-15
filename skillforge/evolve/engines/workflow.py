"""Fixed 3-stage evolution pipeline workflow."""
import logging
from typing import Dict, List, Any, Optional
from skillforge.evolve.pipeline.summarizer import SessionSummarizer
from skillforge.evolve.pipeline.aggregation import SessionAggregator
from skillforge.evolve.pipeline.execution import SkillExecutor

logger = logging.getLogger(__name__)


class WorkflowEngine:
    """Fixed 3-stage pipeline: summarize → aggregate → execute."""

    def __init__(self, output_dir: str):
        self.summarizer = SessionSummarizer()
        self.aggregator = SessionAggregator()
        self.executor = SkillExecutor(output_dir)

    def run(self, sessions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Execute the full 3-stage pipeline on a list of sessions.

        Returns a list of generated skill proposals.
        """
        results = []

        # Stage 1: Summarize each session
        trajectories = []
        for session in sessions:
            traj = self.summarizer.summarize(session)
            trajectories.append(traj)
            logger.debug("Summarized session %s", session.get("session_id"))

        # Stage 2: Aggregate by skill references
        groups = self.aggregator.aggregate(sessions)

        # Stage 3: Execute — generate skills from aggregated groups
        for skill_name, group_sessions in groups.items():
            proposal = {
                "name": skill_name,
                "description": f"Skill derived from {len(group_sessions)} sessions",
                "version": "1.0.0",
                "body": f"# {skill_name}\n\nAuto-generated from {len(group_sessions)} sessions.",
            }
            result = self.executor.execute(proposal)
            results.append(result)

        logger.info("Pipeline completed: %d skills generated", len(results))
        return results
