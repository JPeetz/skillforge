from skillforge.storage.local import LocalStorage
from skillforge.capture.session_store import SessionStore
from skillforge.evolve.skill_manager import SkillManager
from skillforge.review.validate import SkillValidator
from skillforge.review.evaluate import SkillEvaluator
from skillforge.publish.readme import ReadmeGenerator


def test_full_skill_lifecycle(tmp_skillforge_dir, sample_session, sample_skill):
    """Test complete skill lifecycle: capture → evolve → review → publish."""

    # Phase 1: Capture — persist session
    storage = LocalStorage(f"{tmp_skillforge_dir}/sessions")
    session_store = SessionStore(storage)
    storage.write("sessions", sample_session["session_id"], sample_session)

    loaded_session = session_store.get_session(sample_session["session_id"])
    assert loaded_session["session_id"] == sample_session["session_id"]

    # Phase 2: Evolve — create and load skill
    skill_manager = SkillManager(skills_dir=f"{tmp_skillforge_dir}/skills")
    skill_manager.create_skill(
        sample_skill["metadata"]["name"],
        sample_skill["metadata"],
        sample_skill["body"],
    )
    stored_skill = skill_manager.load_skill("text-summarizer")
    assert stored_skill["name"] == "text-summarizer"

    # Phase 3: Review skill (nested metadata format)
    validator = SkillValidator()
    errors = validator.validate(sample_skill)
    assert len(errors) == 0

    evaluator = SkillEvaluator()
    scores = evaluator.evaluate(stored_skill)
    assert scores["overall"] > 0.5

    # Phase 4: Publish — generate README
    generator = ReadmeGenerator()
    readme = generator.generate(stored_skill)
    assert "Text Summarizer" in readme
    assert "1.0.0" in readme
