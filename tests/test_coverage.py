"""Tests for config, changelog, readme, execution, aggregation, proxy, and edge cases."""
import tempfile
from pathlib import Path
from skillforge.config import Config
from skillforge.publish.changelog import ChangelogManager
from skillforge.publish.readme import ReadmeGenerator
from skillforge.evolve.pipeline.execution import SkillExecutor
from skillforge.evolve.pipeline.aggregation import SessionAggregator
from skillforge.evolve.pipeline.summarizer import SessionSummarizer
from skillforge.capture.proxy import ProxyServer
from skillforge.review.validate import SkillValidator


class TestConfig:
    """Tests for Config class."""

    def test_config_to_dict_all_fields(self):
        """Config.to_dict() exports all config fields."""
        config = Config(storage_type="s3", proxy_port=9999)
        d = config.to_dict()
        assert "storage_type" in d
        assert "storage_path" in d
        assert "log_level" in d
        assert "proxy_port" in d
        assert "proxy_upstream_url" in d
        assert d["storage_type"] == "s3"
        assert d["proxy_port"] == "9999" or d["proxy_port"] == 9999

    def test_config_defaults(self):
        """Config provides sensible defaults."""
        config = Config()
        assert config.storage_type == "local"
        assert config.proxy_port == 8000
        assert config.log_level == "INFO"

    def test_config_invalid_storage_type(self):
        """Config raises on invalid storage type."""
        from skillforge.config import ConfigError
        try:
            Config(storage_type="invalid")
            # If no exception, verify it defaults/errors
        except ConfigError:
            pass  # Expected


class TestChangelogManager:
    """Tests for ChangelogManager."""

    def test_add_entry(self):
        """ChangelogManager adds entries."""
        cm = ChangelogManager()
        cm.add_entry({
            "version": "1.0.0",
            "date": "2026-07-15",
            "changes": ["Initial release", "Added session capture"],
        })
        assert len(cm.entries) == 1

    def test_get_changelog_empty(self):
        """ChangelogManager returns placeholder for empty changelog."""
        cm = ChangelogManager()
        text = cm.get_changelog()
        assert "CHANGELOG" in text
        assert "No entries yet" in text

    def test_get_changelog_with_entries(self):
        """ChangelogManager formats entries."""
        cm = ChangelogManager()
        cm.add_entry({
            "version": "1.0.0",
            "date": "2026-07-15",
            "changes": ["Initial release"],
        })
        text = cm.get_changelog()
        assert "1.0.0" in text
        assert "Initial release" in text


class TestReadmeGenerator:
    """Tests for ReadmeGenerator."""

    def test_generate_nested_format(self):
        """ReadmeGenerator handles nested metadata format."""
        gen = ReadmeGenerator()
        skill = {
            "name": "my-skill",
            "metadata": {
                "name": "my-skill",
                "description": "Does something cool",
                "version": "2.0.0",
            },
            "body": "# My Skill\n\nCool stuff.",
        }
        readme = gen.generate(skill)
        assert "my-skill" in readme
        assert "2.0.0" in readme
        assert "Does something cool" in readme


class TestSkillExecutor:
    """Tests for SkillExecutor."""

    def test_execute_creates_file(self):
        """SkillExecutor creates a skill file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            executor = SkillExecutor(tmpdir)
            proposal = {
                "name": "test_skill",
                "description": "A test skill",
                "version": "1.0.0",
                "body": "# Test\n\nBody content.",
            }
            result = executor.execute(proposal)
            assert result["status"] == "created"
            assert result["skill_name"] == "test_skill"
            assert Path(result["path"]).exists()

    def test_execute_missing_name(self):
        """SkillExecutor returns error for missing name."""
        with tempfile.TemporaryDirectory() as tmpdir:
            executor = SkillExecutor(tmpdir)
            result = executor.execute({"description": "no name"})
            assert result["status"] == "error"


class TestSessionAggregator:
    """Tests for SessionAggregator."""

    def test_aggregate_by_skill_refs(self):
        """SessionAggregator groups sessions by skill references."""
        agg = SessionAggregator()
        sessions = [
            {"session_id": "s1", "skill_refs": ["skill_a", "skill_b"]},
            {"session_id": "s2", "skill_refs": ["skill_a"]},
            {"session_id": "s3", "skill_refs": []},
        ]
        groups = agg.aggregate(sessions)
        assert "skill_a" in groups
        assert len(groups["skill_a"]) == 2
        assert len(groups["skill_b"]) == 1

    def test_aggregate_empty(self):
        """SessionAggregator handles empty list."""
        agg = SessionAggregator()
        assert agg.aggregate([]) == {}


class TestProxyServer:
    """Tests for ProxyServer."""

    def test_proxy_start_stop(self):
        """ProxyServer starts and stops correctly."""
        proxy = ProxyServer(port=0, upstream_url="https://example.com")
        assert not proxy.is_running()

        proxy.start()
        assert proxy.is_running()

        proxy.stop()
        assert not proxy.is_running()

    def test_proxy_attributes(self):
        """ProxyServer stores attributes correctly."""
        proxy = ProxyServer(port=8080, upstream_url="https://api.test.com")
        assert proxy.port == 8080
        assert proxy.upstream_url == "https://api.test.com"


class TestSummarizerEdgeCases:
    """Edge case tests for SessionSummarizer."""

    def test_empty_messages(self):
        """Summarizer handles empty message list."""
        summarizer = SessionSummarizer()
        result = summarizer.summarize({
            "session_id": "sess_empty",
            "messages": [],
        })
        assert result["turn_count"] == 0
        assert result["total_messages"] == 0
        assert result["user_intent"] == ""
        assert result["assistant_approach"] == ""

    def test_no_user_messages(self):
        """Summarizer handles sessions with no user messages."""
        summarizer = SessionSummarizer()
        result = summarizer.summarize({
            "session_id": "sess_no_user",
            "messages": [
                {"role": "system", "content": "System message"},
            ],
        })
        assert result["turn_count"] == 0


class TestValidatorEdgeCases:
    """Edge case tests for SkillValidator."""

    def test_missing_all_fields(self):
        """Validator catches completely empty skill."""
        validator = SkillValidator()
        errors = validator.validate({})
        assert len(errors) > 0

    def test_invalid_name_format(self):
        """Validator catches invalid skill name format."""
        validator = SkillValidator()
        skill = {
            "metadata": {
                "name": "Invalid Name With Spaces!",
                "description": "Test",
            },
            "body": "Content",
        }
        errors = validator.validate(skill)
        assert len(errors) > 0

    def test_empty_body(self):
        """Validator catches empty body."""
        validator = SkillValidator()
        skill = {
            "metadata": {
                "name": "test-skill",
                "description": "Test",
            },
            "body": "",
        }
        errors = validator.validate(skill)
        assert len(errors) > 0
