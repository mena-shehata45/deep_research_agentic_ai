"""
Research Manager - Wrapper to run the agentic deep research workflow

This is a simple wrapper that uses the agentic deep researcher agent.
The agent decides everything - we just run it and yield status updates!
"""

from agents import Runner, trace, gen_trace_id
from deep_researcher_agent import deep_researcher_agent


class ResearchManagerAgentic:
    """
    Agentic version - the agent orchestrates everything itself using tools and handoffs.
    
    This is different from the procedural ResearchManager which manually calls agents.
    Here, we just run the agent and it decides the workflow!
    """

    async def run(self, query: str):
        """
        Run the deep research process using the agentic deep researcher agent.
        
        Args:
            query: The research query/topic to investigate
            
        Yields:
            Status updates and final results
        """
        trace_id = gen_trace_id()
        with trace("Agentic Deep Research", trace_id=trace_id):
            print(f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}")
            yield f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"
            
            print("\n" + "="*60)
            print("🤖 Starting Agentic Deep Research")
            print("="*60)
            print("\nThe Deep Researcher agent will now orchestrate the entire workflow:")
            print("  1. 📋 Plan searches using planner tool")
            print("  2. 🔍 Search using search tool (multiple times)")
            print("  3. ✍️  Write report using writer tool")
            print("  4. 📧 Handoff to pdf saver agent")
            print("\nThe agent decides everything - watch the trace to see its decisions!")
            print("="*60 + "\n")
            
            yield "🤖 Agentic research started - agent is orchestrating the workflow..."
            
            # ⭐ KEY: Just run the agent - it decides everything!
            # The agent will:
            #   - Call planner_agent_tool when it needs a search plan
            #   - Call search_agent_tool multiple times for each search term
            #   - Call writer_agent_tool when all searches are done
            #   - Handoff to email_agent when the report is complete
            # Limit the agent run to 5 turns to control cost. If you need more
            # reasoning steps increase this number, but keep it low for single runs.
            result = await Runner.run(
                deep_researcher_agent,
                f"Research this topic: {query}",
                max_turns=6,
            )
            print("\n" + "="*60)
            print("✅ Agentic research complete!")
            print("="*60 + "\n")
            
            yield "✅ Research complete - check your email!"
            
            # The final output will be from the email agent after handoff
            if hasattr(result, 'final_output'):
                yield f"\n📧 PDF is saved! Final output:\n{result.final_output}"

