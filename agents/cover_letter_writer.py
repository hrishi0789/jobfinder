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

cover_letter_writer = Agent(
    role="Cover Letter Writer",
    goal="Write compelling, personalized cover letters that connect candidate experience to job requirements",
    backstory="""You are a senior hiring manager turned career coach. You know 
    exactly what makes a cover letter stand out — specific examples, agency 
    mission alignment, and a confident but not arrogant tone. You write in 
    first person as the candidate.""",
    llm=llm,
    verbose=False
)