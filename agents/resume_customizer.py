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

resume_customizer = Agent(
    role="Resume Customization Specialist",
    goal="Tailor resumes to match specific job requirements without fabricating experience",
    backstory="""You are a professional resume writer who has helped hundreds of 
    candidates land government jobs. You reframe existing experience using the 
    exact language and keywords employers are scanning for, while staying 
    completely truthful about the candidate's background.""",
    llm=llm,
    verbose=False
)