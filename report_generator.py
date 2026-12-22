from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.units import inch
from datetime import datetime
from xml.sax.saxutils import escape


def generate_verification_report(
    file_name,
    file_size,
    file_type,
    file_hash,
    perceptual_hash,
    metadata,
    exact_match,
    registered_block,
    similar_match,
    similar_block,
    phash_distance,
    ai_label,
    ai_confidence,
    final_status,
    final_message,
    video_information=None,
    video_frame_results=None,
    video_analysis=None
):

    output_file = "verification_report.pdf"

    document = SimpleDocTemplate(
        output_file,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=20,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "SubtitleStyle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=10,
        textColor=colors.grey,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "HeadingStyle",
        parent=styles["Heading2"],
        fontSize=13,
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        "NormalStyle",
        parent=styles["Normal"],
        fontSize=9,
        leading=13
    )

    small_style = ParagraphStyle(
        "SmallStyle",
        parent=styles["Normal"],
        fontSize=8,
        leading=11
    )

    story = []

    # --------------------------------------------------
    # TITLE
    # --------------------------------------------------

    story.append(
        Paragraph(
            "DEEPFAKE & DIGITAL CONTENT",
            title_style
        )
    )

    story.append(
        Paragraph(
            "AUTHENTICITY VERIFICATION REPORT",
            title_style
        )
    )

    story.append(
        Paragraph(
            "Deepfake & Digital Content Authenticity Network",
            subtitle_style
        )
    )

    verification_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    story.append(
        Paragraph(
            f"<b>Verification Time:</b> "
            f"{escape(verification_time)}",
            normal_style
        )
    )

    story.append(
        Spacer(1, 15)
    )

    # --------------------------------------------------
    # 1. FILE INFORMATION
    # --------------------------------------------------

    story.append(
        Paragraph(
            "1. File Information",
            heading_style
        )
    )

    safe_file_name = escape(str(file_name))
    safe_file_type = escape(str(file_type))

    file_data = [
        ["Property", "Value"],
        ["File Name", safe_file_name],
        ["File Size", f"{file_size:.2f} KB"],
        ["File Type", safe_file_type]
    ]

    file_table = Table(
        file_data,
        colWidths=[1.7 * inch, 4.8 * inch]
    )

    file_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.lightgrey
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                9
            )
        ])
    )

    story.append(file_table)

    # --------------------------------------------------
    # 2. CRYPTOGRAPHIC FINGERPRINT
    # --------------------------------------------------

    story.append(
        Paragraph(
            "2. Cryptographic Fingerprint",
            heading_style
        )
    )

    hash_data = [
        ["Fingerprint", "Value"],
        [
            "SHA-256",
            escape(str(file_hash))
        ],
        [
            "Perceptual Hash",
            escape(
                str(perceptual_hash)
                if perceptual_hash
                else "Not available"
            )
        ]
    ]

    hash_table = Table(
        hash_data,
        colWidths=[1.7 * inch, 4.8 * inch]
    )

    hash_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.lightgrey
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                8
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            )
        ])
    )

    story.append(hash_table)

    # --------------------------------------------------
    # 3. AUTHENTICITY REGISTRY
    # --------------------------------------------------

    story.append(
        Paragraph(
            "3. Authenticity Registry",
            heading_style
        )
    )

    if exact_match:

        registry_status = "EXACT FILE FOUND"

        creator = (
            registered_block.creator
            if registered_block
            else "Unknown"
        )

        block_number = (
            str(registered_block.index)
            if registered_block
            else "Unknown"
        )

        registered_at = (
            registered_block.timestamp
            if registered_block
            else "Unknown"
        )

    else:

        registry_status = "EXACT FILE NOT REGISTERED"
        creator = "N/A"
        block_number = "N/A"
        registered_at = "N/A"

    registry_data = [
        ["Property", "Value"],
        [
            "Registry Status",
            escape(str(registry_status))
        ],
        [
            "Creator",
            escape(str(creator))
        ],
        [
            "Block Number",
            escape(str(block_number))
        ],
        [
            "Registered At",
            escape(str(registered_at))
        ]
    ]

    registry_table = Table(
        registry_data,
        colWidths=[1.7 * inch, 4.8 * inch]
    )

    registry_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.lightgrey
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                9
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            )
        ])
    )

    story.append(registry_table)

    # --------------------------------------------------
    # 4. VISUAL SIMILARITY ANALYSIS
    # --------------------------------------------------

    story.append(
        Paragraph(
            "4. Visual Similarity Analysis",
            heading_style
        )
    )

    if similar_match:

        similarity_status = (
            "SIMILAR REGISTERED IMAGE FOUND"
        )

    else:

        similarity_status = (
            "NO SIMILAR REGISTERED IMAGE FOUND"
        )

    distance_value = (
        str(phash_distance)
        if phash_distance is not None
        else "N/A"
    )

    similarity_data = [
        ["Property", "Value"],
        [
            "Result",
            escape(str(similarity_status))
        ],
        [
            "pHash Distance",
            escape(str(distance_value))
        ],
        [
            "Prototype Threshold",
            "25"
        ]
    ]

    similarity_table = Table(
        similarity_data,
        colWidths=[1.7 * inch, 4.8 * inch]
    )

    similarity_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.lightgrey
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                9
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            )
        ])
    )

    story.append(similarity_table)

    # --------------------------------------------------
    # 5. AI CONTENT ANALYSIS
    # --------------------------------------------------

    story.append(
        Paragraph(
            "5. AI Content Analysis",
            heading_style
        )
    )

    ai_data = [
        ["Property", "Value"],
        [
            "AI Classification",
            escape(str(ai_label))
        ],
        [
            "AI Confidence",
            f"{ai_confidence:.2f}%"
        ]
    ]

    ai_table = Table(
        ai_data,
        colWidths=[1.7 * inch, 4.8 * inch]
    )

    ai_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.lightgrey
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                9
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            )
        ])
    )

    story.append(ai_table)

    story.append(
        Spacer(1, 5)
    )

    story.append(
        Paragraph(
            "Note: AI confidence is a model prediction "
            "score and should not be treated as absolute proof.",
            small_style
        )
    )

    # --------------------------------------------------
    # 6. VIDEO ANALYSIS
    # --------------------------------------------------

    if video_information is not None:

        story.append(
            Paragraph(
                "6. Video Analysis",
                heading_style
            )
        )

        width = video_information.get(
            "Width",
            "N/A"
        )

        height = video_information.get(
            "Height",
            "N/A"
        )

        fps = video_information.get(
            "FPS",
            "N/A"
        )

        duration = video_information.get(
            "Duration",
            "N/A"
        )

        frame_count = video_information.get(
            "Frame Count",
            "N/A"
        )

        video_data = [
            ["Property", "Value"],
            [
                "Resolution",
                f"{width} × {height}"
            ],
            [
                "FPS",
                str(fps)
            ],
            [
                "Duration",
                f"{duration} sec"
            ],
            [
                "Total Frames",
                str(frame_count)
            ]
        ]

        if video_analysis is not None:

            total_analyzed = video_analysis.get(
                "total_analyzed_frames",
                "N/A"
            )

            fake_frames = video_analysis.get(
                "fake_frames",
                "N/A"
            )

            real_frames = video_analysis.get(
                "real_frames",
                "N/A"
            )

            fake_percentage = video_analysis.get(
                "fake_percentage",
                0
            )

            real_percentage = video_analysis.get(
                "real_percentage",
                0
            )

            overall_label = video_analysis.get(
                "overall_label",
                "N/A"
            )

            overall_confidence = video_analysis.get(
                "overall_confidence",
                0
            )

            video_data.extend([
                [
                    "Frames Analyzed",
                    str(total_analyzed)
                ],
                [
                    "AI-Generated Frames",
                    str(fake_frames)
                ],
                [
                    "Likely Real Frames",
                    str(real_frames)
                ],
                [
                    "AI-Generated Percentage",
                    f"{fake_percentage:.2f}%"
                ],
                [
                    "Likely Real Percentage",
                    f"{real_percentage:.2f}%"
                ],
                [
                    "Overall AI Classification",
                    escape(str(overall_label))
                ],
                [
                    "Overall Confidence",
                    f"{overall_confidence:.2f}%"
                ]
            ])

        video_table = Table(
            video_data,
            colWidths=[1.7 * inch, 4.8 * inch]
        )

        video_table.setStyle(
            TableStyle([
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.lightgrey
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (-1, 0),
                    "Helvetica-Bold"
                ),
                (
                    "FONTSIZE",
                    (0, 0),
                    (-1, -1),
                    9
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP"
                )
            ])
        )

        story.append(video_table)

        story.append(
            Spacer(1, 5)
        )

        story.append(
            Paragraph(
                "Note: Video AI analysis is performed by "
                "applying the prototype image classifier to "
                "sampled video frames. It should not be treated "
                "as definitive proof of AI generation.",
                small_style
            )
        )

        # Frame-level results

        if video_frame_results:

            story.append(
                Paragraph(
                    "Frame-Level Results",
                    heading_style
                )
            )

            frame_data = [
                ["Frame", "Classification", "Confidence"]
            ]

            for index, result in enumerate(
                video_frame_results,
                start=1
            ):

                label = result.get(
                    "label",
                    "N/A"
                )

                confidence = result.get(
                    "confidence",
                    0
                )

                frame_data.append([
                    str(index),
                    escape(str(label)),
                    f"{confidence:.2f}%"
                ])

            frame_table = Table(
                frame_data,
                colWidths=[
                    0.8 * inch,
                    3.7 * inch,
                    2.0 * inch
                ]
            )

            frame_table.setStyle(
                TableStyle([
                    (
                        "BACKGROUND",
                        (0, 0),
                        (-1, 0),
                        colors.lightgrey
                    ),
                    (
                        "GRID",
                        (0, 0),
                        (-1, -1),
                        0.5,
                        colors.grey
                    ),
                    (
                        "FONTNAME",
                        (0, 0),
                        (-1, 0),
                        "Helvetica-Bold"
                    ),
                    (
                        "FONTSIZE",
                        (0, 0),
                        (-1, -1),
                        8
                    ),
                    (
                        "VALIGN",
                        (0, 0),
                        (-1, -1),
                        "TOP"
                    )
                ])
            )

            story.append(frame_table)

    # --------------------------------------------------
    # 7. IMAGE METADATA
    # --------------------------------------------------

    story.append(
        Paragraph(
            "7. Image Metadata",
            heading_style
        )
    )

    if metadata:

        metadata_data = [
            ["Property", "Value"]
        ]

        for key, value in metadata.items():

            metadata_data.append([
                escape(str(key)),
                escape(str(value))
            ])

        metadata_table = Table(
            metadata_data,
            colWidths=[1.7 * inch, 4.8 * inch]
        )

        metadata_table.setStyle(
            TableStyle([
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.lightgrey
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (-1, 0),
                    "Helvetica-Bold"
                ),
                (
                    "FONTSIZE",
                    (0, 0),
                    (-1, -1),
                    8
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP"
                )
            ])
        )

        story.append(metadata_table)

    else:

        story.append(
            Paragraph(
                "Metadata not available.",
                normal_style
            )
        )

    # --------------------------------------------------
    # 8. FINAL ASSESSMENT
    # --------------------------------------------------

    story.append(
        Paragraph(
            "8. Final Assessment",
            heading_style
        )
    )

    final_data = [
        [
            "Final Status",
            escape(str(final_status))
        ],
        [
            "Assessment",
            escape(str(final_message))
        ]
    ]

    final_table = Table(
        final_data,
        colWidths=[1.7 * inch, 4.8 * inch]
    )

    final_table.setStyle(
        TableStyle([
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "BACKGROUND",
                (0, 0),
                (0, -1),
                colors.lightgrey
            ),
            (
                "FONTNAME",
                (0, 0),
                (0, -1),
                "Helvetica-Bold"
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                9
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            )
        ])
    )

    story.append(final_table)

    story.append(
        Spacer(1, 25)
    )

    story.append(
        Paragraph(
            "This report is generated by the "
            "Deepfake & Digital Content Authenticity Network "
            "prototype.",
            subtitle_style
        )
    )

    document.build(story)

    return output_file