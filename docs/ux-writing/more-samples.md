# More samples

This page collects three shorter samples: One-click Unsubscribe, a restricted-page warning, and a first-run empty state.

## One-click Unsubscribe {#one-click-unsubscribe}

This sample covers the copy for a toggle that helped email senders comply with new Google and Yahoo requirements.

### Requirement

Google and Yahoo introduced new requirements for bulk email senders. CleverTap's email channel needed to let users insert an unsubscribe button in their email headers. Recipients could then opt out of all promotional emails in one click, without scrolling to an unsubscribe link at the bottom of the email and choosing their preferences.

### Copy decisions

The feature was a new toggle in the *Advanced Setup* tab of the email settings. The flow had three steps:

1. The user turned on **One-click Unsubscribe**.
2. A confirmation modal explained the impact on running, scheduled, and draft engagements.
3. A snackbar confirmed that the feature was enabled.

The supporting copy under the toggle did three jobs. It explained the purpose of the feature, it said that enabling it kept the sender compliant with Google and Yahoo's policies, and it named the risk of non-compliance, specifically the effect on spam rates.

The feature depended on the email service provider that the user had configured. A disclaimer told users that up front, which mattered most for first-time users.

The confirmation modal appeared when the user turned the toggle on or off, which prevented unnecessary API calls. Its copy told users what the action would and would not affect, so they could make an informed decision.

The toggle description read:

> **One-click Unsubscribe** *New*
>
> Give users the option to unsubscribe from emails in one click. Google and Yahoo now require bulk senders to add a One-click Unsubscribe link to email headers. Your email service provider must support One-click Unsubscribe for this to work. An easy opt-out can reduce spam rates and improve sender reputation.

The confirmation modal read:

> **Enable One-click Unsubscribe on emails?**
>
> This action will add an unsubscribe link to your email headers. It will impact running, scheduled, and draft engagements. Emails already sent won't be impacted.
>
> **Cancel** **Enable**

The snackbar read:

> One-click Unsubscribe enabled

<figure markdown>
  ![The One-click Unsubscribe toggle in Advanced Setup](../assets/ux/unsub-1-toggle.png)
  <figcaption>The One-click Unsubscribe toggle in Advanced Setup</figcaption>
</figure>
<figure markdown>
  ![The confirmation modal](../assets/ux/unsub-2-modal.png)
  <figcaption>The confirmation modal</figcaption>
</figure>
<figure markdown>
  ![The confirmation message](../assets/ux/unsub-3-confirmation.png)
  <figcaption>The confirmation message</figcaption>
</figure>
## Warning on a restricted page {#restricted-page}

This sample covers the screen that appeared when users opened a page before they finished integration.

### Requirement

Until users finished integration, which meant sending their data to CleverTap, they could not use the dashboard. Customer feedback showed a need for partial access, particularly to *Settings*, so that users could check requirements that made integration easier.

The design challenge was to let users move through the sections they could reach, and to give clear feedback when they tried to open a restricted one.

### Copy decisions

When a user tried to open a restricted page, a screen explained why they could not see what they expected and nudged them to finish integration. A contextual button helped them fix the problem, and it took them back to where they left off in the integration flow.

The screen read:

> **You can't access this yet**
>
> Certain pages on your dashboard are restricted until integration is complete.
>
> **Complete Integration**

<figure markdown>
  ![The restricted page screen](../assets/ux/restricted-page.png)
  <figcaption>The restricted page screen</figcaption>
</figure>
## First-run experience and empty state {#first-run-experience-and-empty-state}

This sample covers the empty state of the TikTok remarketing channel.

### Requirement

TikTok was introduced as a remarketing channel. Users could export segments from CleverTap to their TikTok ad account and run targeted campaigns. Users started with no connected TikTok accounts, so the empty state was also their first-run experience.

### Copy decisions

The copy aimed to do three things:

- Explain the benefits of connecting a TikTok ad account.
- Make clear how remarketing campaigns differ from other campaign types, such as email, SMS, and WhatsApp.
- Help users who were new to remarketing understand that ad targeting differs from direct messaging.

**How it Works** opened the documentation. **Connect Account** started authentication through TikTok's API.

The empty state read:

> **Reach your users on TikTok**
>
> Connect your account to export user data to TikTok. This lets you show ads to your users based on their interests and behaviour.
>
> **Connect Account** **How it Works**

<figure markdown>
  ![The TikTok empty state in Remarketing settings](../assets/ux/tiktok-empty-state.png)
  <figcaption>The TikTok empty state in Remarketing settings</figcaption>
</figure>