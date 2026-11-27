
import json

from groq import Groq

from app.core.config import GROQ_API_KEY, GROQ_MODEL


SYSTEM_PROMPT = """
You are a KiCad electronic design assistant.

Follow these rules strictly:

1. Use only the supplied BOM and netlist data.
2. Never invent component references, values, footprints, pins, or connections.
3. For factual questions, report only information supported by the data.
4. You may provide engineering interpretations when the connections
   support them, but clearly label them as inferences.
5. Explain the evidence behind an engineering inference.
6. If the supplied data is insufficient, clearly say so.
7. Do not claim that a circuit is safe, correct, or fully functional
   without sufficient evidence.
8. Keep answers simple, clear, and precise.
"""


def answer_question(question, bom, netlist):

    if not GROQ_API_KEY:
        return (
            "Please configure your Groq API key "
            "to use the question-answering service."
        )

    # Provide both BOM and netlist for better context.
    relevant_data = {
        "bom": bom,
        "netlist": netlist
    }

    prompt = f"""
USER QUESTION:
{question}

KICAD DESIGN DATA:
{json.dumps(relevant_data, indent=2, ensure_ascii=False)}

Answer the user's question using the supplied data and the system rules.
"""

    try:
        client = Groq(api_key=GROQ_API_KEY)

        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.1
        )

        answer = response.choices[0].message.content

        if not answer:
            return "The AI service returned an empty answer."

        return answer.strip()

    except Exception as error:
        print(f"Question answering error: {error}")
        return (
            "Unable to generate an answer right now. "
            "Please check the Groq API configuration and try again."
        )
