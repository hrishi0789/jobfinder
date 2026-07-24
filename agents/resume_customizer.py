from crewai import Agent, LLM
from dotenv import load_dotenv
import os
from tools.openrouter_utils import choose_openrouter_model

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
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