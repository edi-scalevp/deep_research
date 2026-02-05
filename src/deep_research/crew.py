from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class DeepResearchCrew:
    """Multi-Provider Deep Research System"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # ═══════════════════════════════════════════════════════════
    # PHASE 1: Deep Research Agents
    # ═══════════════════════════════════════════════════════════

    @agent
    def openai_researcher(self) -> Agent:
        return Agent(config=self.agents_config['openai_researcher'])

    @agent
    def anthropic_researcher(self) -> Agent:
        return Agent(config=self.agents_config['anthropic_researcher'])

    @agent
    def gemini_researcher(self) -> Agent:
        return Agent(config=self.agents_config['gemini_researcher'])

    # ═══════════════════════════════════════════════════════════
    # PHASE 2: Reviewer Agents
    # ═══════════════════════════════════════════════════════════

    @agent
    def openai_reviewer(self) -> Agent:
        return Agent(config=self.agents_config['openai_reviewer'])

    @agent
    def anthropic_reviewer(self) -> Agent:
        return Agent(config=self.agents_config['anthropic_reviewer'])

    @agent
    def gemini_reviewer(self) -> Agent:
        return Agent(config=self.agents_config['gemini_reviewer'])

    # ═══════════════════════════════════════════════════════════
    # PHASE 3: Synthesizer Agent
    # ═══════════════════════════════════════════════════════════

    @agent
    def final_synthesizer(self) -> Agent:
        return Agent(config=self.agents_config['final_synthesizer'])

    # ═══════════════════════════════════════════════════════════
    # PHASE 1 Tasks: Parallel Research
    # ═══════════════════════════════════════════════════════════

    @task
    def openai_research(self) -> Task:
        return Task(config=self.tasks_config['openai_research'])

    @task
    def anthropic_research(self) -> Task:
        return Task(config=self.tasks_config['anthropic_research'])

    @task
    def gemini_research(self) -> Task:
        return Task(config=self.tasks_config['gemini_research'])

    # ═══════════════════════════════════════════════════════════
    # PHASE 2 Tasks: Cross-Review
    # ═══════════════════════════════════════════════════════════

    @task
    def openai_reviews_anthropic(self) -> Task:
        return Task(config=self.tasks_config['openai_reviews_anthropic'])

    @task
    def anthropic_reviews_gemini(self) -> Task:
        return Task(config=self.tasks_config['anthropic_reviews_gemini'])

    @task
    def gemini_reviews_openai(self) -> Task:
        return Task(config=self.tasks_config['gemini_reviews_openai'])

    # ═══════════════════════════════════════════════════════════
    # PHASE 3 Task: Final Synthesis
    # ═══════════════════════════════════════════════════════════

    @task
    def synthesize_reports(self) -> Task:
        return Task(config=self.tasks_config['synthesize_reports'])

    # ═══════════════════════════════════════════════════════════
    # Crew Assembly
    # ═══════════════════════════════════════════════════════════

    @crew
    def crew(self) -> Crew:
        """
        Execution order (sequential with async Phase 1):
        1. openai_research      (parallel with 2,3 via async_execution)
        2. anthropic_research   (parallel with 1,3 via async_execution)
        3. gemini_research      (parallel with 1,2 via async_execution)
        4. openai_reviews_anthropic    (after 2 completes)
        5. anthropic_reviews_gemini    (after 3 completes)
        6. gemini_reviews_openai       (after 1 completes)
        7. synthesize_reports          (after 4,5,6 complete)
        """
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
