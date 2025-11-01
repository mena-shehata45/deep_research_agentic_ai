"""
Writer Agent - Writes comprehensive research reports

This agent:
1. Takes the original query and all search results
2. Creates a structured outline for the report
3. Writes a detailed, comprehensive report (5-10 pages, 1000+ words)
4. Returns structured report data with summary and follow-up questions

This agent will be converted to a TOOL so the Deep Researcher can call it when all searches are done.
"""

from pydantic import BaseModel, Field
from agents import Agent

# Instructions for the writer agent
INSTRUCTIONS = (
    "You are a senior researcher tasked with writing a cohesive report for a research query. "
    "You will be provided with the original query, and some initial research done by a research assistant.\n"
    "You should first come up with an outline for the report that describes the structure and "
    "flow of the report. Then, generate the report and return that as your final output.\n"
    "The final output should be in markdown format, and it should be lengthy and detailed. Aim "
    "for 5-10 pages of content, at least 1000 words."
)

# Data model: The complete report structure
class ReportData(BaseModel):
    short_summary: str = Field(
        description="A short 2-3 sentence summary of the findings."
    )
    
    markdown_report: str = Field(
        description="The final report in markdown format. Should be comprehensive, detailed, "
                   "5-10 pages, at least 1000 words."
    )
    
    follow_up_questions: list[str] = Field(
        description="Suggested topics to research further based on the findings."
    )
    # Forbid extra fields to produce a strict JSON schema (helps the agents runtime)
    try:
        model_config = {"extra": "forbid"}
    except Exception:
        class Config:
            extra = 'forbid'

# Create the writer agent
writer_agent = Agent(
    name="WriterAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=ReportData,
)
    
# ⭐ KEY STEP: Convert agent to tool for use by other agents
# This allows the Deep Researcher Agent to call this agent when all searches are complete
writer_agent_tool = writer_agent.as_tool(
    tool_name="write_research_report",
    tool_description="Writes a comprehensive, detailed research report (5-10 pages, 1000+ words) "
                    "in markdown format based on the original query and search results. "
                    "Returns a structured report with summary, full markdown content, and follow-up questions. "
                    "Use this after you have gathered sufficient information from all your searches."
)

# Export both:
# - writer_agent: Can be used directly if needed
# - writer_agent_tool: Used as a tool by Deep Researcher Agent

