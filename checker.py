from pydantic import ValidationError
from schema import Claim

text = """
{
    "policy_number": "POL123456",
    "claim_type": "AUTO",
    "incident_date": "2026-12-15",
    "reported_date": "2026-12-01",
    "claim_amount": "-7800.80"
}
"""


def check(text, email=None) -> list:

    problems = []

    try:
        claim = Claim.model_validate_json(text)

        if email is not None:
            if claim.policy_number not in email:
                problems.append(
                    {
                        "location": "policy_number",
                        "problem": "Not found in the email. Use null if it is missing.",
                    }
                )

    except ValidationError as e:
        for error in e.errors():
            # print(error["loc"], type(error["loc"]), error["msg"], type(error["msg"]))

            # handle empty tuple
            if len(error["loc"]) == 0:
                problems.append({"location": "whole_claim", "problem": error["msg"]})

            else:
                for loc in error["loc"]:
                    problems.append({"location": loc, "problem": error["msg"]})

    # print(*problems, sep="\n")

    return problems


if __name__ == "__main__":
    print(check(text))
