"""
Search Agent - Performs web searches and summarizes results

This agent:
1. Takes a search term as input
2. Uses WebSearchTool to search the web
3. Summarizes the search results concisely
4. Returns a 2-3 paragraph summary

This agent will be converted to a TOOL so the Deep Researcher can call it multiple times.
"""

from agents import Agent, WebSearchTool, ModelSettings

# Instructions for the search agent
INSTRUCTIONS = (
    "You are a research assistant. Given a search term, you search the web for that term and "
    "produce a concise summary of the results. The summary must be 2-3 paragraphs and less than 300 "
    "words. Capture the main points. Write succinctly, no need to have complete sentences or good "
    "grammar. This will be consumed by someone synthesizing a report, so it's vital you capture the "
    "essence and ignore any fluff. Do not include any additional commentary other than the summary itself."
)

# Create the search agent
search_agent = Agent(
    name="Search agent",
    instructions=INSTRUCTIONS,
    tools=[WebSearchTool(search_context_size="low")],  # Uses OpenAI's web search tool
    model="gpt-4o-mini",
    model_settings=ModelSettings(tool_choice="required"),  # Forces the agent to use the web search tool
)

#converting the search agent to a tool
search_agent_tool = search_agent.as_tool(
    tool_name="perform_web_search",
    tool_description="Performs a web search on a specific search term and returns a concise 2-3 paragraph "
                    "summary of the results."
)


