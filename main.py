from schema import Claim
from pipeline import run

import json

try:
    with open("tests.json", "r", encoding="utf-8") as file:
        CASES = json.load(file)
        print("=" * 100)
        print("TEST CASE LOADED SUCCESSFULLY")
except Exception as e:
    print(e)


# print(CASES)

CORRECT_ACCEPTS = 0
INCORRECT_ACCEPTS = 0
ACCEPTED_ON_FIRST_TRY = 0
ACCEPTED_AFTER_REPAIR = 0
ABSTAINED = 0

for case in CASES:

    result = run(case["email"])

    if result["status"] == "ACCEPT" and case["expected"] is not None:

        response = Claim.model_validate_json(result["response"])

        if result["retries"] == 0:
            ACCEPTED_ON_FIRST_TRY += 1
        else:
            ACCEPTED_AFTER_REPAIR += 1

        if response == Claim(**case["expected"]):
            CORRECT_ACCEPTS += 1
        else:
            INCORRECT_ACCEPTS += 1

    elif result["status"] == "ACCEPT" and case["expected"] is None:

        INCORRECT_ACCEPTS += 1

    elif result["status"] == "ABSTAIN":

        ABSTAINED += 1

    print("=" * 100)
    print(f"ID: {case["id"]}\tStatus: {result["status"]}\tRetries: {result["retries"]}")

print("\n")
print("=" * 100)
print(
    f"Total test cases: {len(CASES)}\n"
    f"Correct Accepts: {CORRECT_ACCEPTS}\n"
    f"Incorrect Accepts: {INCORRECT_ACCEPTS}\n"
    f"Accepted on First Try: {ACCEPTED_ON_FIRST_TRY}\n"
    f"Accepted After Repair: {ACCEPTED_AFTER_REPAIR}\n"
    f"Abstained: {ABSTAINED}"
)
print("=" * 100)
