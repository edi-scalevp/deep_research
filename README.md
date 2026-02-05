# Multi-Provider Deep Research System

A multi-agent research system using CrewAI where three AI providers (OpenAI, Anthropic, Gemini) independently research a topic, cross-review each other's work, and synthesize the findings into a comprehensive report.

## Architecture

```
Phase 1: Parallel Deep Research
  OpenAI o1 → Report A
  Anthropic Claude Opus 4.5 → Report B
  Google Gemini 2.5 Pro → Report C

Phase 2: Circular Peer Review
  OpenAI reviews Anthropic → Revised Report B
  Anthropic reviews Gemini → Revised Report C
  Gemini reviews OpenAI → Revised Report A

Phase 3: Final Synthesis
  Anthropic Claude Opus 4.5 → Final Comprehensive Report
```

## Setup

1. Create a virtual environment:
```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:
```bash
pip install crewai 'crewai[tools]'
```

3. Copy `.env.example` to `.env` and add your API keys:
```bash
cp .env.example .env
# Edit .env with your API keys
```

Required API keys:
- `OPENAI_API_KEY` - For OpenAI o1
- `ANTHROPIC_API_KEY` - For Claude Opus 4.5
- `GOOGLE_API_KEY` - For Gemini 2.5 Pro

## Usage

Run with default topic:
```bash
cd src/deep_research
python main.py
```

Run with custom topic:
```bash
python main.py "The future of quantum computing"
```

Or set the topic via environment variable:
```bash
RESEARCH_TOPIC="Your topic here" python main.py
```

## Output Files

After running, you'll find these files in the `output/` directory:

- `report_openai.md` - Original OpenAI research
- `report_anthropic.md` - Original Anthropic research
- `report_gemini.md` - Original Gemini research
- `report_openai_revised.md` - OpenAI report reviewed by Gemini
- `report_anthropic_revised.md` - Anthropic report reviewed by OpenAI
- `report_gemini_revised.md` - Gemini report reviewed by Anthropic
- `final_comprehensive_report.md` - Final synthesized report

## Project Structure

```
deep_research/
├── .env                              # API keys (create from .env.example)
├── .env.example                      # API keys template
├── .gitignore
├── pyproject.toml
├── README.md
├── src/
│   └── deep_research/
│       ├── __init__.py
│       ├── config/
│       │   ├── __init__.py
│       │   ├── agents.yaml           # 7 agents defined
│       │   └── tasks.yaml            # 7 tasks defined
│       ├── crew.py                   # Crew assembly
│       └── main.py                   # Entry point
└── output/                           # Generated reports
```

## Models Used

| Phase | Agent | Provider | Model |
|-------|-------|----------|-------|
| 1 | OpenAI Researcher | OpenAI | o1 |
| 1 | Anthropic Researcher | Anthropic | claude-opus-4-5-20250514 |
| 1 | Gemini Researcher | Google | gemini-2.5-pro |
| 2 | OpenAI Reviewer | OpenAI | o1 |
| 2 | Anthropic Reviewer | Anthropic | claude-opus-4-5-20250514 |
| 2 | Gemini Reviewer | Google | gemini-2.5-pro |
| 3 | Final Synthesizer | Anthropic | claude-opus-4-5-20250514 |
