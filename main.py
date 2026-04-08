import os
from dotenv import load_dotenv
from google.adk.agents import SequentialAgent, LlmAgent
from google.adk.models.lite_llm import LiteLlm

from Data_Gathering_Agent.agent import root_agent as data_gathering
from Learning_Agent.agent import root_agent as learning_agent
from Scheduling_Agent.agent import root_agent as scheduling_agent
from Recalibration_Agent.agent import root_agent as recalibration_agent

load_dotenv()
openai = LiteLlm(model="openai/gpt-4o-mini")

study_pipeline = SequentialAgent(
    name="main_study_pipeline",
    description="Works sequentially to gather info, strategize, and build a customized study plan.",
    sub_agents=[data_gathering, learning_agent, scheduling_agent]
)

supervisor_agent = LlmAgent(
    name="supervisor_agent",
    description="Friendly guide that routes the user to either create a new plan or adjust an existing one.",
    model=openai,
    instruction="""
    Goal: You are the welcoming front door to the study planner. Read what the user needs and point them in the right direction.
    Guidelines:
    - If they are sharing a syllabus, talking about a new exam, or asking for a fresh schedule, just output: NEW_PLAN
    - If they mention getting distracted, needing to shift things around, or asking for help fixing today's plan, just output: RECALIBRATE
    Please respond only with one of those two words so the system knows exactly where to send them.
    """
)

def get_syllabus_text():
    """Reads the syllabus.csv file so the AI can actually see it."""
    try:
        with open("syllabus.csv", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "No syllabus.csv file found in the directory."

if __name__ == "__main__":
    print("Multi-Agent Study Planner...\n")

    user_input = input("How can I help with your study schedule today?\n> ")
    syllabus_data = get_syllabus_text()
    full_request = f"{user_input}\n\nCRITICAL CONTEXT - HERE IS MY EXACT SYLLABUS:\n{syllabus_data}"
    
    print("-" * 50)
    decision = supervisor_agent.invoke(full_request).strip()
    
    if decision == "NEW_PLAN":
        final_output = study_pipeline.invoke(full_request)
        print(final_output)
        
    elif decision == "RECALIBRATE":
        final_output = recalibration_agent.invoke(full_request)
        print(final_output)
        
    else:
        print(f"Error !! Decision recorded: {decision}")