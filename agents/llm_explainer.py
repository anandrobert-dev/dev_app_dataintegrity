import ollama


def explain_summary(summary: dict) -> str:
    """
    Uses local LLM (Mistral via Ollama) to explain
    date validation results in simple business language.
    """

    prompt = f"""
You are a freight audit assistant.

Below is a summary of data validation checks:

- Total rows checked: {summary['rows_checked']}
- Shipment date before invoice date: {summary['shipment_before_invoice']}
- Invoice date in the future: {summary['invoice_in_future']}

Please explain in simple English:
1. What these issues mean
2. Why they usually happen
3. Possible business impact
4. Recommended corrective actions

Do NOT ask for the raw data.
Do NOT assume missing information.
Be clear and practical.
"""

    response = ollama.chat(
        model="mistral",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]
