[Project home](README.md) / 3 of 4

# Crafting custom IAM solutions

The assessment led to two design priorities. HR should trigger access changes promptly. Application owners should define the minimum permissions needed for each job.

## Solution A. Connect HR events to account changes

1. **Confirm the identity.** Use a permanent worker ID to match HR and directory records. Names and email addresses can change. Investigate duplicate IDs before assigning access.
2. **Joiner.** HR confirms Maya’s start, department and manager. Prepare her account and basic access. Enable it at the approved time after identity verification. Help her register MFA.
3. **Mover.** HR records Maya’s transfer from Finance to Engineering. Compare the old and new roles. Remove finance reporting and any direct payroll grants. Give her the approved project repository. Require an owner, reason and expiry for exceptional overlap.
4. **Leaver.** At the effective departure time, block sign-in, revoke refresh tokens and remove memberships and privileged eligibility. Disable downstream accounts and terminate application sessions where supported. Escalate failures immediately. Follow retention rules before deleting records.
5. **Verify.** Compare each application’s effective permissions with the approved role. A successful directory update alone cannot prove what the application enforces.

For contractors, a sponsor supplies an expiry date. The example assumes access ends on that date unless the sponsor obtains an approved renewal.

## Solution B. Apply the least privilege needed

| Example role | Standard access | Keep out of the role |
|---|---|---|
| Employee | Collaboration and own HR record | Other employees’ records |
| Finance analyst | Approved financial reports | Payment approval |
| Developer | Assigned repository and test environment | Standing production administration |
| Administrator | Separate admin account with temporary elevation | Permanent elevated rights for daily work |
| Partner | Sponsored project workspace | Unrelated projects |

**Request workflow.** Maya selects an access package in a self-service portal. Her manager confirms the business need. The data owner approves sensitive access after checking conflicting duties. The system records the decision and expiry. Owners review privileged and external access monthly and ordinary access quarterly under the proposed schedule.

**Sign-in workflow.** Use SSO to reduce repeated prompts. Require MFA for the workforce and phishing-resistant methods for administrators. For sensitive applications, check device compliance. Test new Conditional Access rules in report-only mode before enforcement. Monitor emergency accounts and rehearse recovery.

## Why Microsoft Entra?

I proposed Entra ID for sign-in and policy decisions, Entra ID Governance for lifecycle tasks and access requests, and PIM for temporary privileged roles. This approach lets one team review related controls together. It depends on licences, compatible apps and reliable HR data. Shared identity services also make tested recovery important.

The separate training example suggests SailPoint for lifecycle automation and Oracle Identity Manager for role administration. Those are alternative design choices. I would compare existing licences, connector coverage, support skills and cost before recommending a purchase.

[Full design](solution-design.docx) · [Microsoft lifecycle workflows](https://learn.microsoft.com/en-us/entra/id-governance/what-are-lifecycle-workflows) · [Session revocation](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access) · [Next — integration](04-integration.md)
