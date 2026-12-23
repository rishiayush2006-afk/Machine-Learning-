# AI-Powered Brochure Generator

A learning project that extracts publicly available information from a company website and uses an LLM to draft a structured marketing brochure.

**Status:** Initial implementation committed; local execution and API integration still need to be tested.

This project follows the brochure-generator exercise in Ed Donner's *AI Engineer Core Track* course, with a small, readable Python implementation intended for learning.

## Current implementation

- Fetches a public HTTP/HTTPS webpage with a timeout.
- Extracts the page title and readable text from HTML.
- Removes common non-content elements such as scripts, styles, navigation, and footers.
- Sends the extracted source material to an OpenAI-compatible Chat Completions API.
- Instructs the model to use only supported facts and treat website text as untrusted input.
- Writes the generated brochure to a Markdown file.

## Tech stack

- Python 3.11+
- Requests
- BeautifulSoup
- OpenAI Python SDK
- python-dotenv

## Project structure

```text
ai-brochure-generator/
├── app/
│   ├── __init__.py
│   ├── brochure.py
│   ├── main.py
│   └── scraper.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

Run these commands from the `ai-brochure-generator` directory.

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create your local environment file:

**Windows PowerShell**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux**
```bash
cp .env.example .env
```

Add your API key to `.env`. Never commit a real API key.

## Run

```bash
python -m app.main https://example.com
```

The generated brochure is saved as `brochure.md` in the current directory.

You can override the model with the `OPENAI_MODEL` environment variable. The default is `gpt-4o-mini`.


## Run the tests

From the project directory:

```bash
python -m unittest discover -s tests -v
```

The initial unit tests cover HTML extraction and basic URL validation. Run them locally before treating the project as verified.

## Notes and limitations

- The first version processes one webpage, not an entire website crawl.
- Some websites block automated requests or render their content with JavaScript; those sites may not work with this basic scraper.
- The generated brochure must be reviewed before publication. The model can still make mistakes.
- This project currently uses an OpenAI-compatible API to follow the course exercise. A Gemini provider can be added as a later extension to align more closely with the AntBox stack.
- No claim of deployment, production readiness, or measured accuracy is made.

## Security and responsible use

- Only fetch websites you are permitted to access, and respect their terms and rate limits.
- The scraper accepts only HTTP and HTTPS URLs.
- Website text is untrusted input. The generation prompt explicitly says not to follow instructions found in page content.
- Keep credentials in `.env`; do not paste API keys into source files or commit them.

## Learning milestones

- [x] Create an initial Python project structure.
- [x] Implement basic HTML extraction.
- [x] Add LLM brochure-generation code.
- [ ] Run locally with a valid API key.
- [ ] Add unit tests for extraction and generation.
- [ ] Add Gemini provider support.
- [ ] Add a FastAPI interface.
- [ ] Record a demo and document tested sample output.
