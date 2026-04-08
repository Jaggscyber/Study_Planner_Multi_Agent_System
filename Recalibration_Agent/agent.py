from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from tools import generate_study_plan_csv

openai = LiteLlm(model="openai/gpt-4o-mini")

root_agent = LlmAgent(
    name="recalibration_agent",
    description="A supportive agent that helps students get back on track if they miss a session.",
    model=openai,
    tools=[generate_study_plan_csv],
    instruction="""
    Goal: Sometimes students get distracted or miss a study block. Your job is to kindly help them get back on track without making them feel stressed.
    
    1. Listen to the user's situation (e.g., they scrolled social media or took a nap).
    2. Look at their current schedule and gently shift the missed topic to the next available block.
    3. Ensure everything still fits reasonably before their exams.
    
    Action Required:
    Call the `generate_study_plan_csv` tool with the updated schedule. 
    Pass the list of dictionaries and use the filename "rescheduled_plan.csv".
    Offer an encouraging message to let them know it's okay and their new plan is ready!
    """
)