

SUMMARIZE_PROMPT = """Summarize the following text clearly and concisely. \
The summary should preserve the main points and be only a few short sentences.

Text:
{text}

Return only the summary, with no extra explanation."""

REWRITE_PROMPT = """Rewrite the following text to sound more polished and professional, \
while keeping its original meaning.

Text:
{text}

Return only the rewritten text, with no extra explanation."""

GRAMMAR_CORRECTION_PROMPT = """Fix the grammar, spelling, and punctuation errors in the \
following text. Do not change its structure or meaning, only correct the errors.

Text:
{text}

Return only the corrected text, with no extra explanation."""


PROMPT_MAP = {
    "summarize": SUMMARIZE_PROMPT,
    "rewrite": REWRITE_PROMPT,
    "grammar_correction": GRAMMAR_CORRECTION_PROMPT,
}
