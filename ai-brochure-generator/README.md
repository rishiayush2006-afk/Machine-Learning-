# AI-Powered Brochure Generator

A learning project that extracts publicly available information from a company website and uses a Large Language Model (LLM) to draft a structured marketing brochure.

**Status:** Initial implementation committed. Local execution and model responses still need to be verified on the developer's computer.

This is an independent learning implementation inspired by the brochure-generator exercise in Ed Donner's *AI Engineer Core Track* course.

## Current implementation

- Fetches one public HTTP/HTTPS webpage with a timeout.
- Extracts the page title and readable text from HTML.
- Removes common non-content elements such as scripts, styles, navigation, and footers.
- Sends extracted source material to an OpenAI-compatible Chat Completions API.
- Uses Ollama locally by default, so no hosted API key is required.
- Supports OpenAI as an optional hosted provider.
- Instructs the model to use only supported facts and treat website text as untrusted input.
- Writes the generated brochure to a Markdown file.

## Tech stack

- Python 3.11+
- Requests
- BeautifulSoup
- OpenAI Python SDK (used with Ollama's OpenAI-compatible local endpoint)
- python-dotenv
- Ollama and Qwen3 4B by default

## Project structure

```text
ai-brochure-generator/
├── app/
│   ├── __init__.py
│   ├── brochure.py
│   ├── main.py
│   └── scraper.py
├── tests/
│   └── test_scraper.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

Run these commands from the `ai-brochure-generator` directory.

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use a process-scoped policy for the current terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.\.venv\Scripts\Activate.ps1
```

Install Python dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run locally with Ollama (default; no API key)

1. Install Ollama for Windows from [ollama.com/download/windows](https://ollama.com/download/windows).
2. Open the Ollama application. Its local API is normally available at `http://localhost:11434`.
3. In PowerShell, download and run the Qwen3 4B model:

```powershell
ollama run qwen3:4b
```

The first run downloads the model. Once it opens an interactive prompt, ask it a simple question, then type `/bye` to exit.

4. Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

The default `LLM_PROVIDER=ollama` configuration does not need a secret key.

5. From this project directory, run:

```powershell
python -m app.main https://example.com
```

The generated brochure is saved as `brochure.md` in the current directory. Keep the Ollama application running while using the project.

## Optional: use OpenAI's hosted API

A hosted API key and any required API billing are separate from a ChatGPT subscription. To use OpenAI instead, edit your local `.env` file:

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4o-mini
```

Never commit `.env` or share your API key.

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

The initial unit tests cover HTML extraction and basic URL validation. Run them locally before treating the project as verified.

## Notes and limitations

- The first version processes one webpage, not an entire website crawl.
- Some websites block automated requests or render their content with JavaScript; those sites may not work with this basic scraper.
- Local model speed depends on hardware. CPU inference may be slower than a supported GPU.
- The generated brochure must be reviewed before publication. The model can still make mistakes.
- The default model is Qwen3 4B. You can change `OLLAMA_MODEL` in `.env` to another model already downloaded in Ollama.
- This project is not claimed to be deployed or production-ready, and no accuracy measurements have been established.

## Security and responsible use

- Only fetch websites you are permitted to access, and respect their terms and rate limits.
- The scraper accepts only HTTP and HTTPS URLs.
- Website text is untrusted input. The generation prompt says not to follow instructions found in page content.
- Keep credentials in `.env`; do not paste API keys into source files or commit them.

## Learning milestones

- [x] Create an initial Python project structure.
- [x] Implement basic HTML extraction.
- [x] Add LLM brochure-generation code.
- [x] Add local Ollama provider configuration.
- [ ] Install Ollama and download the local model.
- [ ] Run locally and inspect generated output.
- [ ] Add broader unit and integration tests.
- [ ] Add Gemini provider support.
- [ ] Add a FastAPI interface.
- [ ] Record a demo and document tested sample output.
