"""The retired paper evaluator is flagged on the provider that reroutes it."""

import pytest

from igenbench.workflow import workflow_config
from igenbench.workflow.workflow_config import EvalWorkflowConfig


@pytest.fixture
def warnings(monkeypatch):
    monkeypatch.setattr(workflow_config, "LLMClient", lambda provider: object())
    messages = []
    monkeypatch.setattr(workflow_config.logger, "warning", messages.append)
    return messages


def _validate(provider, model):
    EvalWorkflowConfig(provider=provider, model=model, output_dir="out").validate()


@pytest.mark.parametrize("provider", ["google", "Google"])
def test_warns_when_google_reroutes_the_paper_evaluator(warnings, provider):
    _validate(provider, "gemini-2.5-pro")

    assert len(warnings) == 1
    assert "gemini-3.8-flash" in warnings[0]


@pytest.mark.parametrize(
    ("provider", "model"),
    [
        ("google", "gemini-3.8-flash"),
        ("openrouter", "google/gemini-2.5-pro-preview"),
    ],
)
def test_silent_for_other_evaluators(warnings, provider, model):
    _validate(provider, model)

    assert warnings == []
