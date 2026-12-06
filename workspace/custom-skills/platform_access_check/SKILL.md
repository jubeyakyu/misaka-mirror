# Check Platform Access Before Declaring It Blocked

## Check the device browser first

- Open the platform in the user device browser before you report it blocked or skipped.

- Treat a cloud browser block or a missing login in the cloud browser as a result about that browser only.

- Start a live browser task with `browser.browse` on the device browser when the cloud browser cannot settle the login state.

- Record the surface you used for every platform status you report.

## Name the surface in the report

- Name the browser surface beside each login or block claim you report.

- Say the platform is reachable on the device browser when that browser shows a logged in session.

- Say the platform is blocked on the cloud browser only when the device browser has not been checked yet.

- Keep a platform out of the skipped list until the device browser check is done.

## Report only what the checked surface shows

- Report proposal counts, balances and open items only from the surface you opened.

- Leave a count unknown when the checked surface does not show it and name the screen that would confirm it.

- Correct an earlier blocked claim in the same message when the device browser check overturns it.

- Keep a user only login step to one named tap and do the rest of the platform work yourself.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check the device browser once per platform per sweep and reuse that surface for the rest of the sweep.

- Batch the platform checks into one pass so a single device browser session settles every open platform.

- Suggest a slower route on a confirmed platform when another platform stays blocked on both surfaces.
