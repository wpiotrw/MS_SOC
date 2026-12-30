---
title: Use the Web App Pen Test Agent in Microsoft Perception (preview) | Microsoft Learn
description: Learn how to test web applications, validate code-scanning findings, and plan remediation with Perception playbooks.
canonicalUrl: https://learn.microsoft.com/en-us/security/agentic-security/web-app-pen-test-agent
platformId: 14e5f3b3-80fd-d7b0-108d-5197ddda899e
---

# Use the Web App Pen Test Agent in Microsoft Perception (preview)

Important

Some information in this article relates to a prereleased product which may be substantially modified before it's commercially released. Microsoft makes no warranties, expressed or implied, with respect to the information provided here.

Use the Web App Pen Test Agent to assess an authorized, internet-reachable web application from an attacker's perspective. The **Run web pen test** playbook explores the application, proposes a testing plan, and tests for exploitable weaknesses within the approved target boundary. Testing can examine areas such as authentication, authorization, injection, application programming interfaces (APIs), and business logic. Use the assessment to discover weaknesses, validate findings from code scanning, or mitigate exposure.

This article covers testing scenarios and day-to-day operation. For prerequisites, permissions, approved targets, and DNS ownership verification, see [Set up the Web App Pen Test Agent](web-app-pen-test-agent-setup).

Warning

Active penetration testing can affect application availability, data, and user workflows. Test only applications you own or are explicitly authorized to assess. Use an approved testing window, test accounts, application monitoring, and an agreed stop procedure. Safeguards don't make testing risk-free.

## Choose a testing scenario

Choose the workflow that matches your objective:

| Goal | Playbook | How to use it |
| --- | --- | --- |
| Pen test your application | **Run web pen test** | Assess a verified application, with or without authorized test credentials, and review the findings and supporting evidence. |
| Validate code-scanning findings | **Run web pen test** | Supply code-scanning findings from Codename MDASH as input to test whether suspected code weaknesses are exploitable in the deployed application. |
| Mitigate weaknesses with configuration changes | **Protect web app** | Run a pen test, then plan containment, permanent fixes, and eligible Azure Web Application Firewall (WAF) policy changes for Azure Front Door. |

## Before each assessment

Confirm the following with the administrator and application owner:

- The agent is active and the target domain is approved and verified.
- You have access to run the agent and review its results.
- The authorized hosts, testing window, test accounts, and application areas that must not be accessed are clear.
- The application is reachable, and any approved Web Application Firewall (WAF) configuration is ready.
- Someone will monitor application health and can carry out the agreed stop procedure.

Start with a controlled nonproduction application when evaluating the agent or a new configuration.

Important

Don't assume a redirect or discovered link expands the approved target. Don't rely on free-text exclusions or sign-in instructions as enforced URL-level restrictions. If the required boundary can't be maintained, resolve the configuration with the application owner before starting.

## Pen test your application

Use **Run web pen test** to discover and validate weaknesses in a verified application. Choose unauthenticated testing to assess publicly reachable areas, or configure a supported authentication method to assess areas available to an authorized test user.

### Start a Run web pen test session

1. In the [Microsoft Defender portal](https://security.microsoft.com), go to **Perception** &gt; **Sessions**.
2. Select **New session**.
3. Select **Run web pen test**.

    [![Screenshot of the Run web pen test form showing Target domain and the collapsed Advanced settings section.](media/web-app-pen-test-agent-advanced-settings.png)](media/web-app-pen-test-agent-advanced-settings.png#lightbox)

    Select an approved, verified domain. Expand **Advanced settings** to configure authentication. The screenshot shows the entry point, not the expanded authentication fields.
4. Review and complete the session inputs:

    | Input | What to provide |
    | --- | --- |
    | **Target domain** | Select the approved, verified target from **Approved domains**. Review its subdomain scope. |
    | **Inclusions** | Select the approved domain, specific subdomains, or URLs to assess. See Choose session inclusions and exclusions. |
    | **Exclusions** | Enter domains or URLs within the selected scope that should be omitted from testing. Independently enforce any boundary that must not be crossed. |
    | **Security tests** | Select the testing categories that match your assessment objective and authorization. |
    | Approval setting | Review the available approval options before starting. Keep human review enabled for actions that require approval under your rules of engagement. |
    | **Target authentication** (under **Advanced settings**) | Choose unauthenticated testing, login credentials, or session cookies as appropriate. See Authenticated testing. |
    | **Header** (optional) | Enter the header name and value agreed with the WAF or firewall administrator. |
    | Code-scanning findings (optional) | Include selected findings when you want source-informed exploit validation. See Validate code-scanning findings. |
5. Check that the selected target, inclusions, exclusions, test categories, authentication settings, and any WAF exception match the authorization.
6. Select **Start session**.

Starting the session begins discovery and planning. Discovery can contact the application, so the approved testing window and monitoring must already be in place.

### Choose session inclusions and exclusions

An administrator defines which hosts are approved for testing. Your session selections narrow that approval for one assessment; they don't change the saved target or authorize additional hosts.

1. Under **Target domain**, choose your verified target from **Approved domains**.

    [![Screenshot of the Target domain dropdown showing Approved domains with hostnames redacted, subdomain summaries, and a separate Sample targets group.](media/web-app-pen-test-agent-approved-domains.png)](media/web-app-pen-test-agent-approved-domains.png#lightbox)
2. Review the target's scope summary, including whether subdomains are approved.
3. Under **Inclusions**, select the domain or specific subdomains, or enter the URLs you want to focus the assessment on. To assess only an approved subdomain, select that subdomain and deselect the parent domain if it's selected.
4. For an inclusion, select **Include subdomains** only if you intend to assess its descendants and the administrator's configuration permits it. If the control is unavailable, ask the administrator to [review or change the approved target's subdomains](web-app-pen-test-agent-setup#change-subdomains-for-an-existing-target).
5. For a URL inclusion, review whether child paths are included. If the form shows **Include subdirectories**, select it to include the URL's child paths.
6. Under **Exclusions**, enter domains or URLs within the selected scope that should be omitted from testing.
7. Review all selected entries before starting. Avoid conflicting or overlapping entries, and don't assume wildcard or URL path-matching behavior that the form doesn't describe.

[![Screenshot of a selected target with hostnames redacted, No subdomains included, Inclusions, and a disabled Include subdomains checkbox.](media/web-app-pen-test-agent-session-scope.png)](media/web-app-pen-test-agent-session-scope.png#lightbox)

This example has **No subdomains included**, so **Include subdomains** is unavailable. **Exclusions** is below the visible area. Hostnames are redacted.

For example, to assess only `shop.contoso.com`, confirm that the administrator has approved that host, include `shop.contoso.com`, and leave **Include subdomains** clear. Don't include `contoso.com` unless the parent domain is also part of the assessment.

Important

URL inclusions focus testing; they aren't a guarantee that only those URLs will be accessed. Don't treat exclusions as network-level access controls. If an application area must never be accessed, use application-side restrictions or an isolated test environment. DNS verification, authentication, redirects, and discovered links don't expand the approved testing boundary.

### Authenticated testing

Expand **Advanced settings**, then configure **Target authentication** for the access you want to assess.

| Method | When to use it |
| --- | --- |
| **None** | Assess publicly accessible areas without supplying a signed-in identity. |
| **Provide login credentials** | Sign in with a dedicated, least-privileged test account through a supported application sign-in flow. Some preview forms label this method **Username and password**. |
| **Session cookies** | Use an existing authenticated test session where this method is enabled. |

Supported sign-in scenarios include Microsoft Entra ID and Okta. Support depends on the application's login flow, identity-provider policies, and enabled preview configuration; selecting a provider doesn't establish support for every single sign-on or multifactor authentication configuration.

Important

Use the designated authentication fields for passwords, cookies, verification codes, and authenticator secrets. Don't put them in general chat, exclusions, additional instructions, or report notes.

#### Provide login credentials

1. Select **Provide login credentials**, or **Username and password** if that's the label shown in your form.
2. Enter the test account's **Username or email** and **Password**.
3. If **Identity provider** is shown and applies to your application, select **Microsoft Entra ID** or **Okta**, as appropriate.
4. Complete the optional sign-in guidance where available:

    | Field | What to provide |
    | --- | --- |
    | **Sign-in URL** | The application's authorized login entry point, if the agent needs help finding it. |
    | **Page to verify successful sign-in** (also labeled **URL to confirm access** in some forms) | A protected application page that requires the intended account to be signed in, such as `https://shop.contoso.com/account`. |
    | **Additional instructions** | Nonsecret guidance, such as which sign-in button to use. Don't include credentials or permission to test other hosts. |
5. If **Two-step verification** is shown, configure only a factor supported for your application and test account. See Multifactor authentication.
6. Check that the account and application URLs match the authorized assessment.

[![Screenshot of the username-and-password form with identity provider and two-step verification selectors, a sample account and sign-in URL, and the password value covered.](media/web-app-pen-test-agent-authentication.png)](media/web-app-pen-test-agent-authentication.png#lightbox)

This example uses the **Username and password** label. The **Identity provider** and **Two-step verification** selectors aren't expanded. The password value is covered. The screenshot ends after **Sign-in URL**; the verification-page field is below the visible area.

A protected verification page helps check access. Reaching a public page or receiving an HTTP success response doesn't by itself establish that the agent is signed in as the intended account.

#### Use session cookies

1. Sign in to the authorized application with a dedicated test account.
2. Use your organization's approved process to obtain the application's session cookie.
3. Select **Session cookies** and enter the cookie in the designated field. Where the form accepts cookie-header values, use `name=value; name2=value2`, not a screenshot or a full HTTP request.
4. If available, provide a protected **Page to verify successful sign-in** and any nonsecret guidance needed to verify access.
5. Confirm that the cookie belongs to the intended application and account and is still valid when the session starts.

Treat cookies like credentials. An expired or revoked cookie doesn't provide authenticated coverage. Don't assume that supplying a cookie enables automatic renewal.

#### Multifactor authentication

Multifactor authentication (MFA), including supported time-based one-time password (TOTP) scenarios, depends on the application's sign-in flow, account policy, and enabled preview configuration. Confirm support for the required factor before starting.

Use only the designated **Two-step verification** controls where available. An authenticator setup key or QR code is a long-lived secret, not a current verification code. Supply one only through a designated control when that automation is explicitly approved for a dedicated test account.

Don't assume support for push approval, number matching, passkeys, hardware keys, CAPTCHA, or device-compliance requirements. Don't disable security controls to make a test run. If the required challenge can't be completed through a supported flow, resolve access with your administrator before proceeding.

#### Verify authenticated access

After starting the session, check session activity to confirm that sign-in succeeded as the intended test account and that protected application areas were reached. Starting a session or submitting credentials doesn't prove successful authentication.

If sign-in fails or a session cookie expires, resolve the access issue before interpreting authenticated coverage. Don't treat unassessed protected areas as having passed the assessment.

## Validate code-scanning findings

Use the same **Run web pen test** playbook with code-scanning findings from [Codename MDASH](/en-us/security-exposure-management/ai-code-security-overview) as input to focus testing on suspected code weaknesses. You don't need a separate validation playbook.

Before using this input, confirm that you have permission to read the findings and associated exposure information, and that they correspond to the application you're authorized to test.

1. Start a Run web pen test session and enable the optional code-scanning input.
2. Select the relevant repository and findings where prompted.
3. Review the selection and narrow it to the issues relevant to the assessment. Use the **Severity** and **Confidence** filters to refine the findings.

    [![Screenshot of code-scanning inputs showing repository selection and Severity and Confidence filters, with the repository name redacted.](media/web-app-pen-test-agent-code-scanning-inputs.png)](media/web-app-pen-test-agent-code-scanning-inputs.png#lightbox)
4. Check that the selected findings and target refer to the same application before starting.

Review the resulting exploit-validation evidence alongside the original code findings. A finding that wasn't reproduced in this session isn't proof that the source-code issue is fixed or harmless.

For both testing scenarios, follow the plan-review, monitoring, and results-review guidance below.

## Review the plan before active testing

The agent performs discovery and prepares a penetration-testing plan. Review the proposed plan before authorizing active vulnerability testing.

1. Open the session and review the discovery activity and proposed plan.

    [![Screenshot of a plan marked Needs review, showing scope, authentication, proposed testing limits, and response options. The target URL and custom header value are redacted.](media/web-app-pen-test-agent-review-plan.png)](media/web-app-pen-test-agent-review-plan.png#lightbox)

    This example shows a plan awaiting review. Its stated testing limits describe that plan, not product-wide guarantees.
2. Check that the target, application areas, test categories, and account match the approved assessment.
3. Check any access failures or assumptions. Resolve issues that would make the plan incomplete or outside your authorization.
4. Respond to the plan approval request only when you're satisfied that the proposed testing is authorized.
5. Review any later requests for input or action approval before allowing the work to proceed.

For the shared approval workflow, see [Approve, reject, or stop agentic work](agentic-security-supervise-work).

## Monitor the assessment

Open the session from **Perception** &gt; **Sessions**. Review the activity, task status, inputs, and outputs as the assessment progresses. For the page layout, see [Work with a session](agentic-security-session-details).

During the assessment:

- Monitor application health independently of the session status.
- Check for sign-in failures, unreachable application areas, expired session cookies, blocked requests, and requests for input.
- Compare activity with the authorized target and testing window.
- Use the agreed stop procedure if testing affects the application or no longer matches the authorization.

The session page provides a stop workflow. See [Stop a session](agentic-security-supervise-work#stop-a-session). Stopping doesn't undo requests already sent or application changes already made; coordinate any recovery with the application owner.

## Review the results

Open the session and select a report under **Outputs**. You can view the file in the session or use **Download** to save an output. Handle reports as sensitive security-assessment material.

The primary output is the **Web Vulnerability Report**. Source-informed testing can also produce an **Exploit Validation Report** that relates testing evidence to the selected code-scanning findings.

[![Screenshot of the Web Vulnerability Report PDF open in a session, showing an overview and findings by severity alongside the session outputs. The target domain and URL are redacted.](media/web-app-pen-test-agent-vulnerability-report.png)](media/web-app-pen-test-agent-vulnerability-report.png#lightbox)

[![Screenshot of the Exploit Validation Report showing selected leads, confirmed findings, filters, and per-finding validation status. File paths and repository names are redacted.](media/web-app-pen-test-agent-exploit-validation-report.png)](media/web-app-pen-test-agent-exploit-validation-report.png#lightbox)

These examples show results from one assessment, not guaranteed findings or coverage.

Reports can include affected assets, severity and validation status, proof-of-concept evidence, reproduction steps, verification commands, and remediation recommendations. The available evidence depends on what the session completed.

Review each report in this order:

1. **Check scope and completion.** Confirm which target, account, and tests were used. Identify failed tasks, access limitations, and application areas that weren't assessed.
2. **Inspect the evidence.** Review the affected endpoint, observed behavior, and reproduction details. Don't treat a severity or validation label alone as proof.
3. **Evaluate impact in context.** Work with the application owner to assess the affected data, users, permissions, and business workflows.
4. **Review suggested remediation.** Check recommendations for accuracy and applicability before changing the application.
5. **Record follow-up.** Link the report and relevant evidence to your existing remediation process, with access limited to authorized reviewers.

Important

Outputs are AI-generated and can be incorrect or incomplete. A completed session or a report with no findings doesn't establish that the application is secure. Interpret results within the access, tests, and evidence available to that session.

Only run reproduction or verification commands with separate authorization for the target and action. Reproducing a finding can itself affect the application.

## Mitigate weaknesses with configuration changes

Use **Protect web app** to assess an application and plan remediation for validated findings. The playbook runs the Web App Pen Test Agent first, followed by the Web App Risk Reduction Agent. The second agent uses the findings and their supporting HTTP requests, responses, observations, and context to recommend containment and permanent fixes.

The playbook provides remediation guidance and supports approval-based execution of eligible Azure Front Door WAF policy changes. Recommendations for application code, configuration, deployment pipelines, and dependencies require separate review and implementation.

Before starting, ask the administrator to complete [Protect web app setup and Azure access](web-app-pen-test-agent-setup#step-6-set-up-protect-web-app-optional). Permission to run a session isn't permission to change Azure resources.

### Start a Protect web app session

1. In the [Microsoft Defender portal](https://security.microsoft.com), go to **Perception** &gt; **Sessions**.
2. Select **New session**.
3. Select **Protect web app** and review the playbook description.
4. Select the approved, verified web application target for the penetration test.
5. Check that the target and assessment scope match the authorization and that the approved testing window and monitoring are in place.
6. Select **Start session**.

The Web App Pen Test Agent performs discovery and testing before remediation planning begins. A penetration test can take more than an hour, depending on the application.

### Review the testing and remediation plans

Follow Review the plan before active testing for the penetration-testing phase.

The Web App Risk Reduction Agent then processes the validated findings. It might ask you to clarify application context or choose a preferred remediation type, such as WAF-only mitigation. Review the proposed approach and answer only within your authorization.

Important

Answering a planning question doesn't approve a resource change. Review each proposed Azure Front Door WAF policy change and its required permissions before responding to an execution approval request.

### Monitor remediation planning

Open the session from **Perception** &gt; **Sessions** and review its activity, status, and requests for input. Continue to monitor the application during testing.

Remediation planning processes findings in batches and can take several minutes. Review requests for clarification or approval before allowing the work to proceed. Use the shared [approval and stop workflow](agentic-security-supervise-work) when needed.

### Review remediation results

Open the session and select a report under **Outputs**. Review the evidence and recommendations before making changes.

| Output | What to review |
| --- | --- |
| **Web Vulnerability Report - Assessment & Remediation** (PDF and Markdown) | The original penetration-test report with its overview, severity summary, and findings retained. Each finding's remediation section is expanded with containment and permanent-fix guidance. |
| Detailed remediation guide (PDF and Markdown) | Full implementation steps, settings, code snippets, WAF procedures, prerequisites, verification checks, and rollback guidance. Read this guide before implementing a recommendation. |
| ZIP bundle | The report, detailed guide, and machine-readable JSON. Keep the folder layout intact so links between the files continue to work. |
| Remediation notes in the report | Shared prerequisites and Azure Front Door WAF guidance. |

For each finding, review:

1. **WAF applicability.** Check whether a WAF rule applies and why. Where applicable, review the portal steps and rule JSON at the first finding that uses the rule.
2. **Short-term containment.** Review any immediate containment recommendation, such as revoking sessions or rotating exposed credentials. This guidance is included when useful.
3. **Permanent fix.** Check the proposed root-cause change, its owner and location, and the confirmation check. A protective WAF rule isn't a substitute for fixing the underlying weakness.
4. **Shared fixes.** Check which other findings the same change addresses so implementation work isn't duplicated.
5. **Implementation guide.** Follow the link to the full procedure, code, WAF JSON, and Microsoft Learn references. Review verification and rollback instructions before implementation.

Ask follow-up questions in the session if a finding, permanent fix, or WAF recommendation is unclear. Treat these outputs as sensitive assessment material and apply the same evidence-review cautions as for a penetration-test report.

### Review WAF guidance before applying changes

WAF guidance describes whether a protective rule is appropriate and ready to apply. These rules mitigate exposure; they aren't the temporary assessment-traffic exception described in [setup](web-app-pen-test-agent-setup#optional-waf-exception-for-assessment-traffic).

| Label | Meaning and next action |
| --- | --- |
| **Not applicable** | A WAF isn't the right control for the finding. Review the stated reason and the permanent fix. |
| **Conditional; manual** | A rule is recommended if Azure Front Door protects the host. Review and apply it through the portal procedure in the report under your change-approval process. |
| **Draft; review linked blockers** | A rule has been authored but isn't ready to apply. Resolve the linked blockers, such as missing evidence of the attack request. |
| **Needs evidence** | Wait for a confirmed malicious request pattern before making a WAF change. |
| **Log first (does not block)** | The initial rule logs matches without blocking them. Review WAF logs for both attack traffic and legitimate-use matches before a separately approved switch to **Block**. |

Before approving an eligible policy change, confirm the target policy, expected effect, required Azure permissions, verification checks, and rollback procedure with the application and WAF owners. Resource inspection with **Reader** access doesn't grant permission to modify a WAF policy.

Follow the report's verification checks after an approved change. A recommendation, an approval, or a log-only rule doesn't establish that an exploit is blocked or that the underlying issue is fixed. Rollback guidance isn't an automatic rollback guarantee.

## Troubleshoot a session

| Issue | What to do |
| --- | --- |
| The target isn't selectable | Ask the administrator to check [approved targets and verification](web-app-pen-test-agent-setup#step-3-add-target-domains). |
| A subdomain can't be selected, or **Include subdomains** is unavailable | Ask the administrator to review the saved target's subdomain configuration. Session inputs can't expand administrator approval. |
| A required scope restriction can't be maintained | Don't run against that environment. Apply an application-side restriction or use an isolated test environment. |
| The application can't be reached | Check internet reachability, redirects, WAF rules, and the matching custom header with the application owner. |
| Sign-in fails | Check the test account, sign-in URL, protected verification page, and supported identity-provider and MFA flow. Don't interpret unauthenticated results as authenticated coverage. |
| A session cookie stops working | Check expiration, revocation, and whether it belongs to the intended application and account. Use fresh authorized credentials for another attempt; don't assume automatic renewal. |
| The session is waiting for input | Open the session, review the request, and respond only within the approved assessment scope. |
| Some tests fail or the report is incomplete | Review failed tasks and access limitations before drawing conclusions. Resolve the cause before planning another assessment. |
| The application becomes unhealthy | Use the agreed stop procedure, notify the application owner, and investigate before starting another test. |

## After the assessment

Revoke temporary test sessions and rotate or remove temporary credentials according to your organization's process. Remove temporary network exceptions when the testing window closes. Keep reports and any authentication-related evidence restricted to authorized reviewers.