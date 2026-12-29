from generator import ask, extract_json
from checker import check


def correct(email: str, bad_json: str, problems: list) -> str:

    prompt = f"""
    Your earlier response had mistakes. Fix them.

    DO NOT GIVE ANY REASONING OR EXPLANATION. JUST THE JSON FORMAT.
    ONLY JSON FORMAT IS ALLOWED FOR YOUR ENTIRE RESPONSE.

    Original email:
    {email}

    Your earlier answer:
    {bad_json}

    Problems found:
    {problems}

    Extract the claim details from the given email.

    Return in JSON format with exactly these fields:
    - policy_number:	POL - followed by 6 digits (E.g. POL123456)
    - claim_type:	    only "AUTO", "PROPERTY" or "LIFE" depending upon the type of insurance
    - incident_date:	a date	when the incident took place (Date format: YYYY-MM-DD)
    - reported_date:	a date	when the incident was reported (Date format: YYYY-MM-DD)
    - claim_amount: 	the amount of currency requested for the damage caused by the incident (floating point value E.g. 1234.56)

    YOUR RESPONSE IN JSON FORMAT SHOULD NOT CONTAIN ANY FIELDS OTHER THAN THESE.

    If a detail is not in the email, use null. Do not guess.

    For problems marked as whole_claim, check the date order and if the JSON is valid according to the provided rules. 

    Example JSON response format:
    {{
        "policy_number": "POL123456",
        "claim_type": "AUTO",
        "incident_date": "2026-11-15",
        "reported_date": "2026-12-01",
        "claim_amount": 7800.80
    }}
    """
    return extract_json(ask(prompt))


if __name__ == "__main__":

    test_email = """Hi, my car was hit in a parking lot on 15 November 2026. I reported it on 18 November 2026. My policy is POL482913 and the repair estimate is Rs 42,500. Please process my claim."""

    bad_json = """
    {
        "policy_number": "POL482913",
        "claim_type": "CAR",
        "incident_date": "2026-12-15",
        "reported_date": "2026-11-18",
        "claim_amount": -42500.0
    }
    """

    problems = check(bad_json)
    print(*problems, sep="\n")

    response = correct(test_email, bad_json, problems)

    problems = check(response)

    print("\n\n")
    print(response)

    if len(problems) > 0:
        print("\n\n")
        print(*problems, sep="\n")
