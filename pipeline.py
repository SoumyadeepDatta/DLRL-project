from checker import check
from generator import generate, extract_json
from corrector import correct

MAX_REPAIRS = 3


def run(email: str) -> dict:

    print("=" * 100)

    response = generate(email)

    for attempt in range(MAX_REPAIRS + 1):

        print("-" * 100)

        problems = check(response, email)
        print(f"Attempt {attempt}: {problems or 'Success'}, Response: {response}")

        if not problems:
            return {"status": "ACCEPT", "retries": attempt, "Response": response}

        if attempt < MAX_REPAIRS:
            response = correct(email, response, problems)

    print("=" * 100)

    return {"status": "ABSTAIN", "retries": MAX_REPAIRS, "Response": response}


if __name__ == "__main__":

    test_email_1 = """Hi, my car was hit in a parking lot on 15 November 2026. I reported it on 18 November 2026. My policy is POL482913 and the repair estimate is Rs 42,500. Please process my claim."""

    test_email_2 = """Hi, my car was hit in a parking lot on 15 November 2026. I reported it on 18 November 2026. The repair estimate is Rs 42,500. Please process my claim."""

    print(run(test_email_1))

    print(run(test_email_2))
