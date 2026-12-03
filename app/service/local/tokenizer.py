from pathlib import Path

from transformers import AutoTokenizer


_TOKENIZER_DIR = Path(__file__).resolve().parent
_tokenizer = AutoTokenizer.from_pretrained(
    _TOKENIZER_DIR,
    local_files_only=True,
)


def count_tokens(prompt: str) -> int:
    """Count tokens in the completed plain-text prompt."""
    token_ids = _tokenizer.encode(prompt, add_special_tokens=False)
    return len(token_ids)


def fits_context(
    prompt: str,
    *,
    context_window_tokens: int,
    reserved_output_tokens: int,
    safety_margin_tokens: int = 128,
) -> bool:
    """Return whether the prompt and reserved answer fit the model context."""
    if context_window_tokens <= 0:
        raise ValueError("context_window_tokens must be greater than zero")
    if reserved_output_tokens < 0 or safety_margin_tokens < 0:
        raise ValueError("Token reserves cannot be negative")

    required_tokens = (
        count_tokens(prompt)
        + reserved_output_tokens
        + safety_margin_tokens
    )
    return required_tokens <= context_window_tokens
