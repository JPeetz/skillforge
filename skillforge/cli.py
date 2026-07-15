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


@cli.group()
def publish():
    """Publishing operations."""
    pass


@publish.command()
def status():
    """Show publish status."""
    click.echo("Publish status: Not yet implemented")


def main():
    """Entry point for CLI."""
    cli()


if __name__ == "__main__":
    main()
