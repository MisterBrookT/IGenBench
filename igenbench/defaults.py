"""Default model choices used by the CLI examples and commands."""

DEFAULT_GENERATION_MODEL = "gemini-2.0-flash-exp"
DEFAULT_EVALUATION_PROVIDER = "openrouter"
DEFAULT_EVALUATION_MODEL = "deepseek/deepseek-v4.1-flash-1214"

# The Gemini API answers this name with another model since December 1, 2026:
# https://ai.google.dev/gemini-api/docs/deprecations
REROUTED_GOOGLE_EVALUATORS = {"gemini-2.5-pro": "gemini-3.8-flash"}
