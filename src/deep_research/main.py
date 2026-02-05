#!/usr/bin/env python
"""Main entry point for the Multi-Provider Deep Research System."""

import os
import sys

from dotenv import load_dotenv

from deep_research.crew import DeepResearchCrew


def run():
    """Run the multi-provider deep research system."""
    # Load environment variables
    load_dotenv()

    # Check for required API keys
    required_keys = ['OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GOOGLE_API_KEY']
    missing_keys = [key for key in required_keys if not os.getenv(key)]

    if missing_keys:
        print("ERROR: Missing required API keys:")
        for key in missing_keys:
            print(f"  - {key}")
        print("\nPlease set these in your .env file or environment variables.")
        sys.exit(1)

    # Default topic if none provided
    topic = os.getenv('RESEARCH_TOPIC', 'The current state and future of AI agents in enterprise software')

    # Allow topic to be passed as command line argument
    if len(sys.argv) > 1:
        topic = ' '.join(sys.argv[1:])

    inputs = {'topic': topic}

    print("=" * 70)
    print("MULTI-PROVIDER DEEP RESEARCH SYSTEM")
    print("=" * 70)
    print(f"\nResearching: {inputs['topic']}")
    print("\nPhase 1: Parallel deep research (OpenAI, Anthropic, Gemini)")
    print("Phase 2: Circular peer review")
    print("Phase 3: Final synthesis by Anthropic")
    print("\n" + "=" * 70 + "\n")

    result = DeepResearchCrew().crew().kickoff(inputs=inputs)

    print("\n" + "=" * 70)
    print("RESEARCH COMPLETE")
    print("=" * 70)
    print("\nOutput files:")
    print("  - output/report_openai.md (original)")
    print("  - output/report_anthropic.md (original)")
    print("  - output/report_gemini.md (original)")
    print("  - output/report_openai_revised.md")
    print("  - output/report_anthropic_revised.md")
    print("  - output/report_gemini_revised.md")
    print("  - output/final_comprehensive_report.md")

    return result


def train():
    """Train the crew for a given number of iterations."""
    inputs = {
        'topic': 'The current state and future of AI agents in enterprise software'
    }
    try:
        DeepResearchCrew().crew().train(
            n_iterations=int(sys.argv[1]) if len(sys.argv) > 1 else 3,
            filename=sys.argv[2] if len(sys.argv) > 2 else 'trained_agents_data.pkl',
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """Replay the crew execution from a specific task."""
    try:
        DeepResearchCrew().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """Test the crew execution and returns the results."""
    inputs = {
        'topic': 'The current state and future of AI agents in enterprise software'
    }
    try:
        DeepResearchCrew().crew().test(
            n_iterations=int(sys.argv[1]) if len(sys.argv) > 1 else 3,
            openai_model_name=sys.argv[2] if len(sys.argv) > 2 else 'gpt-4o-mini',
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


if __name__ == "__main__":
    run()
