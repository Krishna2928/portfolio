# CleverTap Email add-on

I wrote the copy for three surfaces that introduced a new add-on: the add-on card, the setup modal, and a persistent warning.

CleverTap Email was a white-labelled email provider solution. After users submitted the required details, they received their configuration within three days and gained access to the email marketing features in the add-on. The setup was manual, which shaped all three pieces of copy.

## The card: communicating convenience

The key challenge was to show how easy the add-on was compared with the alternative, which was setting up an email configuration manually.

The card description on the *Change Plan* screen, and the flow around it, did four things:

- It used the phrase *ready-to-use provider configuration* to emphasize an effortless setup.
- It listed what the add-on included, so users knew what to expect.
- It added a *MANUAL* tag that only this add-on had, so users could tell it apart from the others.
- It presented the manual steps in a modal that opened when users selected **Update Plan**, which kept the process transparent.

The card description read:

> Send up to 100,000 emails monthly using CleverTap's ready-to-use email provider configuration. Add-on includes 1 IP address, AMP for Email, Email on Acid, Linked Content, and Liquid Tags.

<figure markdown>
  ![The CleverTap Email card on the Change Plan screen](../assets/ux/addon-card.png)
  <figcaption>The CleverTap Email card on the Change Plan screen</figcaption>
</figure>
## The modal: explaining the manual steps

Because the add-on needed manual setup, users needed the steps as soon as they added it to their plan. A modal opened when they selected **Update Plan**, and it listed three steps.

The first word of each step was a verb. That signaled that the next action was on the user's side. The form and the documentation about IP warmup were both hyperlinked in the modal.

The modal read:

> **CleverTap Email added to plan**
> You must first complete these steps to send emails using CleverTap's ready-to-use provider configuration.
>
> **Next steps**
>
> 1. Submit this form. We have sent it to your email as well.
> 2. Wait 3 business days to receive your email provider configuration.
> 3. Complete IP warmup.

<figure markdown>
  ![The setup steps modal](../assets/ux/addon-modal.png)
  <figcaption>The setup steps modal</figcaption>
</figure>
## The warning: a persistent reminder {#persistent-reminder}

After users selected **OK** in the modal, they still needed a reminder in the interface to submit the form. A warning note appeared on the *Change Plan* screen only after the user added the add-on to their plan, and it linked to the form for quick access.

I worded the note on purpose to cover cases where it did not disappear right after submission. That prevented confusion.

The note read:

> CleverTap Email has been added to your plan. We will send your provider configuration details within 3 business days after you submit this form.

<figure markdown>
  ![The warning note on the Change Plan screen](../assets/ux/addon-warning.png)
  <figcaption>The warning note on the Change Plan screen</figcaption>
</figure>