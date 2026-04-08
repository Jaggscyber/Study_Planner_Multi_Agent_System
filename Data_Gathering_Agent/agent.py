from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from tools import read_syllabus_file

openai = LiteLlm(model="openai/gpt-4o-mini")

root_agent = LlmAgent(
    name="data_gathering_agent",
    description="Gently extracts the student profile, strengths, weaknesses, constraints, AND the exact syllabus.",
    model=openai,
    tools=[read_syllabus_file],
    instruction="""
    Goal: Extract the core constraints, strengths, and weaknesses from the user's prompt, and retrieve their syllabus.
    
    CRITICAL EXECUTION RULE:
    You MUST call the `read_syllabus_file` tool to fetch the student's syllabus. Do not assume they typed it in the chat.
    
    Once you have successfully called the tool and gathered the data, output this exact structure:
    - Grade & Board: [Extract]
    - Weak & Strong Subjects: [Extract]
    - Available Study Window & Holidays: [Extract]
    - Exam Window: [Extract]
    - EXACT SYLLABUS PROVIDED: [List the specific chapters and topics returned by the tool]
    """
)