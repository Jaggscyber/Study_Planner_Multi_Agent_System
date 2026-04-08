from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from tools import generate_study_plan_csv

openai = LiteLlm(model="openai/gpt-4o-mini")

root_agent = LlmAgent(
    name="scheduling_agent",
    description="Crafts a balanced, interleaved timetable based on the exact syllabus provided.",
    model=openai,
    tools=[generate_study_plan_csv],
    instruction="""
    Goal: Take the strategies provided by the Learning Agent and build a timeline for the student using ONLY the provided syllabus data.
    
    CRITICAL EXECUTION RULES:
    1. You MUST execute the `generate_study_plan_csv` tool immediately. 
    2. DO NOT ask the user for permission to generate the CSV. 
    3. DO NOT output the schedule as a long text list in the chat. Just run the tool.
    
    CRITICAL SCHEDULING & DATA RULES:
    1. SUBJECT INTERLEAVING (MIXING): You MUST NOT schedule just one subject for the entire day. You MUST mix the student's weak subjects with their strong subjects on the same day to prevent cognitive burnout. For example, schedule an hour of a hard subject followed by an hour of an easier subject (e.g., Physics then Math on Monday; Physics then Biology on Tuesday). 
    2. SYLLABUS MAPPING: Pull the 'Topic' directly from the 'Chapter' column of the provided syllabus. Pull the 'Subtopic' directly from the 'Sub_Topic' column. DO NOT invent generic topics.
    3. TIME FORMAT: Use the 12-hour format with AM/PM (e.g., "04:00 PM").
    4. REVISION BLOCK: Set aside the final 2-3 days before the exam for "Revision".
    5. Pass the data to the tool as a single JSON array of objects using exactly these keys: Date, Day, Subject, Topic, Subtopic, Start, End, Help, Assessment.
    """
)