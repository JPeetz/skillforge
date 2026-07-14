import tempfile
from pathlib import Path
import pytest
from skillforge.evolve.skill_manager import SkillManager


@pytest.fixture
def skill_dir():
    """Create temporary skill directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


def test_skill_manager_load_skill(skill_dir):
    """SkillManager loads SKILL.md files."""
    skill_file = Path(skill_dir) / "test_skill.md"
    skill_file.write_text("""---
name: test_skill
description: A test skill
type: utility
---

# Test Skill

This is a test skill.
""")

    manager = SkillManager(skill_dir)
    skill = manager.load_skill("test_skill")

    assert skill["name"] == "test_skill"
    assert skill["metadata"]["description"] == "A test skill"
    assert skill["metadata"]["type"] == "utility"


def test_skill_manager_list_skills(skill_dir):
    """SkillManager lists available skills."""
    Path(skill_dir).mkdir(parents=True, exist_ok=True)

    for name in ["skill_a", "skill_b", "skill_c"]:
        skill_file = Path(skill_dir) / f"{name}.md"
        skill_file.write_text(f"""---
name: {name}
description: Test skill
---

# {name}
""")

    manager = SkillManager(skill_dir)
    skills = manager.list_skills()

    assert len(skills) >= 3
    assert "skill_a" in skills
    assert "skill_b" in skills


def test_skill_manager_parse_frontmatter():
    """SkillManager correctly parses YAML frontmatter."""
    manager = SkillManager(".")

    content = """---
name: my_skill
description: Does something
parameters:
  - name: input
    type: string
---

# My Skill
"""

    metadata, body = manager._parse_skill_file(content)

    assert metadata["name"] == "my_skill"
    assert metadata["description"] == "Does something"
    assert metadata["parameters"][0]["name"] == "input"
    assert "# My Skill" in body


def test_skill_manager_create_skill(skill_dir):
    """SkillManager creates new SKILL.md files."""
    manager = SkillManager(skill_dir)

    metadata = {
        "name": "new_skill",
        "description": "A newly created skill",
        "type": "action"
    }
    body = "# New Skill\n\nThis skill was created programmatically."

    file_path = manager.create_skill("new_skill", metadata, body)

    assert Path(file_path).exists()
    assert "new_skill" in manager.list_skills()

    loaded = manager.load_skill("new_skill")
    assert loaded["metadata"]["name"] == "new_skill"
    assert loaded["metadata"]["type"] == "action"


def test_skill_manager_update_skill(skill_dir):
    """SkillManager updates existing SKILL.md files."""
    manager = SkillManager(skill_dir)

    # Create initial skill
    initial_metadata = {
        "name": "update_test",
        "description": "Initial description"
    }
    manager.create_skill("update_test", initial_metadata, "# Initial")

    # Update it
    updated_metadata = {
        "name": "update_test",
        "description": "Updated description",
        "version": "1.1"
    }
    manager.update_skill("update_test", updated_metadata, "# Updated\n\nNew content")

    loaded = manager.load_skill("update_test")
    assert loaded["metadata"]["description"] == "Updated description"
    assert loaded["metadata"]["version"] == "1.1"
    assert "Updated" in loaded["body"]
