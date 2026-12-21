# Identity and access management at TechCorp

**Kwame Boakye** · TCS Cybersecurity Analyst Job Simulation on Forage · Completed 21 December 2026

When a finance analyst transfers to engineering, how do you give them access to code without letting them keep payroll access?

I used this question to explore identity and access management (IAM) at TechCorp, a fictional IT services company with over 150,000 employees in more than 100 countries. My project covers assessment, solution design and rollout planning. It includes an offline access review exercise using fictional records. I did not deploy a production tenant or measure live results.

## Walk through the project

| Step | Question | What I prepared |
|---|---|---|
| 1. [IAM fundamentals](01-fundamentals.md) | Who is signing in and what may they do? | A plain-language example of how access works |
| 2. [Strategy and readiness assessment](02-readiness.md) | Where could access go wrong? | A stakeholder response, 51 checks, evidence requests and a scoring method |
| 3. [Custom IAM solutions](03-design.md) | How should access change when a worker moves? | A lifecycle workflow, role matrix and approval rules |
| 4. [Platform integration](04-integration.md) | How would we roll out safely? | A 24-week roadmap, test plan and recovery decisions |

## How the proposed system works

```mermaid
flowchart LR
  HR[HR confirms change] --> ID[Entra ID updates identity]
  ID --> R[Recalculate roles]
  R --> A[Update application access]
  A --> V{Matches approved role?}
  V -->|Yes| L[Record evidence]
  V -->|No| T[Open incident and correct access]
  T --> V
```

**Try the [five-record access review](05-practice.md).** It runs offline with Python or by hand. Check why a disabled account can still need attention and why a missing permission matters too.

## Project deliverables

- [Solution design in Word](solution-design.docx) covers the proposed architecture and governance decisions.
- [Implementation plan in PowerPoint](implementation-plan.pptx) includes a phased schedule, resource estimates and success measures.

The TCS simulation supplied the scenario. I used Microsoft Entra as the proposed platform. The dates, budgets and performance targets in the project are planning assumptions. The training reference documents and certificate verification codes stay outside this repository.
