from pydantic import BaseModel, Field, PastDate, model_validator
from enum import StrEnum

"""
policy_number	POL- followed by 6 digits	Field(pattern=...); in regex, \\d{6} means 6 digits
claim_type	    only auto, property or life -	Literal, from typing
incident_date	a date	date, from datetime
reported_date	a date	same
claim_amount	a number above 0	same idea as age, but float
"""


class insurance(StrEnum):
    PROPERTY = "PROPERTY"
    AUTO = "AUTO"
    LIFE = "LIFE"


class Claim(BaseModel):
    policy_number: str = Field(pattern=r"^POL\d{6}$")
    claim_type: insurance
    incident_date: PastDate
    reported_date: PastDate
    claim_amount: float = Field(gt=0)

    @model_validator(mode="after")
    def check_incident_before_reported(self) -> "Claim":
        if self.incident_date > self.reported_date:
            raise ValueError("incident_date must be on or before reported_date")
        return self


if __name__ == "__main__":
    claim = Claim(
        policy_number="POL123456",
        claim_type="AUTO",
        incident_date="2026-11-15",
        reported_date="2026-12-01",
        claim_amount="-7800.80",
    )

    print(claim)
