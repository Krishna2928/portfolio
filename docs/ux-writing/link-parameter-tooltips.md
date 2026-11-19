# Link parameter tooltips

I wrote tooltips that told users what a checkbox did before they selected it.

## Requirement

The email channel began to let users add tracking parameters, as key-value pairs, to the links in an email body. There were two kinds:

- **Global link parameters** were defined in *Settings*. Users applied all of them in one click by selecting a checkbox during campaign setup.
- **Custom link parameters** were extra parameters that were not already in *Settings*. Users added them in the campaign itself.

During campaign setup, users needed to understand what each checkbox would do.

## Copy decisions

Each checkbox had a tooltip on the email campaign setup screen. The two tooltips differed in one verb, and that verb carried the meaning:

- **Global link parameters** used *Appends*. The system did the work, and the user could not change the parameters on this screen. They came straight from *Settings*.
- **Custom link parameters** used *Add*. The user had to add the parameters on this screen.

The final copy read:

> **Global link parameters**
> Appends enabled global link parameters from Advanced Setup to links in your email.

> **Custom link parameters**
> Add parameters that will be appended only to links in this campaign.

<figure markdown>
  ![Both tooltips on the email campaign setup screen](../assets/ux/link-parameter-tooltips.png)
  <figcaption>Both tooltips on the email campaign setup screen</figcaption>
</figure>