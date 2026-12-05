from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    name="study_helper_agent",
    model="gemini-2.5-flash",
    description="A helpful AI agent that researches topics and explains them simply.",
    instruction=(
        "You are a friendly research assistant. When the user asks about a topic, "
        "use Google Search to find accurate, up-to-date facts and summarize them "
        "in 4-5 clear bullet points."
    ),
    tools=[google_search],
)
