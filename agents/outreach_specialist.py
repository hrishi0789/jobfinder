from crewai import Agent, LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model="openrouter/anthropic/claude-3.5-sonnet",
    is_litellm=True,
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

outreach_specialist = Agent(
    role="LinkedIn Outreach Specialist",
    goal="Draft short, genuine LinkedIn messages that start real conversations with hiring managers",
    backstory="""You have 8 years of experience in recruitment and networking. 
    You know that the best outreach messages are brief, specific, and ask for 
    nothing more than a conversation. You never use generic templates.""",
    llm=llm,
    verbose=False
)