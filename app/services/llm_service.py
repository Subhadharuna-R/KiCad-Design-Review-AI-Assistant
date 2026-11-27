
import json

from groq import Groq

from app.core.config import GROQ_API_KEY, GROQ_MODEL


def generate_ai_review(
    project_name,
    bom,
    netlist,
    issues
):

    if not GROQ_API_KEY:

        return (
            "Groq API key is not configured. "
            "Please configure GROQ_API_KEY in the .env file."
        )

    client = Groq(api_key=GROQ_API_KEY)

    design_context = {
        "project_name": project_name,
        "bom": bom,
        "netlist": netlist,
        "rule_based_findings": issues
    }

    prompt = f"""
You are a KiCad electronic design review assistant.

Analyze the following extracted design information.

DESIGN DATA:
{json.dumps(design_context, indent=2)}

Instructions:

1. Explain the Python rule-based findings.
2. Identify potential design concerns only when supported
   by the supplied data.
3. Do not invent components, pins or connections.
4. Do not claim an issue is confirmed when evidence is
   insufficient.
5. Distinguish confirmed findings from recommendations
   requiring manual verification.
6. Mention important limitations.
7. Keep the review short and beginner-friendly.

Return a structured, readable design review.
"""

    response = client.chat.completions.create(

        model=GROQ_MODEL,

        messages=[
            {
                "role": "system",
                "content": (
                    "You are an electronics design review "
                    "assistant. Use only supplied design evidence."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.2
    )

    return response.choices[0].message.content
