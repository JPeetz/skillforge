import tempfile
from skillforge.evolve.skill_manager import SkillManager

def test_skill_manager_create_load(sample_skill):
    with tempfile.TemporaryDirectory() as tmpdir:
        manager = SkillManager(skills_dir=tmpdir)
        manager.create_skill(sample_skill)
        loaded = manager.load_skill("text-summarizer")
        assert loaded["name"] == "text-summarizer"
        assert loaded["version"] == "1.0.0"

def test_skill_manager_list():
    with tempfile.TemporaryDirectory() as tmpdir:
        manager = SkillManager(skills_dir=tmpdir)
        for i in range(3):
            manager.create_skill({"name": f"skill_{i}", "description": f"Skill {i}", "version": "1.0.0", "body": f"# Skill {i}"})
        skills = manager.list_skills()
        assert len(skills) == 3
