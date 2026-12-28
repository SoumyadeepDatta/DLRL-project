```
Claim email → Generator (LLM) → JSON → Checker → pass → ACCEPT
                                 ↑        ↓ fail
                                 └─ Corrector ← "claim_amount: must be > 0"
                                 (max 3 repairs, then ABSTAIN)
```
For later: the trained verifier, learned halting and reward training. Tonight, fixed rules act as the verifier. List the rest as "next phase" in your submission, so you don't claim something you haven't built.