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


def main() -> int:
    load_dotenv()
    args = parse_args()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY is missing. Add it to your .env file.")
        return 1

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    try:
        print(f"Fetching website: {args.url}")
        website = fetch_website(args.url)

        print(f"Extracted content from: {website.title}")
        client = OpenAI(api_key=api_key)

        print(f"Generating brochure with model: {model}")
        brochure = generate_brochure(client, website, model)

        output_path = Path(args.output)
        output_path.write_text(brochure + "\n", encoding="utf-8")
        print(f"Brochure saved to: {output_path.resolve()}")
        return 0

    except (ValueError, RuntimeError, OSError, Exception) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
