def get_score_level(score):
    if score >= 60:
        return "high"
    elif score >= 25:
        return "medium"
    else:
        return "low"


def get_final_verdict(rule_result, ml_result):
    rule_score = rule_result.get("score", 0)
    ml_confidence = ml_result.get("phishing_confidence", 0)

    if rule_score >= 60 or ml_confidence >= 70:
        return "Likely Phishing"
    elif rule_score >= 25 or ml_confidence >= 50:
        return "Suspicious"
    else:
        return "Likely Safe"


def generate_ai_explanation(rule_result, ml_result):
    final_verdict = get_final_verdict(rule_result, ml_result)

    rule_score = rule_result.get("score", 0)
    rule_verdict = rule_result.get("verdict", "Unknown")
    words = rule_result.get("words", [])
    links = rule_result.get("links", [])
    suspicious_links = rule_result.get("suspicious_links", [])

    ml_available = ml_result.get("available", False)
    ml_verdict = ml_result.get("verdict", "Unavailable")
    ml_confidence = ml_result.get("phishing_confidence", 0)

    explanation_parts = []

    if final_verdict == "Likely Phishing":
        explanation_parts.append(
            "This email shows strong phishing indicators and should be treated as unsafe."
        )
    elif final_verdict == "Suspicious":
        explanation_parts.append(
            "This email contains some phishing-like signals, but the result is not certain."
        )
    else:
        explanation_parts.append(
            "This email does not show strong phishing indicators based on the current scan."
        )

    explanation_parts.append(
        f"The rule-based scanner classified the email as {rule_verdict} with a risk score of {rule_score}/100."
    )

    if words:
        explanation_parts.append(
            f"It found suspicious wording such as: {', '.join(words[:6])}."
        )
    else:
        explanation_parts.append(
            "The rule-based scanner did not find major suspicious phrases."
        )

    if suspicious_links:
        explanation_parts.append(
            "The scanner also found suspicious link patterns, which increases the risk level."
        )
    elif links:
        explanation_parts.append(
            "The email contains links, but the rule-based scanner did not classify them as strongly suspicious."
        )
    else:
        explanation_parts.append(
            "No links were found in the email."
        )

    if ml_available:
        explanation_parts.append(
            f"The machine learning model classified the email as {ml_verdict} with {ml_confidence}% phishing confidence."
        )
    else:
        explanation_parts.append(
            "The machine learning model was not available for this scan."
        )

    return " ".join(explanation_parts)


def generate_recommended_actions(final_verdict):
    if final_verdict == "Likely Phishing":
        return [
            "Do not click any links in the email.",
            "Do not reply or provide personal information.",
            "Verify the message through the official website or app directly.",
            "Report the email as phishing if possible.",
            "Delete the email after reporting it."
        ]

    if final_verdict == "Suspicious":
        return [
            "Do not click links until the sender is verified.",
            "Check the sender address carefully.",
            "Visit the official website manually instead of using the email link.",
            "Ask a trusted source or IT/support team if you are unsure."
        ]

    return [
        "Still verify the sender before clicking links.",
        "Avoid entering passwords from links in emails.",
        "Use the official website or app for sensitive account actions."
    ]


def generate_text_report(email_text, rule_result, ml_result):
    final_verdict = get_final_verdict(rule_result, ml_result)
    explanation = generate_ai_explanation(rule_result, ml_result)
    actions = generate_recommended_actions(final_verdict)

    report_lines = [
        "PHISHGUARD ANALYSIS REPORT",
        "===========================",
        "",
        f"Final Verdict: {final_verdict}",
        f"Rule-Based Verdict: {rule_result.get('verdict', 'Unknown')}",
        f"Rule-Based Risk Score: {rule_result.get('score', 0)}/100",
        f"ML Verdict: {ml_result.get('verdict', 'Unavailable')}",
        f"ML Phishing Confidence: {ml_result.get('phishing_confidence', 0)}%",
        "",
        "AI-Style Explanation:",
        explanation,
        "",
        "Recommended Actions:"
    ]

    for action in actions:
        report_lines.append(f"- {action}")

    report_lines.extend([
        "",
        "Flagged Words:",
        ", ".join(rule_result.get("words", [])) if rule_result.get("words", []) else "None",
        "",
        "Links Found:",
        "\n".join(rule_result.get("links", [])) if rule_result.get("links", []) else "None",
        "",
        "Original Email:",
        email_text
    ])

    return "\n".join(report_lines)


def generate_report_data(email_text, rule_result, ml_result):
    final_verdict = get_final_verdict(rule_result, ml_result)
    explanation = generate_ai_explanation(rule_result, ml_result)
    actions = generate_recommended_actions(final_verdict)
    text_report = generate_text_report(email_text, rule_result, ml_result)

    return {
        "final_verdict": final_verdict,
        "ai_explanation": explanation,
        "recommended_actions": actions,
        "text_report": text_report
    }