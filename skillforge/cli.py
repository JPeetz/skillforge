"""Command-line interface for SkillForge."""
import os
from pathlib import Path
import click
from skillforge.config import Config
from skillforge.storage.local import LocalStorage
from skillforge.capture.session_store import SessionStore
from skillforge.evolve.skill_manager import SkillManager
from skillforge.review.validate import SkillValidator


@click.group()
@click.version_option()
def cli():
    """SkillForge — Skill lifecycle management platform."""
    pass


@cli.group()
def config():
    """Configuration management."""
    pass


@config.command()
def init():
    """Initialize SkillForge configuration."""
    import yaml
    config_dir = Path.home() / ".skillforge"
    config_dir.mkdir(exist_ok=True)

    config_file = config_dir / "config.yaml"
    if config_file.exists():
        click.echo(f"Config already exists: {config_file}")
        return

    cfg = Config()
    with open(config_file, 'w') as f:
        yaml.dump(cfg.to_dict(), f)
    click.echo(f"Config initialized: {config_file}")


@cli.group()
def capture():
    """Session capture operations."""
    pass


@capture.command()
@click.option("--agent-id", default="default", help="Agent ID")
@click.option("--storage-path", default=None, help="Storage path")
def session(agent_id, storage_path):
    """Create new session."""
    import uuid
    if storage_path is None:
        storage_path = str(Path.home() / ".skillforge" / "storage")

    storage = LocalStorage(storage_path)
    store = SessionStore(storage)
    session = store.create_session(agent_id)

    click.echo(f"Session created: {session['session_id']}")


@capture.command()
@click.option("--port", "-p", default=8000, help="Proxy port")
@click.option("--upstream", "-u", default="https://api.openrouter.com", help="Upstream URL")
def proxy(port, upstream):
    """Start the HTTP proxy for intercepting API calls."""
    from skillforge.capture.proxy import ProxyServer
    proxy_server = ProxyServer(port=port, upstream_url=upstream)
    try:
        proxy_server.start()
        click.echo(f"Proxy started on port {port} → {upstream}")
        click.echo("Press Ctrl+C to stop")
        import time
        while proxy_server.is_running():
            time.sleep(1)
    except KeyboardInterrupt:
        proxy_server.stop()
        click.echo("\nProxy stopped")


@cli.group()
def evolve():
    """Evolution engine operations."""
    pass


@evolve.command()
@click.option("--skill-dir", default=None, help="Skill directory")
def list_skills(skill_dir):
    """List available skills."""
    if skill_dir is None:
        skill_dir = str(Path.home() / ".skillforge" / "skills")

    manager = SkillManager(skill_dir)
    skills = manager.list_skills()

    click.echo(f"Found {len(skills)} skills:")
    for skill in skills:
        click.echo(f"  - {skill}")


@evolve.command()
@click.option("--skill-dir", default=None, help="Skill output directory")
@click.option("--sessions-path", default=None, help="Sessions directory")
def run(skill_dir, sessions_path):
    """Run the evolution pipeline."""
    import json
    from skillforge.evolve.engines.workflow import WorkflowEngine

    if skill_dir is None:
        skill_dir = str(Path.home() / ".skillforge" / "skills")
    if sessions_path is None:
        sessions_path = str(Path.home() / ".skillforge" / "sessions")

    # Load sessions from directory
    sessions = []
    sessions_dir = Path(sessions_path)
    if sessions_dir.exists():
        for f in sessions_dir.glob("*.json"):
            sessions.append(json.loads(f.read_text()))

    engine = WorkflowEngine(skill_dir)
    results = engine.run(sessions)
    click.echo(f"Pipeline complete: {len(results)} skills generated")


@cli.group()
def review():
    """Quality gate operations."""
    pass


@review.command()
@click.argument("skill_file")
def validate(skill_file):
    """Validate skill file."""
    import yaml

    content = Path(skill_file).read_text()

    # Parse YAML frontmatter
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            metadata = yaml.safe_load(parts[1]) or {}
            body = parts[2].strip()
        else:
            click.echo("Validation failed: Invalid frontmatter")
            return
    else:
        click.echo("Validation failed: No frontmatter found")
        return

    skill = {"metadata": metadata, "body": body}
    validator = SkillValidator()
    errors = validator.validate(skill)

    if errors:
        click.echo(f"Validation failed:")
        for error in errors:
            click.echo(f"  - {error}")
    else:
        click.echo("Validation passed ✓")


@review.command()
@click.argument("skill_file")
def evaluate(skill_file):
    """Evaluate a skill file."""
    import yaml
    from skillforge.review.evaluate import SkillEvaluator
    from skillforge.review.adversarial import AdversarialReviewer
    from skillforge.review.categorize import SkillCategorizer

    content = Path(skill_file).read_text()

    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            metadata = yaml.safe_load(parts[1]) or {}
            body = parts[2].strip()
        else:
            click.echo("Failed to parse frontmatter")
            return
    else:
        click.echo("No frontmatter found")
        return

    skill = {"metadata": metadata, "body": body}

    evaluator = SkillEvaluator()
    scores = evaluator.evaluate(skill)
    click.echo(f"Overall score: {scores['overall']:.2f}")

    reviewer = AdversarialReviewer()
    review = reviewer.review(skill)
    click.echo(f"Review verdict: {review['verdict']}")

    categorizer = SkillCategorizer()
    category = categorizer.categorize(skill)
    click.echo(f"Category: {category}")


@cli.group()
def publish():
    """Publishing operations."""
    pass


@publish.command()
def status():
    """Show publish status."""
    click.echo("Publish status: Not yet implemented")


@publish.command()
@click.option("--message", "-m", default="Update skills", help="Commit message")
@click.argument("files", nargs=-1)
def commit(message, files):
    """Commit skill files to git."""
    from skillforge.publish.github import GitHubPublisher
    publisher = GitHubPublisher(Path.cwd())
    result = publisher.commit(list(files), message)
    if result["success"]:
        click.echo(f"Committed: {result['commit_hash'][:8]}")
    else:
        click.echo(f"Commit failed: {result.get('error', 'unknown error')}", err=True)


@publish.command()
@click.option("--branch", "-b", default="main", help="Branch to push to")
def push(branch):
    """Push commits to remote."""
    from skillforge.publish.github import GitHubPublisher
    publisher = GitHubPublisher(Path.cwd())
    result = publisher.push(branch)
    if result["success"]:
        click.echo(f"Pushed to {result['remote']}/{result['branch']}")
    else:
        click.echo(f"Push failed: {result.get('error', 'unknown error')}", err=True)


@publish.command()
@click.option("--title", "-t", required=True, help="PR title")
@click.option("--body", "-b", default="", help="PR description")
def pr(title, body):
    """Create a pull request."""
    from skillforge.publish.github import GitHubPublisher
    publisher = GitHubPublisher(Path.cwd())
    result = publisher.create_pr(title, body)
    if result["success"]:
        click.echo(f"PR created: {result['pr_url']}")
    else:
        click.echo(f"PR creation failed: {result.get('error', 'unknown error')}", err=True)


def main():
    """Entry point for CLI."""
    cli()


if __name__ == "__main__":
    main()
