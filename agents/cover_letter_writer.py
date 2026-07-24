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