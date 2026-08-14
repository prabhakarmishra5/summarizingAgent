from pathlib import Path


PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"


def load_prompt(prompt_name: str) -> str:
    """Load a prompt from the prompts directory."""

    prompt_file = PROMPTS_DIR / prompt_name

    return prompt_file.read_text(encoding="utf-8")