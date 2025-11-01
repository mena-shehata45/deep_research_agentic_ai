"""
Planner Agent - Creates search plans for research queries

This agent:
1. Takes a research query as input
2. Creates a structured search plan with multiple search terms
3. Provides reasoning for each search

This agent will be converted to a TOOL so the Deep Researcher can call it.
"""

from pydantic import BaseModel, Field
from agents import Agent

# Configuration: How many searches to plan
HOW_MANY_SEARCHES = 2

# Instructions for the planner agent
INSTRUCTIONS = f"""You are a helpful research assistant. Given a query, come up with a set of web searches 
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for.

For each search, provide:
- A specific search term that will yield useful results
- A clear reason explaining why this search is important for answering the query

Be strategic - choose search terms that will give comprehensive coverage of the topic."""

# Data model: A single search item
class WebSearchItem(BaseModel):
    reason: str = Field(description="Your reasoning for why this search is important to the query.")
    query: str = Field(description="The search term to use for the web search.")
    # Make model strict: forbid extra fields to produce a strict JSON schema
    try:
        # Pydantic v2
        model_config = {"extra": "forbid"}
    except Exception:
        class Config:
            extra = 'forbid'

# Data model: The complete search plan (contains multiple search items)
class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(
        description="A list of web searches to perform to best answer the query."
    )
    # Forbid extra fields (helps strict JSON schema conversion)
    try:
        model_config = {"extra": "forbid"}
    except Exception:
        class Config:
            extra = 'forbid'

# Create the planner agent
planner_agent = Agent(
    name="PlannerAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=WebSearchPlan,  # Return a structured plan
)

planner_agent_tool = planner_agent.as_tool(
    tool_name="plan_searches",
    tool_description="Creates a comprehensive search plan with multiple search terms for a research query. ")

