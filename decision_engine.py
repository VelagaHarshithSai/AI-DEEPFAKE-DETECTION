def make_verification_decision(
    exact_match,
    similar_match,
    ai_label,
    ai_confidence
):

    # 1. Exact registered file
    if exact_match:

        if ai_label == "LIKELY REAL":
            return {
                "status": "VERIFIED REGISTERED CONTENT",
                "message": "The exact file is registered and the AI detector considers it likely real.",
                "level": "success"
            }

        elif ai_label == "LIKELY AI-GENERATED":
            return {
                "status": "REGISTERED — AI ANALYSIS REQUIRES REVIEW",
                "message": "The exact file is registered, but the AI detector suspects AI generation.",
                "level": "warning"
            }

    # 2. Similar registered version
    if similar_match:

        if ai_label == "LIKELY AI-GENERATED":
            return {
                "status": "LIKELY AI-GENERATED / SIMILAR REGISTERED VERSION FOUND",
                "message": "A visually similar registered version was found, but the uploaded file is classified as likely AI-generated.",
                "level": "error"
            }

        else:
            return {
                "status": "SIMILAR REGISTERED VERSION — AUTHENTICITY NOT PROVEN",
                "message": "A visually similar registered file was found, but this exact file is not registered.",
                "level": "warning"
            }

    # 3. No registration
    if ai_label == "LIKELY AI-GENERATED":
        return {
            "status": "LIKELY AI-GENERATED",
            "message": "The file is not registered and the AI detector suspects AI generation.",
            "level": "error"
        }

    # 4. Not registered but likely real
    return {
        "status": "AUTHENTICITY UNKNOWN / LIKELY REAL",
        "message": "The file is not registered. The AI detector considers it likely real, but authenticity cannot be verified.",
        "level": "warning"
    }