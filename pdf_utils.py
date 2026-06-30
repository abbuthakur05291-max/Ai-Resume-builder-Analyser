from html import escape
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

from analyzer import split_items


TEMPLATE_COLORS = {
    "professional": colors.HexColor("#1d4ed8"),
    "modern": colors.HexColor("#0f766e"),
    "simple": colors.HexColor("#374151"),
}


def paragraph_text(text):
    return escape(text or "").replace("\n", "<br/>")


def add_section(elements, styles, title, content, as_items=False):
    if not content:
        return

    elements.append(Spacer(1, 0.12 * inch))
    elements.append(Paragraph(title, styles["SectionTitle"]))
    if as_items:
        for item in split_items(content):
            elements.append(Paragraph(f"- {escape(item)}", styles["Body"]))
    else:
        elements.append(Paragraph(paragraph_text(content), styles["Body"]))


def generate_resume_pdf(resume):
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.55 * inch,
        leftMargin=0.55 * inch,
        topMargin=0.45 * inch,
        bottomMargin=0.45 * inch,
    )

    accent = TEMPLATE_COLORS.get(resume.template, TEMPLATE_COLORS["professional"])
    base = getSampleStyleSheet()
    styles = {
        "Name": ParagraphStyle(
            "Name",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=26,
            textColor=accent,
            spaceAfter=4,
        ),
        "Contact": ParagraphStyle(
            "Contact",
            parent=base["Normal"],
            fontSize=9,
            leading=12,
            textColor=colors.HexColor("#4b5563"),
            spaceAfter=8,
        ),
        "SectionTitle": ParagraphStyle(
            "SectionTitle",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=14,
            textColor=accent,
            borderWidth=0,
            borderPadding=0,
            spaceBefore=4,
            spaceAfter=4,
        ),
        "Body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor("#111827"),
            spaceAfter=3,
        ),
    }

    elements = [
        Paragraph(escape(resume.full_name), styles["Name"]),
        Paragraph(
            " | ".join(
                escape(value)
                for value in [resume.email, resume.phone, resume.address]
                if value
            ),
            styles["Contact"],
        ),
    ]

    add_section(elements, styles, "CAREER OBJECTIVE", resume.career_objective)
    add_section(elements, styles, "SKILLS", resume.skills, as_items=True)
    add_section(elements, styles, "EDUCATION", resume.education)
    add_section(elements, styles, "EXPERIENCE", resume.experience)
    add_section(elements, styles, "PROJECTS", resume.projects)
    add_section(elements, styles, "CERTIFICATIONS", resume.certifications, as_items=True)
    add_section(elements, styles, "LANGUAGES", resume.languages, as_items=True)
    add_section(elements, styles, "ACHIEVEMENTS", resume.achievements)

    doc.build(elements)
    buffer.seek(0)
    return buffer
