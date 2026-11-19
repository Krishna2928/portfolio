# Free trial payment step

I wrote the copy for a payment step added to the free trial signup flow.

## Requirement

CleverTap offered a 30-day free trial of its Essentials plan. Removing the payment method step raised signups, but it also raised churn. To address that, a payment details step was added to the signup flow. The aim was to filter out low-intent prospects and improve activation after the trial.

The copy had a hard job. A flow that promised a free trial now asked a billing question, and the copy had to keep users' trust while it did.

## Copy decisions

I made five decisions across the flow:

**The first screen asked for currency and Monthly Active Users (MAU).** Pricing appeared inside the dropdown itself, so the screen needed no separate currency selection label. The choice stayed in context and did not read as an extra question.

**A hint under the dropdown reassured users about cost.** It said the amount applied only once the free trial ended. I added it to close the gap between a flow presented as a "30-day free trial signup" and a screen that immediately asked a billing question and showed pricing.

The hint read:

> This amount will only apply once your free trial ends.

**The payment step showed what users would be charged, and when.** It showed the free trial end date, the prorated amount if the trial ended in the middle of a month, and the full monthly charge from the 1st of the following month. In the design, `[[XX]]` marked an amount that the product supplied.

The summary read:

> **₹0** today

The schedule read:

| Date | Charge |
|---|---|
| Aug 8, 2024 | Free trial ends |
| Aug 9, 2024 | `[[XX]]` for the rest of the month |
| Sep 1, 2024 | `[[XX]]` on the 1st of every month |

A note under the schedule read:

> Taxes will apply.

**I removed placeholders from every field except CVV.** That reduced cognitive load. The CVV field kept a subtle reminder of its three-digit format.

The CVV hint read:

> Enter 3-digit CVV

**Two further notes handled the questions users were likely to ask at this point:**

> To authenticate your card, a refundable fee of ₹1 will apply.

> Your card details will be saved for future transactions as per RBI guidelines.

<figure markdown>
  ![The signup screen and the payment details screen](../assets/ux/trial-signup-screens.png)
  <figcaption>The signup screen and the payment details screen</figcaption>
</figure>