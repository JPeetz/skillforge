import tempfile
from skillforge.evolve.skill_manager import SkillManager


def test_skill_manager_create_load():
    """SkillManager creates and loads skills with new API (name, metadata, body)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        manager = SkillManager(skills_dir=tmpdir)
        metadata = {
            "name": "text-summarizer",
            "description": "Summarizes long text into key points",
            "version": "1.0.0",
        }
        body = "# Text Summarizer\n\nCondenses text into a concise summary."
        file_path = manager.create_skill("text-summarizer", metadata, body)

        assert file_path.endswith("text-summarizer.md")

        loaded = manager.load_skill("text-summarizer")
        assert loaded["name"] == "text-summarizer"
        assert loaded["metadata"]["version"] == "1.0.0"
        assert loaded["body"] == body


def test_skill_manager_list():
    """SkillManager lists all available skills."""
    with tempfile.TemporaryDirectory() as tmpdir:
        manager = SkillManager(skills_dir=tmpdir)
        for i in range(3):
            manager.create_skill(
                f"skill_{i}",
                {"name": f"skill_{i}", "description": f"Skill {i}", "version": "1.0.0"},
                f"# Skill {i}",
            )
        skills = manager.list_skills()
        assert len(skills) == 3
