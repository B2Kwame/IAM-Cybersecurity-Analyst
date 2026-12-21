[Project home](README.md) / 4 of 4

# Platform integration

My [presentation](implementation-plan.pptx) proposes 24 weeks for priority workforce applications. The training PDF describes a 12-week overview. My plan includes discovery, design, a pilot, regional waves and handover. The actual schedule depends on the application inventory.

## 1. Agree on checkpoints

| Weeks | Lead and team size in full-time equivalents | Work and decision |
|---|---|---|
| 1–2 | Sponsor and project manager, 6 | Approve scope, continuity requirements and responsibilities. |
| 3–5 | Ravi and system owners, 12 | Inventory applications and gaps. Establish current timings and ticket volumes. |
| 6–8 | Priya and security, 14 | Approve mappings, role catalogue, licensing and cost assumptions. |
| 9–14 | Ankit and engineers, 22 | Set up test infrastructure and connectors. Review sign-in rules and lifecycle automation. |
| 15–17 | QA and business testers, 20 | Pilot across regions and devices. Require sign-off and no outstanding critical or high-severity defects. |
| 18–22 | Change team and regional leads, 20 | Start with low-risk apps, then standard apps, then approved sensitive and legacy systems. Approve each wave separately. |
| 23–24 | Service owner, 12 | Reconcile records, resolve urgent issues and transfer monitoring and support guides. |

**Cost exercise.** Multiply each stage’s weeks by its staffing and add the results. 406 full-time weeks × 40 hours × an assumed US$100/hour gives $1,624,000. Adding 15% contingency gives $1,867,600 for labour. Licences, server capacity, vendor services and other costs require quotes. These figures illustrate resource planning.

## 2. Connect one application at a time

1. Confirm the business owner, data sensitivity, approved users and recovery process.
2. Configure sign-in using Security Assertion Markup Language (SAML) or OpenID Connect (OIDC). OAuth 2.0 handles delegated authorisation. OIDC adds identity information for sign-in.
3. Map roles to the app’s own permissions. Confirm which system can change each attribute.
4. Use System for Cross-domain Identity Management (SCIM) for compatible apps to create, update and disable accounts. Check the result in the target app.
5. For legacy software, test a supported connector or provisioning agent. If unavailable, assign a tracked manual task to the app owner and require confirmation. For third-party APIs, validate vendor support, restrict credentials and reconcile failed updates.
6. Send sign-in, role and provisioning events to central security monitoring. Link events using worker ID and timestamps. Protect logs according to regional requirements.

## 3. Test before expanding

| Scenario | Expected evidence |
|---|---|
| New hire before and after start | Early access fails. Approved access works at the start. |
| Finance to Engineering | Old reporting access fails and repository access works. |
| Administrator reaches activation expiry | Elevated action fails after expiry. Audit log records the change. |
| Contractor leaves with an open browser session | New login fails. App owner confirms session termination or escalates residual access. |
| Connector goes offline | Operations receives an alert. Replayed updates create no duplicates. |
| Peak sign-ins and emergency recovery | Response meets the agreed baseline and authorised recovery works. |

These are proposed tests. Record actual result, timestamp, tester, evidence, defect owner and retest outcome during a real pilot.

## 4. Protect business continuity

Before a wave, train the service desk on identity verification and escalation. Send employees a short MFA enrolment guide and support contact. Schedule around local peak hours. Save the approved configuration and rehearse recovery.

Pause rollout for a critical outage, failed recovery or serious permission error. Alert security and the change owner. Restore the last approved configuration where safe, preserve legitimate access removals, retest and reconcile all changes before restarting.

## 5. Measure results

Proposed targets include 95% of approved hires ready by their start time, 99% of critical removals verified within one hour, phishing-resistant MFA for all in-scope admins, 80% automation of routine lifecycle events and 95% on-time reviews. Compare ticket rates and fulfilment time with the discovery baseline. Faster onboarding helps teams start projects sooner. Reusable integration patterns help new applications launch with consistent controls.

[Provisioning guide](https://learn.microsoft.com/en-us/entra/identity/app-provisioning/how-provisioning-works) · [Conditional Access rollout](https://learn.microsoft.com/en-us/entra/identity/conditional-access/plan-conditional-access) · [Try the exercise](05-practice.md)
