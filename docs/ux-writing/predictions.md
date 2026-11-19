# Predictions: rewriting Intent-Based Segments

I wrote the UX copy for the revamped feature, from the first-run screen to the analysis view.

## Requirement

Intent-Based Segments (IBS) helped marketers predict a High, Medium, or Low propensity for a user segment to reach a defined goal in a set period. Adoption was low for two reasons:

- Segments were static. They did not change when a user's propensity changed.
- The factors behind a prediction were not disclosed, which left users with little transparency and little trust in the feature.

The revamp made the feature simpler to reach. Users could set up templated predictions, view active predictions and their driving factors, and see every engagement that used a prediction. The model also recurred, so it refreshed the segment at regular intervals.

## Outcome

After launch, customers filled out a feedback form, and their customer success manager passed the responses on to me. The feedback was positive. Customers said the experience was intuitive and user friendly, and that it helped them move through their functions and processes. That feedback covered the whole experience, which the copy, the design, and the product changes shaped together.

## Before the revamp

These three screens show the original feature before the revamp:

<figure markdown>
  ![The Segments list before the revamp](../assets/ux/ibs-before-list.png)
  <figcaption>The Segments list before the revamp</figcaption>
</figure>
<figure markdown>
  ![The goal form before the revamp](../assets/ux/ibs-before-goal.png)
  <figcaption>The goal form before the revamp</figcaption>
</figure>
<figure markdown>
  ![The goals page before the revamp, with results grouped as Most likely, Moderately likely, and Least likely](../assets/ux/ibs-before-goals-page.png)
  <figcaption>The goals page before the revamp, with results grouped as Most likely, Moderately likely, and Least likely</figcaption>
</figure>
## After the revamp

The revamp touched six areas, from the first-run screen to the reasoning dialogs:

### First-run experience

The first-run screen told users what predictions were and how they could use them to improve their marketing. I wrote *likelihoods* in place of *propensity*, because it was more relatable and depended less on jargon.

The screen had two blocks of copy. The first defined predictions in plain language and ended with the next step. The second gave three benefits, each in a short line.

The final copy read:

> **Optimize your engagement strategy with predictions**
>
> **What are predictions?**
>
> Predictions analyze a user's past behavior to determine how likely they are to perform specific events in the future. Users are then sorted into Low, Medium, and High likelihoods. Define goal and target segment to get started.
>
> **Get Started**
>
> **Use predictions to boost your conversions**
>
> With predictions, you can tailor engagements for your users based on their likelihood. This not only improves your conversion rate, but helps you manage churn ahead of time.
>
> - Predict likelihood of users to perform events in the future
> - Engage with users based on likelihood to increase conversions
> - Maximize ROI of marketing campaigns
>
> **How Predictions Work**

<figure markdown>
  ![The first-run screen for Predictions](../assets/ux/pred-first-run.png)
  <figcaption>The first-run screen for Predictions</figcaption>
</figure>
### Templated predictions

A set of templated predictions covered common business goals: *Conversions*, *New User Retention*, *Retention*, and *Uninstalls*. Each came with a predefined segment, so users could set one up without defining a goal and a segment first. Each card had a one-line description that began with the same verb phrase, so users could compare the four at a glance.

Three of the four card descriptions read:

> **Conversions**
> Predict users who are highly likely to perform a desired goal
>
> **Retention**
> Predict users who are highly likely to engage with the app over time
>
> **Uninstalls**
> Predict users who are highly likely to uninstall the app

<figure markdown>
  ![Templated predictions on the Predictions page](../assets/ux/pred-templated.png)
  <figcaption>Templated predictions on the Predictions page</figcaption>
</figure>
### Create prediction

The step names were *Add basic details*, *Set a goal*, and *Define a segment*. They told users what went into a prediction before they began.

The first step also told users that the prediction name became a user property with the same name. That helped them choose a suitable name at that point, and find the property or build a segment from it later.

The helper text on the first step read:

> Name and describe this prediction. A user property with this name will be created to reflect user's latest likelihood.

<figure markdown>
  ![The Create prediction modal, step 1](../assets/ux/pred-create-details.png)
  <figcaption>The Create prediction modal, step 1</figcaption>
</figure>
The next two steps used parallel headings, *Likelihoods are predicted for the following goal* and *Likelihoods are predicted for the following segment*.

<figure markdown>
  ![The Create prediction modal, step 2](../assets/ux/pred-create-goal.png)
  <figcaption>The Create prediction modal, step 2</figcaption>
</figure>
<figure markdown>
  ![The Create prediction modal, step 3](../assets/ux/pred-create-segment.png)
  <figcaption>The Create prediction modal, step 3</figcaption>
</figure>
### Processing state

Soon after a user created a prediction, they saw a processing screen until the analysis was ready. The copy stated the maximum wait and restated the benefits of predictions for a marketer.

The heading and description read:

> **Processing your prediction**
> It can take up to 24 hours to get a prediction. Until it's ready, explore these resources to understand how Predictions work.

Two buttons, **Read More** and **Watch Tutorial**, led to learning resources. Three short lines under them covered the purpose of predictions: running targeted and more efficient campaigns, identifying high-likelihood users to optimize marketing spend, and reducing churn while improving conversions.

<figure markdown>
  ![The processing screen](../assets/ux/pred-processing.png)
  <figcaption>The processing screen</figcaption>
</figure>
### Analysis

Each section of the analysis screen had a name and a short description.

The copy for each section read:

| Section | Description |
|---|---|
| **User Likelihoods** | Target segment is split into High, Medium, and Low based on likelihood of performing the goal defined in prediction setup. Likelihoods are calculated for the selected date range. |
| **Engagements Using This Prediction** | Compare conversions from target group with a control group to understand prediction impact. |
| **User Distribution** | Distribution of users based on likelihood |
| **Users Transitions** | Percentage of users who moved between likelihoods |

The control group comparison read *Compared to Control Group*, next to the percentage. I wrote it to hold up when the difference was 0 or negative. A label that worked only for positive numbers would have misled users in those cases.

<figure markdown>
  ![The Analysis tab](../assets/ux/pred-analysis.png)
  <figcaption>The Analysis tab</figcaption>
</figure>
Chart tooltips repeated the same plain terms. A tooltip on the distribution chart read:

> **Medium Likelihood**
> Wed, Jul 24, 2024
> Users with medium likelihood to convert

On the transitions chart, a tooltip named both ends of the move, for example *Medium → Low Likelihood*.

<figure markdown>
  ![Chart tooltips on the Analysis tab](../assets/ux/pred-tooltips.png)
  <figcaption>Chart tooltips on the Analysis tab</figcaption>
</figure>
### Showing what drives a prediction

The original feature hid the factors behind its results. Users saw a segment but not why a user landed in it, so they had little reason to trust it. The new screens showed the reasoning, in language a marketer could read and use.

#### Definition tab

The *Definition* tab was the summary of a prediction. It showed the *Model Accuracy*, a description, who created the prediction, when it started running, its ID, and when it was last refreshed.

I showed accuracy as a word, such as *Excellent*, because a label told a marketer whether to rely on the prediction faster than a percentage did. The exact figure was one click away under **View Reasoning**.

The *Prediction setup* section carried the description *Goal and target segment defined by you when creating this prediction*. *Defined by you* told users that the setup was their own choice, and that the model worked from it. The section then repeated the headings from the creation flow, *Likelihoods are predicted for the following goal* and *Likelihoods are predicted for the following segment*, so users recognized their own setup.

<figure markdown>
  ![The Definition tab with Prediction setup](../assets/ux/pred-definition.png)
  <figcaption>The Definition tab with Prediction setup</figcaption>
</figure>
#### Prediction Reasoning: Rules

The Prediction Reasoning dialog opened with the accuracy as a word, *Good*, and a banner that gave the figure and said what to do about it. In the design, `{{87%}}` marked a value that the product supplied.

The banner read:

> Prediction model is `{{87%}}` accurate. To improve accuracy, edit prediction by adding more intelligence.

The banner did two jobs. It gave the number, and it gave the next step, so a user who saw a low figure was not left without a way forward.

The *Rules* tab was titled *Rules generated for this prediction*. A **High**, **Medium**, and **Low** filter above the list let users see the rules for one likelihood at a time. Each rule had a *Significance* label, *Major*, *Moderate*, or *Minor*, and a *Users* count. Rules used the event names from the user's own data, such as *Product Viewed* and *Total Charged*, so they read as the user's own events and not as model output.

<figure markdown>
  ![The Prediction Reasoning dialog, Rules tab](../assets/ux/pred-reasoning-rules.png)
  <figcaption>The Prediction Reasoning dialog, Rules tab</figcaption>
</figure>
#### Prediction Reasoning: Features

The *Features* tab explained the same prediction in another way. Under *Recency and frequency of events*, each feature showed a typical value for High, Medium, and Low users, written as everyday phrases: *5 days ago*, *80 times*, *1 time*, *0 times*. A user could read across a row and see how a high-likelihood user differed from a low-likelihood one, without reading a rule.

<figure markdown>
  ![The Prediction Reasoning dialog, Features tab](../assets/ux/pred-reasoning-features.png)
  <figcaption>The Prediction Reasoning dialog, Features tab</figcaption>
</figure>
#### Create engagement

Users reached the *Create engagement* dialog from **Engage** on a likelihood, and it was where a prediction became a campaign. The left side told users what they were about to target and who they could reach:

- *Engage users from prediction rule* summarized the selected rules by significance, for example *3x Major*, *1x Moderate*, and *1x Minor*, so users could check the selection before they continued.
- *Reachable users* showed the total, then the count on each channel as a fraction of that total, for example *3,980 / 8,277* with a percentage. Users could see which channels reached most of their audience before they chose one.

The right side listed channels in four groups, *Orchestration*, *Mobile*, *Web*, and *Direct-to-user*. The buttons were **Cancel** and **Continue**.

<figure markdown>
  ![The Create engagement dialog](../assets/ux/pred-create-engagement.png)
  <figcaption>The Create engagement dialog</figcaption>
</figure>