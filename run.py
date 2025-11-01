"""
Run the Agentic Deep Research - Gradio UI

This provides a web interface to run the agentic deep research workflow.
The agent decides everything - you just provide the query!
"""

import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManagerAgentic

# Load environment variables (for API keys)
load_dotenv(override=True)


async def run(query: str):
    """
    Run the agentic deep research workflow.
    
    Args:
        query: The research topic/query
        
    Yields:
        Status updates as the agent works
    """
    async for chunk in ResearchManagerAgentic().run(query):
        yield chunk


# Create Gradio UI
with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
    gr.Markdown("# 🤖 Agentic Deep Research")
        
    with gr.Row():
        query_textbox = gr.Textbox(
            label="What topic would you like to research?",
            placeholder="e.g., Latest AI frameworks in 2025",
            lines=3
        )
    
    run_button = gr.Button("🚀 Run Agentic Research", variant="primary", size="lg")
    
    gr.Markdown("### 📊 Status Updates")
    report = gr.Markdown(label="Report")
    
    # Connect UI elements
    run_button.click(fn=run, inputs=query_textbox, outputs=report)
    query_textbox.submit(fn=run, inputs=query_textbox, outputs=report)
    
# Launch the UI
if __name__ == "__main__":
    ui.launch(inbrowser=True)

