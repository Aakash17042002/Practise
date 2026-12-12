from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerpApiGoogleSearchTool

from dotenv import load_dotenv
load_dotenv(override=True)


@CrewBase
class BlogCrew():
    """Blog writing crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['research_agent'],  # type: ignore[index]
            tools=[SerpApiGoogleSearchTool()],
            verbose=True
        )

    @agent
    def writer(self) -> Agent:
        return Agent(
            config=self.agents_config['writer_agent'],  # type: ignore[index]
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'],  # type: ignore[index]
            agent=self.researcher()
        )

    @task
    def blog_task(self) -> Task:
        return Task(
            config=self.tasks_config['blog_task'],  # type: ignore[index]
            agent=self.writer(),
            context=[self.research_task()]
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[self.researcher(), self.writer()],
            tasks=[self.research_task(), self.blog_task()],
            process=Process.sequential,
            verbose=True
        )


if __name__ == "__main__":
    blog_crew = BlogCrew()
    result = blog_crew.crew().kickoff(inputs={"topic": "The future of electrical vehicles"})
    print(result)