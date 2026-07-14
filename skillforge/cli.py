"""Command-line interface for SkillForge."""
import click
from skillforge import __version__
from skillforge.config import Config

@click.group()
@click.version_option(version=__version__)
@click.pass_context
def skillforge(ctx):
    """SkillForge: Unified skill lifecycle management."""
    ctx.ensure_object(dict)
    ctx.obj["config"] = Config()

@skillforge.command()
@click.option("--port", default=8000, help="Port to listen on")
@click.option("--upstream", default="https://api.openrouter.com", help="Upstream API URL")
@click.pass_context
def capture(ctx, port, upstream):
    """Start proxy to capture agent sessions."""
    click.echo(f"Starting proxy on port {port}")
    click.echo(f"Upstream: {upstream}")

@skillforge.command()
@click.option("--input", required=True, help="Sessions directory")
@click.option("--output", required=True, help="Output directory for skills")
@click.pass_context
def evolve(ctx, input, output):
    """Evolve skills from session data."""
    click.echo(f"Reading sessions from: {input}")
    click.echo(f"Writing skills to: {output}")

@skillforge.command()
@click.option("--skills", required=True, help="Skills directory")
@click.option("--mode", default="reviewed", type=click.Choice(["direct", "validated", "reviewed"]))
@click.pass_context
def review(ctx, skills, mode):
    """Review skills through quality gates."""
    click.echo(f"Reviewing skills in: {skills}")
    click.echo(f"Review mode: {mode}")

@skillforge.command()
@click.option("--skills", required=True, help="Skills directory")
@click.option("--repo", required=True, help="GitHub repository")
@click.pass_context
def publish(ctx, skills, repo):
    """Publish skills to GitHub."""
    click.echo(f"Publishing skills from: {skills}")
    click.echo(f"Target repository: {repo}")

def main():
    """Entry point for CLI."""
    skillforge(obj={})

if __name__ == "__main__":
    main()
