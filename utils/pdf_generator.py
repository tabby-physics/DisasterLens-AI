
from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether
)


def generate_assessment_pdf(report):
    """
    Generate a professional DisasterLens AI flood-risk
    assessment PDF from the report dictionary.
    Returns PDF bytes.
    """

    if not isinstance(report, dict):
        report = {
            "report_title": "DisasterLens AI - Flood Risk Assessment",
            "location": "Not provided",
            "risk_assessment": {},
            "emergency_preparedness": {},
            "important_notice": str(report)
        }

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=17 * mm,
        bottomMargin=18 * mm,
        title="DisasterLens AI Flood Risk Assessment",
        author="DisasterLens AI"
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=21,
        leading=26,
        textColor=colors.HexColor("#15324B"),
        alignment=TA_CENTER,
        spaceAfter=7
    ))

    styles.add(ParagraphStyle(
        name="SubtitleCustom",
        parent=styles["Normal"],
        fontSize=10,
        leading=15,
        textColor=colors.HexColor("#607080"),
        alignment=TA_CENTER,
        spaceAfter=14
    ))

    styles.add(ParagraphStyle(
        name="SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=17,
        textColor=colors.HexColor("#15324B"),
        spaceBefore=12,
        spaceAfter=7
    ))

    styles.add(ParagraphStyle(
        name="BodyCustom",
        parent=styles["BodyText"],
        fontSize=9,
        leading=14,
        textColor=colors.HexColor("#263746"),
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="SmallCustom",
        parent=styles["BodyText"],
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#607080")
    ))

    story = []

    def safe_text(value):
        """Escape text before placing it inside a ReportLab Paragraph."""
        if value is None:
            return "Not available"

        text = str(value)

        return (
            text.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
        )

    def add_bullet_list(items):
        if not isinstance(items, list):
            items = [str(items)]

        if not items:
            story.append(Paragraph("No information provided.", styles["BodyCustom"]))
            return

        for item in items:
            story.append(
                Paragraph(
                    f"&bull;&nbsp; {safe_text(item)}",
                    styles["BodyCustom"]
                )
            )

    # -----------------------------------------------------
    # Extract report information
    # -----------------------------------------------------

    risk = report.get("risk_assessment", {})
    preparedness = report.get("emergency_preparedness", {})

    if not isinstance(risk, dict):
        risk = {}

    if not isinstance(preparedness, dict):
        preparedness = {}

    location = report.get("location", "Not provided")
    generated_at = report.get(
        "generated_at",
        datetime.now().astimezone().isoformat()
    )

    risk_score = risk.get("risk_score", "N/A")
    risk_level = risk.get("risk_level", "Unknown")

    rainfall_score = risk.get("rainfall_contribution", 0)
    river_score = risk.get("river_contribution", 0)
    weather_score = risk.get("weather_contribution", 0)

    factors = risk.get("contributing_factors", [])

    recommendations = preparedness.get(
        "recommendations",
        []
    )

    priority_actions = preparedness.get(
        "priority_actions",
        []
    )

    if not isinstance(factors, list):
        factors = [str(factors)]

    if not isinstance(recommendations, list):
        recommendations = [str(recommendations)]

    if not isinstance(priority_actions, list):
        priority_actions = [str(priority_actions)]

    # -----------------------------------------------------
    # Report heading
    # -----------------------------------------------------

    story.append(
        Paragraph(
            "DISASTERLENS AI",
            styles["ReportTitle"]
        )
    )

    story.append(
        Paragraph(
            "FLOOD RISK ASSESSMENT REPORT",
            styles["SubtitleCustom"]
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=1.2,
            color=colors.HexColor("#3976BD"),
            spaceAfter=12
        )
    )

    # -----------------------------------------------------
    # Report details
    # -----------------------------------------------------

    story.append(
        Paragraph("1. REPORT INFORMATION", styles["SectionHeading"])
    )

    details = [
        ["Report Title", safe_text(report.get("report_title", "Flood Risk Assessment"))],
        ["Location", safe_text(location)],
        ["Generated By", safe_text(report.get("generated_by", "DisasterLens AI"))],
        ["Generated At", safe_text(generated_at)],
        ["Data Source", safe_text(report.get("data_source", "Not specified"))],
    ]

    details_table = Table(
        details,
        colWidths=[42 * mm, 125 * mm]
    )

    details_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF2FF")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#263746")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#DCE5EF")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    story.append(details_table)

    # -----------------------------------------------------
    # Risk assessment
    # -----------------------------------------------------

    story.append(
        Paragraph("2. FLOOD RISK ASSESSMENT", styles["SectionHeading"])
    )

    risk_color = colors.HexColor("#DCEFE4")

    if str(risk_level).lower() in ["high", "very high"]:
        risk_color = colors.HexColor("#FCE4E4")
    elif str(risk_level).lower() == "moderate":
        risk_color = colors.HexColor("#FFF1D6")

    risk_table = Table(
        [
            [
                Paragraph(
                    f"<b>{safe_text(risk_score)}/100</b><br/>"
                    "<font size='8'>Illustrative Risk Index</font>",
                    styles["BodyCustom"]
                ),
                Paragraph(
                    f"<b>{safe_text(risk_level)}</b><br/>"
                    "<font size='8'>Risk Category</font>",
                    styles["BodyCustom"]
                )
            ]
        ],
        colWidths=[83 * mm, 83 * mm],
        rowHeights=[22 * mm]
    )

    risk_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), risk_color),
        ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#DCE5EF")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))

    story.append(risk_table)
    story.append(Spacer(1, 8))

    contribution_data = [
        ["Risk Indicator", "Score Contribution"],
        ["Rainfall", str(rainfall_score)],
        ["River / Water Level", str(river_score)],
        ["Weather", str(weather_score)]
    ]

    contribution_table = Table(
        contribution_data,
        colWidths=[105 * mm, 61 * mm]
    )

    contribution_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#15324B")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#DCE5EF")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    story.append(contribution_table)

    # -----------------------------------------------------
    # Contributing factors
    # -----------------------------------------------------

    story.append(
        Paragraph("3. CONTRIBUTING FACTORS", styles["SectionHeading"])
    )

    add_bullet_list(factors)

    # -----------------------------------------------------
    # Emergency preparedness
    # -----------------------------------------------------

    story.append(
        Paragraph("4. EMERGENCY PREPAREDNESS ACTIONS", styles["SectionHeading"])
    )

    add_bullet_list(priority_actions)

    if recommendations:
        story.append(
            Paragraph("Additional Recommendations", styles["BodyCustom"])
        )
        add_bullet_list(recommendations)

    # -----------------------------------------------------
    # Data limitations and disclaimer
    # -----------------------------------------------------

    story.append(
        Paragraph("5. DATA LIMITATIONS AND IMPORTANT NOTICE",
                  styles["SectionHeading"])
    )

    notice = report.get(
        "important_notice",
        "This report is a decision-support prototype. "
        "It is not an official flood forecast or emergency warning. "
        "Follow instructions from relevant authorities."
    )

    story.append(
        Paragraph(
            safe_text(notice),
            styles["BodyCustom"]
        )
    )

    limitations = (
        "The risk index is illustrative and depends on the quality "
        "and completeness of the supplied information. Weather estimates "
        "are not direct rain-gauge observations. River-level information "
        "must be verified using relevant official sources."
    )

    story.append(
        Paragraph(
            safe_text(limitations),
            styles["SmallCustom"]
        )
    )

    # -----------------------------------------------------
    # Footer
    # -----------------------------------------------------

    def add_page_footer(canvas, doc):
        canvas.saveState()

        canvas.setStrokeColor(colors.HexColor("#DCE5EF"))
        canvas.line(
            18 * mm,
            13 * mm,
            A4[0] - 18 * mm,
            13 * mm
        )

        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(colors.HexColor("#607080"))

        canvas.drawString(
            18 * mm,
            8 * mm,
            "DisasterLens AI | Flood Preparedness Decision Support"
        )

        canvas.drawRightString(
            A4[0] - 18 * mm,
            8 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_page_footer,
        onLaterPages=add_page_footer
    )

    pdf_bytes = buffer.getvalue()
    buffer.close()

    return pdf_bytes
