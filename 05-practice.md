[Project home](README.md) / Offline exercise

# Can you spot the access errors?

**Goal.** Compare five fictional application records with the access each worker should have. The script reads a local CSV. It cannot contact a tenant or change any accounts.

## First, do the review by hand

1. Open [sample.csv](sample.csv). Each row has a worker, employment status, job, account state and permissions. The vertical bar separates permissions.
2. Active developers need chat and repo. Active analysts need chat and reports. A departed worker should have a disabled account with no remaining permissions.
3. For each row, ask whether the account state is correct. Then list any extra or missing permissions. Predict how many rows match.
4. For Maya, the approved set contains chat and repo. Her actual set also contains reports. The extra permission is reports. What might have happened during her transfer?

## Then run the check

With Python 3 installed, open the extracted repository folder in Windows Terminal and run:

```powershell
py review.py
```

On macOS or Linux use `python3 review.py`. Compare with [expected output](expected.txt). You can also open [the code](review.py) in GitHub and follow along without installing anything.

<details>
<summary>Show the five decisions</summary>

| Worker | Finding | Follow-up |
|---|---|---|
| Maya | Extra reporting access | Check for an approved exception or a leftover finance group. Verify removal. |
| Noah | Missing reports | Confirm eligibility and check the provisioning log before granting rights. |
| Ava | Matches the rules | Retain the comparison as evidence. |
| Sam | Disabled but still assigned repo | Verify target permissions and any active sessions. A leftover grant alone does not prove a successful login. |
| Lee | Departed with an enabled account and chat | Escalate immediately for containment and verify revocation. |

One row matches and four need review. The script compares sets. Actual minus expected finds extra rights. Expected minus actual finds missing rights.

</details>

## Make one change and explain it

In a copy of the sample, remove `|reports` from Maya’s row. Run the script again. Maya should now match. Explain why correcting a sample file cannot prove a real app blocked access. In a live system, you would check effective access and record the result of an authorised test.
