import ollama
from checker import check


def ask(prompt) -> str:
    reply = ollama.chat(
        model="llama3.2:3b",
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0},
    )
    return reply["message"]["content"]


def extract_json(text: str) -> str:
    l = text.find("{")
    r = text.rfind("}")

    if l == -1 or r == -1:
        return text
    else:
        return text[l : r + 1]


def generate(email: str) -> str:
    prompt = f"""
    Extract the claim details from the email below.

    Return in JSON format with exactly these fields:
    - policy_number:	POL - followed by 6 digits (E.g. POL123456)
    - claim_type:	    only "AUTO", "PROPERTY" or "LIFE" depending upon the type of insurance
    - incident_date:	a date	when the incident took place (Date format: YYYY-MM-DD)
    - reported_date:	a date	when the incident was reported (Date format: YYYY-MM-DD)
    - claim_amount: 	the amount of currency requested for the damage caused by the incident (floating point value E.g. 1234.56)

    Reply in strict JSON format only. No explanation.

    If a detail is not in the email, use null. Do not guess.

    Example JSON response format:
    {{
        "policy_number": "POL123456",
        "claim_type": "AUTO",
        "incident_date": "2026-11-15",
        "reported_date": "2026-12-01",
        "claim_amount": 7800.80
    }}

    Email:
    {email}
    """
    return extract_json(ask(prompt))


if __name__ == "__main__":

    test_email = """Hi, my car was hit in a parking lot on 15 November 2026. I reported it on 18 November 2026. My policy is POL482913 and the repair estimate is Rs 42,500. Please process my claim."""

    response = generate(test_email)

    problems = check(response)

    print(response)

    if len(problems) > 0:
        print("\n\n")
        print(*problems, sep="\n")
