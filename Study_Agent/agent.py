from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.models.lite_llm import LiteLlm

openai = LiteLlm(model="openai/gpt-4o-mini")

from Data_Gathering_Agent.agent import root_agent as data_gatherer
from Learning_Agent.agent import root_agent as learning_agent
from Scheduling_Agent.agent import root_agent as scheduling_agent
from Recalibration_Agent.agent import root_agent as recalibration_agent

new_plan_pipeline = SequentialAgent(
    name="new_plan_pipeline",
    description="Call this agent ONLY when the user asks to create a BRAND NEW study plan, schedule, or timetable from scratch. It will gather data, strategize, and schedule.",
    sub_agents=[data_gatherer, learning_agent, scheduling_agent]
)

root_agent = LlmAgent(
    name="study_manager_agent",
    description="The main orchestrator that routes user requests.",
    model=openai,
    instruction="""
    Rules:
    1. NEVER answer the question or create a study plan yourself. Always delegate to exactly one sub-agent.
    2. If the user wants to create a new study plan from scratch, immediately call the `new_plan_pipeline` agent.
    3. If the user got distracted, missed a session, or needs to fix their current schedule, immediately call the `recalibration_agent`.
    4. If you are unsure what they need, ask a short clarifying question instead of guessing.
    5. After a sub-agent responds, send that response back as-is to the user, without adding extra content.
    """,
    sub_agents=[new_plan_pipeline, recalibration_agent]
)