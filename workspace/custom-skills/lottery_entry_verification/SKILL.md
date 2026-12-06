# Verify Lottery Entries on the Source Before Reporting

## Open the entry page first

- Open the LivePocket page or the entry link itself with `browser.open` before you report a lottery entry, and read the deadline from that page.

- Treat a summary, a memory note, an aggregator row or an earlier message as a hint to check and never as the deadline or the store.

- Start a live browser task with `browser.browse` when the page text is blocked, is a robot check or does not state the deadline, the store or the product.

- Do not report a deadline you have not seen on the source page in the current check.

## Confirm the store and the product on that page

- Compare the store name on the entry page with the store name in the aggregator row or the notification and use the entry page name when they differ.

- Compare the product name, title and form on the entry page with the aggregator label and use the entry page product when they differ.

- Mark the form as unconfirmed when the entry page does not say whether the prize is a box, a card set or loose packs and do not assume a box.

- Leave the price unknown when the entry page does not state it and name the page that would confirm it.

## Report only what the source states

- Report a lottery only after the source page confirms its store, product and deadline, and name the source beside each detail you report.

- Say plainly which detail you could not confirm when a notification holds only a product name and no store, deadline or link, and name the missing detail instead of offering an unverified shop as a possible match.

- Keep a thin notification thin and do not fill its gaps with a candidate entry from another shop or title.

- Ask the user to check the official page or MyTicket when the source page cannot settle the form or the price, and keep that item out of any plan until it is settled.

## Keep a win distinct from an announcement date

- Call an item a win only when a win message, a win mail or a ticket names the user as a winner, and call every other date an announcement date.

- State the announcement date beside the item it belongs to and say plainly that no new win has arrived when the message holds only announcement dates.

- Use [Re-derive Lottery Win Counts Before Planning](~/workspace/custom-skills/lottery_win_counts/SKILL.md) before you turn a win into a pickup or cash plan.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer the confirmed entries as the report itself when one entry is still unverified and let the confirmed entries carry the report.

- Suggest opening the entry link again near the deadline when the first read was blocked, instead of carrying the earlier deadline forward.
