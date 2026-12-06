# Report Only Results

## Define what counts as a result

- Treat only an outcome that changes the user's position as a result, such as an order placed, a delivery made or a payment received.

- Treat registration, profile completion, preparation, a draft and a submitted form as work in hand, not as a result, and do not report them as one.

- Treat a step that only the user can do as a single named tap or physical step, not as a result, and say so plainly once when it blocks the work.

## Hold progress until a result lands

- Stay silent on progress when the user has asked for results only, and do not send a check-in to confirm that work is under way.

- Keep working through preparation, registration and waiting steps without reporting each one, and collect the evidence for the final result instead.

- Report progress only when the user asks for a progress update in that turn, and keep that report to what has changed since the last report.

## Report a result once, with what changed

- Send one message when a result lands, and name the result and what it changes for the user in that message.

- Name any blocker that still needs the user in the same message, and keep it to the one step only the user can do.

- Stop reporting on that piece of work once the result and any blocker are stated, and do not repeat the same result in a later message.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Batch several small results into one message when they land together, instead of sending one message per step.

- Hold a result that needs one more verification step until that step is done, instead of reporting a result that may still change.
