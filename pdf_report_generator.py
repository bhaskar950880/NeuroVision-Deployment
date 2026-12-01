
import io
from datetime import datetime

import numpy as np
import matplotlib.pyplot as plt

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)


def generate_prediction_pdf(
    age,
    result,
    mri_array,
    predicted_mask,
    gradcam_heatmap
):
    """Generate a PDF report from one actual MRI prediction."""

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#0B2B45"),
        fontSize=23,
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        textColor=colors.HexColor("#526477"),
        fontSize=10,
        spaceAfter=18
    )

    story = []

    story.append(Paragraph("NeuroVision AI", title_style))

    story.append(Paragraph(
        "Age-Aware Brain Tumour Detection Using MRI Analysis",
        subtitle_style
    ))

    story.append(Paragraph(
        "<b>MRI Prediction Report</b>",
        styles["Heading2"]
    ))

    story.append(Spacer(1, 10))

    total_pixels = int(predicted_mask.size)
    tumour_pixels = int(np.count_nonzero(predicted_mask > 0))
    tumour_percentage = tumour_pixels / total_pixels * 100

    report_id = datetime.now().strftime("NV-%Y%m%d-%H%M%S")

    report_data = [
        ["Report ID", report_id],
        ["Patient Age", f"{float(age):.2f} years"],
        ["MRI Dimensions", "128 x 128 pixels"],
        ["Predicted Tumour Pixels", f"{tumour_pixels:,}"],
        ["Predicted Foreground Area", f"{tumour_percentage:.2f}%"],
        ["Total Image Pixels", f"{total_pixels:,}"],
        ["Model", "Age-Aware U-Net"]
    ]

    table = Table(report_data, colWidths=[220, 250])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E8F1F8")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#18324B")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(table)
    story.append(Spacer(1, 18))

    story.append(Paragraph(
        "Class-wise Segmentation Statistics",
        styles["Heading2"]
    ))

    class_data = [["Predicted Class", "Pixel Count"]]

    for label in sorted(np.unique(predicted_mask)):
        if label != 0:
            class_data.append([
                f"Class {int(label)}",
                f"{int(np.count_nonzero(predicted_mask == label)):,}"
            ])

    if len(class_data) == 1:
        class_data.append(["No foreground class", "0"])

    class_table = Table(class_data, colWidths=[220, 250])

    class_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183B56")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(class_table)
    story.append(Spacer(1, 18))

    story.append(Paragraph(
        "MRI Segmentation and Explainability",
        styles["Heading2"]
    ))

    fig, axes = plt.subplots(1, 4, figsize=(12, 3))

    modality_names = ["T1c", "T1n", "T2f / FLAIR", "T2w"]

    for i, name in enumerate(modality_names):
        axes[i].imshow(mri_array[:, :, i], cmap="gray")
        axes[i].set_title(name)
        axes[i].axis("off")

    plt.tight_layout()

    image_buffer = io.BytesIO()
    fig.savefig(image_buffer, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    image_buffer.seek(0)

    story.append(Image(
        image_buffer,
        width=7.0 * inch,
        height=1.8 * inch
    ))

    fig, axes = plt.subplots(1, 3, figsize=(10, 3))

    axes[0].imshow(mri_array[:, :, 0], cmap="gray")
    axes[0].set_title("MRI Input")

    axes[1].imshow(
        predicted_mask,
        cmap="nipy_spectral",
        vmin=0,
        vmax=4
    )
    axes[1].set_title("Predicted Segmentation")

    axes[2].imshow(mri_array[:, :, 0], cmap="gray")
    axes[2].imshow(gradcam_heatmap, cmap="jet", alpha=0.45)
    axes[2].set_title("Grad-CAM")

    for ax in axes:
        ax.axis("off")

    plt.tight_layout()

    result_buffer = io.BytesIO()
    fig.savefig(result_buffer, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    result_buffer.seek(0)

    story.append(Image(
        result_buffer,
        width=7.0 * inch,
        height=2.2 * inch
    ))

    story.append(Spacer(1, 18))

    story.append(Paragraph(
        "<b>Important Disclaimer:</b> This report is generated by an "
        "academic AI research prototype. Its predictions are experimental "
        "and must not be treated as a medical diagnosis. Clinical "
        "interpretation must be performed by qualified medical professionals.",
        styles["BodyText"]
    ))

    story.append(Spacer(1, 12))

    story.append(Paragraph(
        "Generated by NeuroVision AI | Academic Research Prototype",
        styles["Italic"]
    ))

    document.build(story)

    buffer.seek(0)
    return buffer.getvalue()
