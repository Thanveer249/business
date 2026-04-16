# GitHub Copilot – Why You Only See Certain Models (e.g. GPT only)

This guide explains why you may see only a limited set of AI models in GitHub Copilot (such as GPT-4o but not Claude or Google Gemini) and what you can do about it.

---

## Table of Contents

1. [How Copilot Model Access Works](#1-how-copilot-model-access-works)
2. [Reasons You May See a Limited Model List](#2-reasons-you-may-see-a-limited-model-list)
   - [2.1 Your Copilot Plan / Entitlement](#21-your-copilot-plan--entitlement)
   - [2.2 Organization Policy and Admin Controls](#22-organization-policy-and-admin-controls)
   - [2.3 Feature Rollout and Gradual Availability](#23-feature-rollout-and-gradual-availability)
   - [2.4 GitHub.com vs Editor (VS Code / JetBrains) Differences](#24-githubcom-vs-editor-vs-code--jetbrains-differences)
   - [2.5 Region and Geographic Availability](#25-region-and-geographic-availability)
   - [2.6 Enterprise Admin Controls](#26-enterprise-admin-controls)
3. [How to Check Your Plan and Settings](#3-how-to-check-your-plan-and-settings)
   - [3.1 Check Which Copilot Plan You Are On](#31-check-which-copilot-plan-you-are-on)
   - [3.2 Check Organization Settings](#32-check-organization-settings)
   - [3.3 Find the Model Picker on GitHub.com](#33-find-the-model-picker-on-githubcom)
   - [3.4 Find the Model Picker in VS Code](#34-find-the-model-picker-in-vs-code)
4. [Troubleshooting Checklist](#4-troubleshooting-checklist)
5. [Frequently Asked Questions](#5-frequently-asked-questions)

---

## 1. How Copilot Model Access Works

GitHub Copilot is powered by multiple AI models. The model you can use in a given session depends on a combination of factors:

| Factor | Controls |
|---|---|
| **Plan / Entitlement** | Which models your subscription unlocks |
| **Org / Enterprise policy** | Whether an admin has restricted or approved specific models |
| **Feature rollout** | Whether GitHub has enabled the feature for your account/region yet |
| **Editor / Surface** | Some models are only available in specific editors or on GitHub.com |
| **Region** | Some models are not available in all countries |

---

## 2. Reasons You May See a Limited Model List

### 2.1 Your Copilot Plan / Entitlement

GitHub offers several Copilot plans, and **model availability differs between them**:

| Plan | Who qualifies | Typical model access |
|---|---|---|
| **Copilot Free** | All GitHub users (limited usage) | GPT-4o mini (default), limited selections |
| **Copilot Individual** (Pro) | Personal subscribers | GPT-4o, additional models when available |
| **GitHub Education (Copilot for Students)** | Verified students & teachers via GitHub Education | Similar to Individual/Pro – GPT models; non-GPT models depend on current rollout |
| **Copilot Business** | Teams / organizations | GPT-4o + models enabled by org admin |
| **Copilot Enterprise** | Large enterprises | Full model library as permitted by enterprise admin |

> **If you are on GitHub Education**, you receive Copilot Pro benefits. However, access to partner models (Claude by Anthropic, Gemini by Google) is still subject to feature rollout and regional availability at the time you use it. It is not always available to all Education users simultaneously.

### 2.2 Organization Policy and Admin Controls

If your GitHub account is a member of an **organization**, an **org owner or admin** can:

- Allow or block specific AI models.
- Restrict Copilot to certain approved models only.
- Disable the model picker entirely for members.

If you are part of a school organization or a company on Copilot Business/Enterprise, your admin's settings take precedence over your personal preferences.

### 2.3 Feature Rollout and Gradual Availability

GitHub rolls out new models and features **gradually**:

- New models (e.g. Claude 3.5, Gemini) are first available in preview/beta.
- Access is expanded over time by account type, region, and usage patterns.
- Your account may not yet be in the rollout cohort even if you have the right plan.

This means that even if you have a qualifying plan, you may not see a particular model until GitHub extends access to your account.

### 2.4 GitHub.com vs Editor (VS Code / JetBrains) Differences

The **surface** (where you open Copilot) affects which models are shown:

| Surface | Notes |
|---|---|
| **GitHub.com – Copilot Chat** | Model picker is available if your plan/rollout includes it; may show fewer options than VS Code |
| **VS Code – Copilot Chat** | Usually has the most complete model picker; updated most frequently |
| **JetBrains / other IDEs** | Model availability may lag behind VS Code |
| **GitHub Mobile** | Limited model selection |

If you see only GPT models on GitHub.com but want to try others, **try VS Code first** — it often has a broader and more up-to-date model list.

### 2.5 Region and Geographic Availability

Some AI models are **not available in all countries** due to:

- Legal or regulatory requirements.
- Data residency agreements.
- Provider restrictions.

If you are in a region where a partner model (e.g. Claude or Gemini) is not yet supported, it will not appear in your model picker regardless of your plan.

### 2.6 Enterprise Admin Controls

For **Copilot Enterprise** customers, administrators can configure model availability at the enterprise level:

- Enable or disable individual models enterprise-wide.
- Allow organization owners to further restrict or expand within the enterprise policy.
- Audit which models are in use.

Regular organization members and end users cannot override enterprise-level restrictions.

---

## 3. How to Check Your Plan and Settings

### 3.1 Check Which Copilot Plan You Are On

1. Sign in to **GitHub.com**.
2. Click your **profile picture** (top-right) → **Settings**.
3. In the left sidebar, click **Copilot**.
4. The page shows your current plan (Free, Pro/Individual, Business, or Enterprise).
5. If you are on **GitHub Education**, your plan shows as **Copilot Pro (via GitHub Education)** or similar.

### 3.2 Check Organization Settings

If you belong to an organization:

1. Go to the organization's page on GitHub.com (e.g. `github.com/<your-org>`).
2. Click **Settings** (requires org member or owner access).
3. In the sidebar under **Code, planning, and automation**, click **Copilot** → **Policies**.
4. Look for **Model availability** or **Editor model** settings.
5. If a setting is locked, contact your **org owner or admin** to request a change.

### 3.3 Find the Model Picker on GitHub.com

1. Go to **GitHub.com** and open **Copilot Chat** (the chat icon in the top navigation bar, or at `github.com/copilot`).
2. In the chat input area, look for a **model selector** — it is usually a small dropdown or button showing the current model name (e.g. "GPT-4o").
3. Click it to see available models.
4. If only GPT models appear, refer to Section 2 for reasons why.

> **Note:** If you do not see a model picker at all, your plan or org policy may not include this feature yet.

### 3.4 Find the Model Picker in VS Code

1. Open **Visual Studio Code**.
2. Make sure the **GitHub Copilot Chat** extension is installed and up to date.
3. Open the **Copilot Chat** panel (click the Copilot icon in the Activity Bar, or press `Ctrl+Alt+I` / `Cmd+Alt+I` on Mac).
4. At the top of the chat panel, look for the **model name** (e.g. "GPT-4o"). Click it to open the model picker.
5. A list of available models will appear. Select the one you want.

If you see Claude (e.g. "Claude 3.5 Sonnet") or Gemini models listed here but not on GitHub.com, that is expected — VS Code often receives model updates first.

---

## 4. Troubleshooting Checklist

Work through this checklist if you only see GPT models and want to access Claude, Gemini, or other models:

- [ ] **Verify your plan** — Go to GitHub Settings → Copilot and confirm your active plan.
- [ ] **Check you are a verified GitHub Education member** — Visit the GitHub Education page and confirm your student/teacher status is active and not expired.
- [ ] **Try VS Code** — Open Copilot Chat in VS Code and check the model picker; it often has more models than GitHub.com.
- [ ] **Update the Copilot extension** — In VS Code, go to Extensions → GitHub Copilot Chat → ensure you have the latest version.
- [ ] **Check org policy** — If you are in an org, ask the org admin whether additional models have been enabled.
- [ ] **Check region availability** — Confirm that the model you want is available in your country (refer to GitHub's official documentation for the current availability matrix).
- [ ] **Wait for rollout** — If all of the above are correct, the model may simply not be in your rollout cohort yet. New models are gradually expanded; check GitHub's changelog or status page for updates.
- [ ] **Contact GitHub Support** — If none of the above resolves your issue, open a support ticket via GitHub's support portal with your account name and the models you expect to see.

---

## 5. Frequently Asked Questions

**Q: I am on GitHub Education. Why don't I see Claude or Gemini?**

A: GitHub Education provides Copilot Pro benefits, but access to partner models (Claude, Gemini) depends on the current rollout state and regional availability. These models are not guaranteed to appear for all Education users at all times. Try VS Code, and if they are not there either, the feature may not yet be available for your account/region.

**Q: Can I force GitHub to show me more models?**

A: No. Model availability is controlled server-side by GitHub based on your plan, org policy, region, and rollout status. You cannot manually unlock models.

**Q: My friend has the same Education plan and sees Claude. Why don't I?**

A: Rollouts are gradual and can vary by account, region, and cohort. Your account may receive access at a later date even if a friend already has it.

**Q: I see Claude in VS Code but not on GitHub.com. Is that normal?**

A: Yes. VS Code often receives model updates before GitHub.com. This is a known difference between the two surfaces and is expected to converge over time.

**Q: Can my org admin give me access to more models?**

A: Yes. If your organization is on Copilot Business or Enterprise, the org/enterprise admin can enable additional models in the Copilot policy settings. Ask your admin to review and update the model allowlist.

**Q: Where can I see the official list of supported models?**

A: Refer to GitHub's official Copilot documentation (available in GitHub Docs) for the current, up-to-date list of supported models and their availability by plan and region.
