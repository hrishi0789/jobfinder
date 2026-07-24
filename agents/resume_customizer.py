from crewai import Agent, LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model="aerolink/claude-opus-4-7",
    is_litellm=True,
    provider="aerolink",
    custom_llm_provider="aerolink",
    api_key=os.getenv("AEROLINK_API_KEY"),
    base_url="https://capi.aerolink.lat/",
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