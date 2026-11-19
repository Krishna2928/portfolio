# Consistent button names

This change came from my own review of the product, not from a ticket. I raised it as a proposal, and it shipped.

## Observation

In *Settings*, users could add multiple configurations under a single provider for channels such as Email, SMS, and WhatsApp. I noticed that the button for adding a configuration had a different name in each channel. The labels were:

| Channel | Button label |
|---|---|
| WhatsApp | + Provider Configuration |
| SMS | + Add Provider |
| Email | + Provider |

*+ Provider* and *+ Add Provider* were both misleading. The user was not adding a provider. The user was setting up a configuration.

<figure markdown>
  ![The button in the WhatsApp, SMS, and Email settings, before the change](../assets/ux/button-naming.png)
  <figcaption>The button in the WhatsApp, SMS, and Email settings, before the change</figcaption>
</figure>
## Solution

I proposed **+ Provider Configuration** for all three channels. The label matched what the user did, it removed the inconsistency, and it reduced the chance of confusion.
