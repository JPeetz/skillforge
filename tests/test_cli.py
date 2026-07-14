from click.testing import CliRunner
from skillforge.cli import cli

def test_cli_help():
    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0

def test_cli_version():
    runner = CliRunner()
    result = runner.invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output

def test_config_group():
    runner = CliRunner()
    result = runner.invoke(cli, ["config", "--help"])
    assert result.exit_code == 0
    assert "init" in result.output

def test_capture_group():
    runner = CliRunner()
    result = runner.invoke(cli, ["capture", "--help"])
    assert result.exit_code == 0
    assert "session" in result.output

def test_evolve_group():
    runner = CliRunner()
    result = runner.invoke(cli, ["evolve", "--help"])
    assert result.exit_code == 0
    assert "list-skills" in result.output

def test_review_group():
    runner = CliRunner()
    result = runner.invoke(cli, ["review", "--help"])
    assert result.exit_code == 0
    assert "validate" in result.output

def test_publish_group():
    runner = CliRunner()
    result = runner.invoke(cli, ["publish", "--help"])
    assert result.exit_code == 0
    assert "status" in result.output
