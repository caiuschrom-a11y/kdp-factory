"""KDP book content generators.

Three formats:
  1. JOURNAL    — lined pages with prompt-of-the-day
  2. PROMPT     — themed prompt collection (writing, gratitude, sketching)
  3. ESL        — ESL workbook with vocab + drills

Output is plain text + PDF rendered via reportlab. Operator handles cover
design (Canva / Midjourney) and KDP upload.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

DEFAULT_BASE_URL = "http://localhost:11434/v1"
DEFAULT_MODEL = "qwen3-30b"


@dataclass
class BookSpec:
    title: str
    subtitle: str
    pen_name: str
    book_type: str          # JOURNAL | PROMPT | ESL
    pages: int
    theme: str              # e.g. "gratitude", "B1 English vocabulary"
    target_audience: str


@retry(stop=stop_after_attempt(2), wait=wait_exponential(min=1, max=4))
def generate_prompts(*, theme: str, count: int, audience: str, client: OpenAI | None = None) -> list[str]:
    """Generate `count` prompts on `theme` for `audience`."""
    c = client or OpenAI(base_url=DEFAULT_BASE_URL, api_key="lm-studio")
    resp = c.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[
            {"role": "system", "content":
             "You write evergreen book prompts. Output JSON: {\"prompts\": [\"...\", ...]}"
             " Each prompt is 1-2 sentences. No numbering. No formatting markers. No duplicates."},
            {"role": "user", "content":
             f"Theme: {theme}\nAudience: {audience}\nGenerate {count} prompts."},
        ],
        max_tokens=4096, temperature=0.7,
        response_format={"type": "json_object"},
    )
    text = (resp.choices[0].message.content or "").strip()
    if text.startswith("```"):
        text = text.strip("`").lstrip("json").strip()
    data = json.loads(text)
    prompts = list(data.get("prompts", []))[:count]
    if len(prompts) < count:
        # Pad if model returned fewer
        prompts.extend([f"Reflect on {theme}." for _ in range(count - len(prompts))])
    return prompts
