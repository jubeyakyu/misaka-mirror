# Re-derive Lottery Win Counts Before Planning

## Rebuild the count from primary sources

- Rebuild the win list from the user words, win messages and screenshots in the current conversation before you state a total.

- Use the application number as the key for each win and keep a win only when its application number or its win message names it.

- Treat a summary, a memory note or an earlier total as a hint to check and never as the count itself.

- Ask the user for the missing application number or win message when a win has neither and keep that win out of the total until it arrives.

## Keep each win separate

- List each win on its own line with its store, its title, its purchase window and its form.

- Keep two wins at the same store as two separate lines and never merge them into one stop or one total.

- Mark the form as unconfirmed when the win message does not say whether the item is a box or loose packs and do not assume a box.

- Add the amounts only after the list is complete and show the addition beside the total so the user can check it.

## Present the count and what is still open

- State the total only as the count of the listed wins and name any win you left out and why you left it out.

- Use [Verify Sell Plan Premises First](~/workspace/custom-skills/sell_plan_premises/SKILL.md) before you build a cash plan from the total and use [Circuit Day Check-In](~/workspace/custom-skills/circuit_day_checkin/SKILL.md) before you turn the wins into a route.

- Rebuild the list from scratch when a new win arrives instead of adding one to the old total.

- Name the one unconfirmed form or window that would change the plan and ask about that item first.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to send the win message screenshot when the store and window are unclear and read the screenshot yourself before you count the win.

- Offer the per win list as the plan itself when the total is still uncertain and let the confirmed wins carry the plan.

- Suggest checking the ticket or entry page for the form when a win message leaves the form unclear.
