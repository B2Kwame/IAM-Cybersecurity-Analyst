[Project home](README.md) / 1 of 4

# IAM fundamentals

IAM helps an organisation give the right person the right access for the right amount of time. Imagine Maya works in Finance and needs a monthly sales report.

| Step | What happens | IAM term |
|---|---|---|
| 1 | HR records her worker ID, department, manager and start date. These facts identify her in company systems. | Digital identity |
| 2 | The system creates her account and assigns a reporting group. | Provisioning |
| 3 | Maya proves who she is with a password and an authenticator app. Two passwords alone would still use one factor. | Authentication and multifactor authentication (MFA) |
| 4 | She opens another connected app using her existing sign-in session. The app still checks permissions. | Single sign-on (SSO) |
| 5 | She can read a finance report. The app denies her request to approve a payment. | Authorisation |
| 6 | Her manager confirms she still needs reporting access. The system records the decision. | Access review and audit trail |
| 7 | When she leaves Finance, the system removes her finance permissions. | Deprovisioning |

## How permissions work

- **Least privilege** gives Maya just enough access for her tasks. If she only reads a report, she does not need edit rights.
- **Role-based access control (RBAC)** bundles permissions by job. Assigning the Finance Analyst role gives approved reporting rights.
- **Attribute-based access control (ABAC)** evaluates facts about the person, resource or context. A policy might restrict a regional analyst to reports for their assigned region.
- **An access control list (ACL)** names the people or groups that can read or change a particular resource.
- **Separation of duties** keeps conflicting tasks apart. The person requesting a payment should not approve the same payment.
- **Privileged access management (PAM)** controls powerful accounts. Microsoft Entra Privileged Identity Management (PIM) can make supported administrator roles available for a limited time.

## Help desk example

Maya can sign in but sees “Access denied” on a report. First confirm her identity through the approved process. Ask which report failed and when. Check sign-in results, policy decisions and app permissions. A successful login alone does not establish that she needs the report. Check the approved role before requesting any change. Record the outcome and ask her to retry.

## Two other situations from the training

In a hospital, limit chart access to staff with an appropriate role and care relationship. Review the access log when someone opens an unrelated record. In a bank, MFA helps protect sign-ins, while independent payment approval and transaction monitoring address misuse by someone already signed in.

**Check yourself.** If Maya opens the report but cannot edit it, which control would you inspect first? Check the report’s authorisation rules and her assigned role.

[Next — assess the strategy](02-readiness.md)
