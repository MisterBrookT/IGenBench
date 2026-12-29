"""Regression tests for documented CLI defaults."""

import pytest
from typer.testing import CliRunner

from igenbench.cli.main import app
from igenbench.defaults import DEFAULT_EVALUATION_MODEL

runner = CliRunner()


def test_eval_help_shows_default_evaluation_model():
    result = runner.invoke(app, ["eval", "--help"])

    assert result.exit_code == 0
    assert DEFAULT_EVALUATION_MODEL in result.output


def test_batch_eval_help_shows_default_evaluation_model():
    result = runner.invoke(app, ["batch-eval", "--help"])

    assert result.exit_code == 0
    assert DEFAULT_EVALUATION_MODEL in result.output


@pytest.mark.parametrize(
    ("command", "module", "path_option"),
    [
        ("eval", "eval_cli", "--info-path"),
        ("batch-eval", "batch_cli", "--data-dir"),
    ],
)
def test_evaluation_uses_default_provider_and_model(
    monkeypatch, tmp_path, command, module, path_option
):
    used = []

    def workflow(provider, model, *args, **kwargs):
        used.append((provider, model))
        raise ValueError("stop before any call")

    monkeypatch.setattr(f"igenbench.cli.{module}.EvalWorkflow", workflow)
    (tmp_path / "1.json").write_text("{}")

    runner.invoke(app, [command, path_option, str(tmp_path), "--gen-model", "m"])

    assert used == [("openrouter", "deepseek/deepseek-v4.1-flash-1214")]
