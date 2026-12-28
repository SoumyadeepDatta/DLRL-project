```
Claim email → Generator (LLM) → JSON → Checker → pass → ACCEPT
                                 ↑        ↓ fail
                                 └─ Corrector ← "claim_amount: must be > 0"
                                 (max 3 repairs, then ABSTAIN)
```

For now the prototype: fixed rules act as the verifier.

For later: the trained verifier, learned halting and reward training. 
