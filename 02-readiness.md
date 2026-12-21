[Project home](README.md) / 2 of 4

# IAM readiness assessment

## Response to Ravi

Hi Ravi,

TechCorp operates in more than 100 countries and employs over 150,000 people. Its proprietary software, expanding cloud services and data repositories make timely access changes especially important. I recommend starting with two questions. Can a new employee begin work on time? Can we prove that someone who changes jobs or leaves loses access to every affected system?

I would meet HR, security, IT operations, application owners and regional representatives to understand the current process. I would then compare policies with actual access records, review a sample of lifecycle events and ask users where they encounter delays. The checklist below covers our six focus areas, business alignment and the implementation roadmap.

The case identifies lifecycle and access control as priorities. We still need evidence to establish the extent of any gaps. I would return a prioritised action list with accountable owners, expected completion dates and a way to verify improvements.

Best regards,  
Kwame Boakye  
IAM Developer, project simulation

## How to carry out the review

1. Agree scope with the sponsor. Include employees, contractors, partners and customer-facing services. Record regional differences.
2. Select a sample across regions, applications and risk levels. Include a new hire, transfer, departure and expired contractor. Use authorised, redacted records.
3. For each check below, ask for evidence. Record what the policy says, what happened and what remains uncertain. Leave untested boxes open.
4. Grade each check using the scale below. Prioritise high-impact exposure even if other checks score well.
5. Agree owners, deadlines and retests. Report security and user experience together.

## 1. Business and organisational alignment

Ask **Sponsor and business leads** for the following evidence. Strategy, stakeholder map, workforce forecasts and incident themes.

- [ ] **01** Compare the IAM strategy with business goals for security, service quality and efficiency.
- [ ] **02** Identify decision makers, resource owners and regional points of contact.
- [ ] **03** Check capacity for worldwide growth in users, peak sign-ins and new applications.
- [ ] **04** Separate the requirements of employees, contractors, partners and customers.
- [ ] **05** Review known IAM problems, incident themes and business impact.

## 2. User lifecycle management

Ask **HR and IAM operations** for the following evidence. Redacted HR events, timestamps, account exports and closure tickets.

- [ ] **06** Trace a hire, transfer and departure from HR approval to the final application.
- [ ] **07** Identify which provisioning and deprovisioning steps run automatically.
- [ ] **08** Check how HR records map to directory identities and resolve mismatches.
- [ ] **09** Look for inactive, duplicate and orphaned accounts without a valid owner.
- [ ] **10** Inspect approval workflows and periodic account reviews.
- [ ] **11** Confirm contractor sponsorship, end dates, renewals and verified revocation.

## 3. Authentication and access controls

Ask **Security and application owners** for the following evidence. Sign-in reports, group exports, role catalogue and elevation records.

- [ ] **12** Review authentication methods, password policies and recovery procedures.
- [ ] **13** Measure MFA enforcement and approved exceptions by population.
- [ ] **14** Inventory SSO coverage and applications with separate logins.
- [ ] **15** Compare RBAC roles and ABAC rules with actual job needs.
- [ ] **16** Check least privilege, including direct grants outside group membership.
- [ ] **17** Inspect privileged access approvals, duration, expiry and audit history.
- [ ] **18** Look for excessive rights and conflicting duties such as self-approval.
- [ ] **19** Review Conditional Access decisions, risk signals and device requirements.

## 4. Compliance and governance

Ask **Privacy, legal and security** for the following evidence. Regional obligations register, review decisions and incident records.

- [ ] **20** Confirm applicable laws and data protection duties in each region with legal staff.
- [ ] **21** Review policies, operating procedures, responsibilities and exception ownership.
- [ ] **22** Check whether reviewers certify access and remove rejected assignments.
- [ ] **23** Verify audit coverage, monitoring, reporting and authorised log retention.
- [ ] **24** Trace a security alert through investigation, escalation and response.
- [ ] **25** Document compliance gaps, corrective actions, owners and retest dates.

## 5. Integration with existing systems

Ask **Integration team and system owners** for the following evidence. Application inventory, connector specifications and test evidence.

- [ ] **26** List applications, identity providers, directories and local accounts.
- [ ] **27** Check legacy compatibility and the fallback for unsupported apps.
- [ ] **28** Map dependencies on HR, enterprise applications and Active Directory if present.
- [ ] **29** Check SAML and OpenID Connect for sign-in and SCIM for provisioning.
- [ ] **30** Identify integration failures that could disrupt critical business activities.
- [ ] **31** Record migration dependencies, rollback procedures and change windows.

## 6. Cloud services integration

Ask **Cloud and identity teams** for the following evidence. Cloud role assignments, workload inventory and recovery test reports.

- [ ] **32** Document cloud and hybrid directory architecture and ownership of each attribute.
- [ ] **33** Verify federation trust and cloud authentication methods.
- [ ] **34** Inspect effective permissions across cloud services and hosted applications.
- [ ] **35** Check service accounts and workload identities for owners and credential controls.
- [ ] **36** Review cloud security settings and access policy coverage.
- [ ] **37** Test scalability, availability, failover and recovery against agreed needs.

## 7. User experience and operational efficiency

Ask **Service desk and user representatives** for the following evidence. Ticket volumes, sign-in outcomes, fulfilment times and user feedback.

- [ ] **38** Observe login and MFA enrolment across devices and regions.
- [ ] **39** Identify repetitive manual work, duplicated approvals and delays.
- [ ] **40** Test self-service password reset and secure recovery options.
- [ ] **41** Check automated requests, approvals, notifications and status tracking.
- [ ] **42** Verify secure remote access for authorised users.
- [ ] **43** Gather feedback from employees, partners and customers.
- [ ] **44** Identify ways to reduce friction while preserving security controls.

## 8. Risk assessment and implementation roadmap

Ask **Project manager and steering group** for the following evidence. Risk register, cost estimates, milestones and reporting schedule.

- [ ] **45** Record vulnerabilities and gaps with supporting evidence.
- [ ] **46** Rate likelihood and business impact separately.
- [ ] **47** Prioritise remediation by exposure and operational dependency.
- [ ] **48** Recommend suitable IAM technologies and compensating controls.
- [ ] **49** Sequence pilot, rollout waves and operational handover.
- [ ] **50** Assign each action an owner, deadline and measurable success criterion.
- [ ] **51** Schedule monitoring, reassessment and continuous improvement.

## Scoring and next steps

Use the [editable assessment register](readiness-register.csv). Mark a check complete when you have reviewed its evidence. The score describes the control itself.

| Score | Meaning |
|---|---|
| Blank | Unverified. Request evidence before drawing a conclusion. |
| 0 | Evidence confirms the control is absent. |
| 1 | The process relies on inconsistent manual action. |
| 2 | A documented process works in the sample, with gaps in coverage or monitoring. |
| 3 | Evidence shows consistent operation, monitoring and follow-up. |

**Worked example for check 06.** Suppose a transfer record shows that a former analyst retains payroll rights. Record the time, old role and affected app. Treat the exposure as high impact. Ask the owner to confirm the approved role, remove stale rights and verify both that payroll access fails and engineering access succeeds. Document the result before closing. This example uses fictional evidence.

[Next — design the controls](03-design.md)
