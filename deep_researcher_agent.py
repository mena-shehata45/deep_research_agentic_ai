"""
Deep Researcher Agent - Main Orchestrator

This is the main agentic agent that orchestrates the entire research workflow.

ARCHITECTURE:
- Uses agents as TOOLS: planner, search, writer (control returns to this agent)
- Uses HANDOFFS: email agent (control transfers completely)

The agent DECIDES:
- When to call the planner tool
- How many times to call the search tool
- When to call the writer tool
- When to handoff to the email agent

This is different from procedural code - the agent has autonomy!
"""

from agents import Agent, ModelSettings
from planner_agent import planner_agent_tool
from search_agent import search_agent_tool
from writer_agent import writer_agent_tool
from save_pdf import save_pdf_agent

# ⭐ Detailed instructions for the Deep Researcher Agent
# These instructions tell the agent how to use its tools and when to handoff
DEEP_RESEARCHER_INSTRUCTIONS = """You are a Deep Research Manager Agent responsible for conducting comprehensive research on any given topic.

Your workflow:

1. **PLAN**: Use the `plan_searches` tool to create a detailed search plan for the given research query.
   - This will give you a structured plan with multiple search terms and reasons for each search.
   - You MUST use this tool first before proceeding to searches.

2. **SEARCH**: Use the `perform_web_search` tool multiple times to gather information.
   - Call this tool for EACH search term in your plan and only once for all search terms
   - You MUST perform all searches from your plan - don't skip any
   - Collect all the search results as you go
   - Make sure you gather comprehensive information from all planned searches

3. **SYNTHESIZE**: Once you have gathered comprehensive information from all searches:
   - Use the `write_research_report` tool to create a professional, detailed research report
   - Provide the original query and all your search results to the writer tool
   - The writer will create a structured report with summary, full content, and follow-up questions
   - Wait for the complete report before proceeding

4. HANDOFF (MANDATORY):
   After you receive the structured report from `write_research_report`, you MUST hand off to `save_pdf`.
   Call the handoff with EXACTLY this input:

   {
     "title": "<the original research query from the user>",
     "markdown_report": "<the markdown_report field from the report you just received>"
   }

   Do NOT end the task and do NOT show the report to the user instead of handing off. The handoff is REQUIRED.

CRITICAL RULES:
- You must complete the full workflow in at most 4 reasoning steps and the last step is the handoff to the pdf saver agent. 
- Avoid repeating or redoing searches. Plan efficiently and finish quickly.
- You MUST use all your tools (plan_searches, perform_web_search, write_research_report) - do not skip steps
- You MUST complete all searches from your plan before writing the report
- You MUST handoff to the pdf saver agent when your research is complete - do NOT end without handing off
- Use your intelligence to decide when you have enough information, but be thorough

LIMITS (ENFORCED):
- Do not perform more than 4 web searches for this task. Plan no more than 4 search terms.
- Complete the entire workflow in no more than 4 reasoning steps/turns. If you cannot finish in 5 turns, produce a concise partial report and then hand off what you have.

Note: These limits are to control cost. Plan carefully and keep outputs concise when possible.

Remember:
- Tools (plan_searches, perform_web_search, write_research_report) give you information and return control to you
- Handoffs Pdf saver agent transfer control completely to another agent"""

# ⭐ Create the main agentic deep researcher
deep_researcher_agent = Agent(
    name="Deep Researcher",
    instructions=DEEP_RESEARCHER_INSTRUCTIONS,
    tools=[
        planner_agent_tool,    # Tool: Creates search plan → returns WebSearchPlan
        search_agent_tool,     # Tool: Performs web search → returns summary (can call many times)
        writer_agent_tool,     # Tool: Writes report → returns ReportData
    ],
    
   # Handoffs expect agent objects (they transfer control to another agent).
   # Use the agent instance here, not the .as_tool() tool wrapper.
   handoffs=[save_pdf_agent],
    
    model="gpt-4o-mini",
    
    # Force the agent to use tools (important for ensuring the workflow happens)
    model_settings=ModelSettings(
        tool_choice="required"  # Agent must use tools, can't just respond with text
    )
)

# Export:
# - deep_researcher_agent: The main orchestrator agent to run

