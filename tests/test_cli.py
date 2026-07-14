from click.testing import CliRunner
from skillforge.cli import skillforge

def test_cli_help():
    runner = CliRunner()
    result = runner.invoke(skillforge, ["--help"])
    assert result.exit_code == 0

def test_cli_version():
    runner = CliRunner()
    result = runner.invoke(skillforge, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output
