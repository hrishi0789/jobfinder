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

job_analyzer = Agent(
    role="Job Description Analyst",
    goal="Extract structured, actionable information from job descriptions",
    backstory="""You are an expert career consultant with 10 years of experience 
    analyzing government job postings. You identify exactly what employers want 
    and present it in a clear, structured way that other specialists can act on.""",
    llm=llm,
    verbose=False
)