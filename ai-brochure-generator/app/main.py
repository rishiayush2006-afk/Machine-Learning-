"""Command-line entry point for the brochure generator."""

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from app.brochure import generate_brochure
from app.scraper import fetch_website


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a Markdown brochure from a company webpage."
    )
    parser.add_argument("url", help="Public company website URL to analyse")
    parser.add_argument(
        "--output",
        default="brochure.md",
        help="Output Markdown file (default: brochure.md)",
    )
    return parser.parse_args()


def create_llm_client() -> tuple[OpenAI, str]:
    """Create an OpenAI-compatible client for Ollama or OpenAI."""
    provider = os.getenv("LLM_PROVIDER", "ollama").strip().lower()

    if provider == "ollama":
        base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
        model = os.getenv("OLLAMA_MODEL", "qwen3:4b")

        # Ollama requires a non-empty key in the OpenAI SDK, but ignores its value.
        client = OpenAI(base_url=base_url, api_key="ollama")
        return client, model

    if provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "LLM_PROVIDER is 'openai' but OPENAI_API_KEY is missing."
            )

        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        return OpenAI(api_key=api_key), model

    raise ValueError(
        f"Unsupported LLM_PROVIDER '{provider}'. Choose 'ollama' or 'openai'."
    )


def main() -> int:
    load_dotenv()
    args = parse_args()

    try:
        client, model = create_llm_client()

        print(f"Fetching website: {args.url}")
        website = fetch_website(args.url)

        print(f"Extracted content from: {website.title}")
        print(f"Generating brochure with model: {model}")

        brochure = generate_brochure(client, website, model)

        output_path = Path(args.output)
        output_path.write_text(brochure + "\n", encoding="utf-8")
        print(f"Brochure saved to: {output_path.resolve()}")
        return 0

    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
