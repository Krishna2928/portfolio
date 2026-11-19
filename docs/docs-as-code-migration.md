# Docs-as-code migration

I led the migration of CleverTap's user and developer documentation from ReadMe to ReadMe MDX, which covered more than 3,000 pages, and I designed the GitHub workflow behind it. This page covers the context, the workflow, the problems that surfaced after launch, and how I fixed them.

## Context

ReadMe moved projects to a new version, [ReadMe Refactored](https://docs.readme.com/main/changelog/readme-refactored), which used MDX and added a two-way GitHub sync. ReadMe required the upgrade, so we migrated more than 3,000 pages across staging and production.

The migration changed how the team worked. Documentation changes became pull requests, and review history lived in GitHub.

## Migration

The migration had three stages:

1. I exported all of the documentation.
2. We ran the migration in ReadMe, which converted the content to MDX.
3. I fixed the errors that the migration left behind.

About 800 of the 3,000+ pages had errors after the migration. I fixed them by hand, one by one, using ReadMe's Linter.

I scheduled the cleanup for weekends. On staging, nobody was working in the stack on weekends, and on production, fewer businesses read documentation on weekends. I fixed staging over one weekend and production over the next, working about 8 hours on each day.

## Goals

The new workflow had to meet three goals:

- Let readers suggest edits to the documentation.
- Sync approved changes to production automatically.
- Keep internal work in progress out of the public repository.

## Workflow

I designed the workflow with engineers. Staging and production each had a GitHub repository that synced with the matching ReadMe environment. The production repository was public, and work in progress stayed on the staging side.

<figure markdown>
  ![The docs-as-code workflow, from a writer's edit to the production repository, and from a reader's suggested edit back to staging](assets/docs/migration-workflow.png)
  <figcaption>The docs-as-code workflow, from a writer's edit to the production repository, and from a reader's suggested edit back to staging</figcaption>
</figure>

An internal change followed these steps:

1. The writer created a branch from the develop branch and edited the MDX files.
2. The writer opened a pull request to the staging develop branch.
3. A reviewer approved the pull request.
4. The change merged, and GitHub Actions synced it to the production repository.

Two supporting pieces kept the workflow stable:

- An `order.yaml` file in each directory controlled the order of pages in the navigation.
- I wrote the GitHub Actions with AI assistance, and a developer verified, cleaned, and polished them before they went live.

## Suggested edits

Because the production repository was public, readers could suggest edits there. A suggested edit arrived as a pull request on the production repository. The change was then backported to the develop branch on staging, so the two repositories stayed aligned.

## Problems after launch

Once the workflow was live, new problems surfaced. I troubleshot each one as it appeared:

- I fixed the GitHub Actions whenever a change broke the sync.
- I edited the `order.yaml` files whenever the navigation broke.
- I resolved a slug conflict, which is the problem that stood out most.

For the slug conflict, ReadMe refused to save a document and showed no error. To work around it, I duplicated the document and changed the slug on both the original and the duplicate. The change did not sync cleanly, and it produced a merge conflict in Git. I backported the document from production to staging and ran the flow again, which cleared the conflict.

## My role

I led the migration, fixed the post-migration errors by hand, and designed the workflow with engineers. I wrote the GitHub Actions with AI assistance, and a developer reviewed them. I also owned the day-to-day operation of the workflow, including troubleshooting sync failures and maintaining the `order.yaml` files.

## Outcome

The workflow met all three goals. Readers suggested edits, approved changes reached production without manual publishing, and internal work in progress stayed out of the public repository. Back and forth dropped by 18%, and the drop showed up in JIRA tickets and in the turnaround time for tasks.
