import pytest
from skillforge.review.validate import SkillValidator


def test_validator_checks_required_fields():
    """Validator ensures required frontmatter fields."""
    validator = SkillValidator()

    invalid_skill = {
        "metadata": {
            "description": "Missing name field",
        },
        "body": "# Test\n\nContent",
    }

    errors = validator.validate(invalid_skill)
    assert len(errors) > 0
    assert any("name" in str(e).lower() for e in errors)


def test_validator_accepts_valid_skill():
    """Validator accepts well-formed skills."""
    validator = SkillValidator()

    valid_skill = {
        "metadata": {
            "name": "test_skill",
            "description": "A test skill",
            "type": "utility",
        },
        "body": "# Test Skill\n\nContent here.",
    }

    errors = validator.validate(valid_skill)
    assert len(errors) == 0


def test_validator_checks_body_not_empty():
    """Validator ensures skill body is not empty."""
    validator = SkillValidator()

    invalid_skill = {
        "metadata": {
            "name": "empty_skill",
            "description": "Empty skill",
            "type": "utility",
        },
        "body": "",
    }

    errors = validator.validate(invalid_skill)
    assert len(errors) > 0


def test_validator_checks_name_format():
    """Validator ensures skill names are valid."""
    validator = SkillValidator()

    invalid_skill = {
        "metadata": {
            "name": "Invalid Name With Spaces",
            "description": "Test",
            "type": "utility",
        },
        "body": "Content",
    }

    errors = validator.validate(invalid_skill)
    assert len(errors) > 0
