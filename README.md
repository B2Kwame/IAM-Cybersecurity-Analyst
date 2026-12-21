# 🔐 TechCorp | Identity and Access Management

**Kwame Boakye** · IAM Developer role · Tata Consultancy Services (TCS) Cybersecurity Analyst Job Simulation on Forage · 21 December 2026

[Readiness assessment](readiness-assessment.pdf) · [Solution design](solution-design.pdf) · [Implementation plan](implementation-plan.pdf) · [Try the Python lab](05-practice.md)

> **Maya moved from Finance to Engineering. She can open her new code repository, but she can still read financial reports. Is her transfer complete?**

That question runs through this project. Granting new access is only half the job. Someone also needs to verify that the old permissions are gone.

<details>
<summary><strong>📌 Explore the case study</strong></summary>

- [Executive summary](#executive-summary)
- [Business risks and success measures](#business-risks-and-success-measures)
- [Task 1 · IAM fundamentals](#task-1--iam-fundamentals)
- [Task 2 · Strategy and readiness](#task-2--strategy-and-readiness)
- [Task 3 · Custom IAM solutions](#task-3--custom-iam-solutions)
- [Task 4 · Platform integration](#task-4--platform-integration)
- [Access review lab](#access-review-lab)
- [Project deliverables](#project-deliverables)

</details>

## Executive summary

TechCorp is a fictional technology company with **150,000+ employees across 100+ countries**. Its challenge is to give people the tools they need on time while protecting sensitive data as they change roles or leave.

I prepared a **51-check assessment**, designed an HR-driven identity lifecycle using Microsoft Entra and planned a **24-week rollout** for priority applications. I also tested a small Python script against fictional access records. The enterprise design and targets are proposals. The lab runs locally without a live tenant.

[![Target architecture connecting HR, Microsoft Entra, application access and monitoring](assets/architecture.jpg)](implementation-plan.pdf)

## Business risks and success measures

| What could go wrong? | Proposed control | Pilot target |
|---|---|---|
| A new hire waits for essential tools. | Prepare approved access before the start date and activate it on time. | 95% of approved hires ready by their start time |
| A departing worker keeps an active application account. | Disable access and verify removal in each critical app. | 99% of critical removals verified within an hour |
| An administrator keeps elevated rights indefinitely. | Require phishing-resistant multi-factor authentication (MFA) and time-limited elevation. | All in-scope admins use phishing-resistant MFA |
| A transfer leaves old permissions behind. | Compare actual access with approved roles and assign exceptions to owners. | 95% of reviews completed on time |

## Task 1 · IAM fundamentals

**Authentication** checks who Maya is. **Authorisation** decides what she can do. **Governance** records who approved that access and when it should end.

Maya can pass MFA and still have excessive permissions. Resetting her password would leave the reporting permission in place. I would start with her approved role, then check group memberships and direct grants in the reporting app.

[Read the fundamentals with examples →](01-fundamentals.md)

## Task 2 · Strategy and readiness

I organised the assessment into eight sections covering business alignment, lifecycle management, access controls, governance, existing systems, cloud services, user experience and rollout risk.

**Check 06 in practice**

1. Ask HR for the approved transfer time and worker ID.
2. Compare the change with directory logs and application permissions.
3. Identify any access that remains without approval. Assign an owner and a deadline.
4. Retest both outcomes. Maya should be able to open the assigned repository and should be denied access to Finance reports.

An untested control stays **unverified**. A zero means evidence confirmed that the control was absent.

[![Readiness assessment with business alignment and user lifecycle checks](assets/readiness.jpg)](readiness-assessment.pdf)

[Read the assessment](02-readiness.md) · [Open the five-page PDF](readiness-assessment.pdf) · [Use the CSV register](readiness-register.csv)

## Task 3 · Custom IAM solutions

I chose role-based access control (RBAC) so managers can approve a defined set of job permissions. Microsoft Entra ID Governance would coordinate lifecycle tasks and requests. Privileged Identity Management (PIM) would limit how long elevated access lasts.

```mermaid
flowchart TD
    HR["Approved HR event"] --> ID{"Unique worker ID?"}
    ID -->|No| Hold["Resolve identity mismatch"]
    ID -->|Yes| Change{"What changed?"}
    Change -->|Join| J["Activate approved role"]
    Change -->|Move| M["Remove old rights and grant new role"]
    Change -->|Leave| L["Block sign-in and revoke access"]
    J --> V{"Does app access match approval?"}
    M --> V
    L --> V
    V -->|Yes| Log["Save evidence and close"]
    V -->|No| Fix["Escalate and correct permissions"]
    Fix --> V
```

<details>
<summary><strong>View the lifecycle design from the solution document</strong></summary>

![Joiner, mover and leaver workflow excerpt](assets/design.jpg)

</details>

[Explore the role matrix and approvals](03-design.md) · [Open the solution PDF](solution-design.pdf)

## Task 4 · Platform integration

I planned a pilot before regional deployment. Each application owner needs to show how users sign in, how permissions change and how the team can recover if a change fails.

| System | Integration approach | Test before rollout |
|---|---|---|
| Cloud application | Use OpenID Connect or SAML for single sign-on. | Confirm approved sign-in and denial for an unassigned user. |
| Third-party service | Use SCIM to create, update and disable accounts where supported. | Check the account in the service after a transfer or departure. |
| Legacy application | Use a supported connector or a tracked task for the owner. | Verify local rights and existing sessions after removal. |

[![24-week schedule from project initiation through pilot, regional deployment and handover](assets/schedule.jpg)](implementation-plan.pdf)

**When would I pause the rollout?** If a pilot user retained unauthorised payroll access, I would stop expansion, notify security and the app owner, correct the grant and retest. Recovery must preserve valid access removals.

[Review resources, costs and test cases](04-integration.md) · [Open the 16-slide plan](implementation-plan.pdf)

## Access review lab

**Try it in five minutes.** Open the [five fictional records](sample.csv) and predict which permissions need attention. After downloading the repository and opening its folder, run the following command with Python 3.

```bash
python review.py
```

<details>
<summary><strong>Reveal the results and explain the decisions</strong></summary>

| Worker | Finding | Next step |
|---|---|---|
| Maya | Extra reporting permission | Check for an approved exception, remove stale rights and retest. |
| Noah | Missing reporting permission | Confirm the analyst role and restore approved access. |
| Ava | Permissions match | Record the match for this review. |
| Sam | Disabled account still has repository rights | Remove residual permissions and check active sessions. |
| Lee | Departed worker still enabled with chat access | Escalate immediately, disable access and verify removal. |

Four of five fictional records need attention. The script reports differences only. It cannot change accounts or inspect live sessions.

</details>

[Step-by-step lab](05-practice.md) · [Python source](review.py) · [Expected output](expected.txt)

## Project deliverables

| Deliverable | Read on GitHub | Editable file |
|---|---|---|
| IAM readiness assessment | [PDF](readiness-assessment.pdf) | [51-check register](readiness-register.csv) |
| IAM solution design | [PDF](solution-design.pdf) | [Word document](solution-design.docx) |
| Implementation plan | [PDF](implementation-plan.pdf) | [PowerPoint deck](implementation-plan.pptx) |

**Skills demonstrated** · Identity governance, access reviews, least privilege, role design, integration planning, testing and Python.

The TCS simulation on Forage provided the fictional scenario. The [portfolio by leoul07](https://github.com/leoul07/tcs-cybersecurity-iam-developer) inspired the layout of this case study.
