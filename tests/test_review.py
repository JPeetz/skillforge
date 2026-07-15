from skillforge.review.validate import SkillValidator
from skillforge.review.evaluate import SkillEvaluator


def test_validator_valid(sample_skill):
    """Validator accepts well-formed skills in nested metadata format."""
    validator = SkillValidator()
    errors = validator.validate(sample_skill)
    assert len(errors) == 0


def test_validator_missing_name():
    """Validator detects missing name field in metadata."""
    validator = SkillValidator()
    skill = {
        "metadata": {"description": "Test", "version": "1.0.0"},
        "body": "Test",
    }
    errors = validator.validate(skill)
    assert any("name" in e.lower() for e in errors)


def test_evaluator_scores(sample_skill):
    """Evaluator returns valid scores from nested metadata format."""
    evaluator = SkillEvaluator()
    scores = evaluator.evaluate(sample_skill)
    assert "overall" in scores
    assert 0 <= scores["overall"] <= 1.0
