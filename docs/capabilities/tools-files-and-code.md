# Files and code

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Muse works on a persistent computer with a workspace, so files, scripts, and projects can survive between conversations instead of starting from zero each time. It can read and organize documents, write and run code, convert formats, inspect archives, build small apps, and keep deliverables in a place you can reopen later.

## What you can ask

- "Organize these downloads into folders by project and list anything duplicated or outdated."
- "Write a Python script that renames these photos by date, test it on copies first, then show me the result."
- "Read this spreadsheet, find the rows that do not add up, and explain the likely cause."
- "Build a small offline calculator web page and save it where I can open it again."
- "Convert this Markdown report to a polished PDF with a table of contents."
- "Compare these two versions of a document and summarize every meaningful change."
- "Set up a project folder with a README, a changelog, and a simple test command."

## How it works

- Describe the outcome, the input files, and where the result should live. Muse inspects the files first, works in the workspace, and runs tests or checks where that makes sense.
- For code, a good loop is: reproduce the problem, make the smallest fix, run the relevant tests, and report what passed, failed, or was not run.
- Long outputs are better saved as files than pasted into chat, so they can be edited, shared, or revisited.

## Limits and approvals

- The computer has finite CPU, memory, and storage; it is a personal workspace, not a public production server.
- Deleting, overwriting, publishing, or sending files outside the workspace should need your explicit approval, especially when the action is hard to reverse.
- Code that works in a test is not automatically safe or correct in production; review security, licences, and real-world data before deploying.
- Never paste passwords, private keys, or recovery codes into chat or into project files.

## Tips

- Keep one obvious home for each project and ask for a README that records how to run it.
- Ask for a dry run or a copy before bulk renames, deletions, or format conversions.
- Name the acceptance test in your request: for example, 'done means the script handles empty files and the tests pass.'

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
