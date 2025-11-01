from reportlab.lib.pagesizes import letter
import os
from typing import Dict
from pydantic import BaseModel
from agents import Agent, function_tool, ModelSettings
from markdown import markdown  

@function_tool
def save_pdf(title: str, markdown_report: str) -> Dict[str, str]:
    """
    Converts the given markdown report into a PDF and saves it locally.
    """
    # Convert markdown to HTML for a simple PDF representation
    html = markdown(markdown_report)

    # Ensure an outputs directory for reports so files don't clutter the project root
    reports_dir = os.path.join(os.getcwd(), "reports")
    os.makedirs(reports_dir, exist_ok=True)

    # Sanitize title for filename
    safe_title = "".join(c if c.isalnum() or c in (' ', '-', '_') else '_' for c in title).strip()
    file_name = f"{safe_title.replace(' ', '_')}.pdf"
    file_path = os.path.join(reports_dir, file_name)

    from reportlab.platypus import SimpleDocTemplate, Paragraph
    from reportlab.lib.styles import getSampleStyleSheet

    doc = SimpleDocTemplate(file_path, pagesize=letter)
    styles = getSampleStyleSheet()
    # Use the converted HTML split by lines; this is a simple fallback for basic markdown
    story = [Paragraph(line, styles["Normal"]) for line in html.split("\n") if line.strip()]
    doc.build(story)

    print(f"✅ PDF saved at {file_path}")
    return {"status": "success", "path": file_path}


# Structured output model for save_pdf results
class SaveResult(BaseModel):
    status: str
    path: str
    try:
        model_config = {"extra": "forbid"}
    except Exception:
        class Config:
            extra = 'forbid'

save_pdf_agent = Agent(
    name="Save PDF",
    instructions="Save the given markdown report into a PDF file.",
    tools=[save_pdf],
    model="gpt-4o-mini",
    output_type=SaveResult,
    model_settings=ModelSettings(tool_choice="required"),
)

save_pdf_tool = save_pdf_agent.as_tool(
    tool_name="save_pdf",
    tool_description="Save the given markdown report into a PDF file.",
)
