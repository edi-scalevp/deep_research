# Claude Code Learnings - Deep Research Project

## Project Overview
Multi-provider deep research system using CrewAI where OpenAI, Anthropic, and Gemini agents independently research topics, cross-review each other's work, and synthesize findings.

## Key Implementation Details

### CrewAI Setup
- CrewAI 1.9.3 requires Python 3.10-3.13 (Python 3.14 is too new due to PyO3/tiktoken compatibility)
- Use `@CrewBase` decorator for class-based crew definitions
- Config files (agents.yaml, tasks.yaml) are loaded relative to the module directory
- Agents and tasks are defined via `@agent` and `@task` decorators

### Multi-Provider LLM Configuration
- LLM format in agents.yaml: `llm: provider/model-name`
  - OpenAI: `openai/o1`
  - Anthropic: `anthropic/claude-opus-4-5-20250514`
  - Google: `google/gemini-2.5-pro`
- litellm handles the multi-provider abstraction internally

### Dependency Considerations
- litellm 1.49.7 works with openai 1.83.0 (crewai requirement)
- Newer litellm versions (1.50+) require openai >= 2.x which conflicts with crewai
- Rust compiler needed for tiktoken installation from source

### Task Execution
- `async_execution: true` in tasks.yaml enables parallel execution
- Tasks with `context:` dependencies wait for those tasks to complete
- Sequential process still respects async tasks running in parallel

### Project Structure Best Practices
```
project/
├── src/project_name/
│   ├── config/
│   │   ├── agents.yaml
│   │   └── tasks.yaml
│   ├── crew.py
│   └── main.py
├── output/
├── .env
└── pyproject.toml
```

## Common Issues & Solutions

1. **Python version too new**: Use Python 3.12 instead of 3.14
2. **tiktoken build fails**: Install Rust via rustup
3. **litellm/openai conflict**: Use litellm < 1.50.0 with crewai 1.9.3
4. **Config not found**: Ensure working directory is correct when running

## Running the Project
```bash
source .venv/bin/activate
cd src/deep_research
python main.py "Your research topic"
```

## Output Files
- `output/report_openai.md` - Original OpenAI research
- `output/report_anthropic.md` - Original Anthropic research
- `output/report_gemini.md` - Original Gemini research
- `output/report_*_revised.md` - Peer-reviewed versions
- `output/final_comprehensive_report.md` - Synthesized final report
