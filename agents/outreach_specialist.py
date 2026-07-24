from crewai import Agent, LLM
from dotenv import load_dotenv
import os

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
from tools.openrouter_utils import choose_openrouter_model

selected_model = choose_openrouter_model(OPENROUTER_API_KEY)
if selected_model is None:
    selected_model = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")

if not selected_model.startswith("openrouter/"):
    model_id = f"openrouter/{selected_model}"
else:
    model_id = selected_model

llm = LLM(
    model=model_id,
    api_key=OPENROUTER_API_KEY,
    max_tokens=3000,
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