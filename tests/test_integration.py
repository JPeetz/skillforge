from skillforge.capture.session_store import SessionStore
from skillforge.evolve.skill_manager import SkillManager
from skillforge.review.validate import SkillValidator
from skillforge.review.evaluate import SkillEvaluator
from skillforge.publish.readme import ReadmeGenerator

def test_full_skill_lifecycle(tmp_skillforge_dir, sample_session, sample_skill):
    """Test complete skill lifecycle: capture → evolve → review → publish."""
    
    # Phase 1: Capture session
    session_store = SessionStore(storage_path=f"{tmp_skillforge_dir}/sessions")
    session_store.save_session(sample_session)
    loaded_session = session_store.load_session("test_session_1")
    assert loaded_session["session_id"] == "test_session_1"
    
    # Phase 2: Evolve skill
    skill_manager = SkillManager(skills_dir=f"{tmp_skillforge_dir}/skills")
    skill_manager.create_skill(sample_skill)
    stored_skill = skill_manager.load_skill("text-summarizer")
    assert stored_skill["name"] == "text-summarizer"
    
    # Phase 3: Review skill
    validator = SkillValidator()
    errors = validator.validate(stored_skill)
    assert len(errors) == 0
    
    evaluator = SkillEvaluator()
    scores = evaluator.evaluate(stored_skill)
    assert scores["overall"] > 0.5
    
    # Phase 4: Publish
    generator = ReadmeGenerator()
    readme = generator.generate(stored_skill)
    assert "Text Summarizer" in readme
    assert "1.0.0" in readme
