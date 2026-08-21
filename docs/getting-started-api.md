# Getting Started with the API

## Overview

This page explains how to read the documentation on this site. It covers:

- [Prerequisites](#prerequisites)
- [Reading an endpoint definition](#reading-an-endpoint-definition)
- [Using Try the API](#using-try-the-api)

Read the following pages in this order:

1. Getting Started with the API (this page)
2. [API Reference](api-reference.md)
3. [Try the API](api-interactive.md)

## Prerequisites

No account or setup is required to read this site or to run the GET requests on the Try the API page.

A GitHub account and a personal access token are required only if you want to run the create and close requests yourself, using the code examples in the API Reference.

## Reading an endpoint definition

Each entry in the API Reference follows the same shape. Here's what each part means, using [List repository issues](api-reference.md#list-repository-issues) as an example.

- **The method and path** tell you what kind of request to make and where to send it. In `GET https://api.github.com/repos/{owner}/{repo}/issues`, GET means you're asking for information, not changing anything. The parts in curly braces, `{owner}` and `{repo}`, are placeholders that you replace with real values, for example `mkdocs` and `mkdocs`, before you send the request.
- **The example** shows a real, runnable version of that request, with the placeholders filled in and a real authentication header attached.
- **The response** shows what you actually get back: the real data GitHub returns, not a made-up example.

Four request types appear across the reference:

- **GET** requests read data from GitHub. Running one, like [List repository issues](api-reference.md#list-repository-issues), does not change anything on GitHub. You can run these live on the [Try the API](api-interactive.md) page.
- **POST** requests create new data on GitHub. [Create an issue](api-reference.md#create-an-issue) adds a new issue to a real repository. This site documents the request in full, with a working code example, but does not let you run it live from this page.
- **PATCH** requests change data that already exists on GitHub. [Close an issue](api-reference.md#close-an-issue) changes an existing issue's status. Like POST, this is documented with a working code example, but not runnable live from this page.
- Requests that create or change data always require authentication. Requests that only read data do not require authentication, though the [API Reference](api-reference.md#authentication) explains why you should authenticate anyway.

## Using Try the API

The [Try the API](api-interactive.md) page turns the reference into something you can run directly, without opening a terminal or installing anything.

To run a real request:

1. Open **Try the API**. Under the *Issues* heading, you'll see four rows, each showing a colored method badge next to a short summary. Find the first row: a green *GET* badge next to the summary *List repository issues*.
2. Click anywhere on that row. It expands to show a description, a *Parameters* section, and a **Try it out** button.
3. Click **Try it out**. Two empty text fields appear in the *Parameters* section, labeled `owner` and `repo`.
4. Click into the `owner` field and type `mkdocs`. Do the same for the `repo` field.
5. Click **Execute**.
6. Scroll down slightly, below the button. A *Server response* section appears, showing a response code and the actual data GitHub sent back.

A response code of `200` means the request succeeded. Below it, you'll see a real, current list of issues from the `mkdocs/mkdocs` repository, formatted as JSON.

There is nothing further to do with this response. You don't need to copy it, save it, or use it anywhere else. The point of the exercise is what just happened: you triggered a real request yourself, and GitHub answered it live, in front of you. That confirms the documented request behaves exactly as described.

[Create an issue](api-reference.md#create-an-issue) and [Close an issue](api-reference.md#close-an-issue) are fully documented on the same page, but neither has a working **Try it out** button. This is deliberate. Making those requests executable from a public page would let any visitor create or close issues on a real GitHub repository, using nothing but a browser. Read access is safe to hand to anyone. Write access is not, so only the read-only requests are live.
