# Circuit Day Check-In

## Lead with the full remaining list

- Start your answer with the numbered list of every remaining stop in order, before any explanation or travel estimate.

- Use [Trip Planning](/opt/muse/skills/trip-planning/SKILL.md) to build the day, and use this skill only to answer a check-in while the day is running.

- Put the fixed anchor time beside its stop in that list, and keep the anchor where the user placed it.

- Name the next stop first in the list and keep it identical to the first item in the full list.

- Give travel estimates only after the full list, and keep each estimate beside the leg it describes.

- Flag an unconfirmed leg after the list and keep the list unchanged.

## Verify each stop before you answer

- Read the agreed day plan in the conversation and in memory before you answer, and rebuild the list from that plan.

- Compare your list stop by stop against the plan, and restore any stop you dropped before you reply.

- Check the order against the plan, and flag any change in order as a change instead of silently reordering.

- Check each stop name, purpose, deadline and closing time against what the user stated, and use the user-stated value when a value differs.

- Ask for the missing stop or time when the plan is unclear, instead of guessing a shorter list.

## Keep each stop and its window separate

- Keep each win, purchase and pickup in its own window, and never merge two windows into one stop.

- State the item, the amount to bring and the documents to bring beside each purchase stop.

- Treat a deadline inside a work block or a closed day as fixed, and move that stop earlier instead of assuming it can wait.

- Distinguish a tight daytime transfer from a slack evening, and name which legs have buffer and which do not.

- Update the anchor in the list when a reservation time changes, and recheck every later stop against the new time.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a shorter route only as an alternative after the full list, and name the stop it drops.

- Suggest moving a stop with a later deadline to another day when the day is overfull, instead of dropping it silently.

- Suggest a buffer cut first at a stop whose task can be done online, and keep the fixed anchor protected.
