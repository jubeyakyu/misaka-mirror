# Quote Buyback Prices from the Benchmark Shop

## Confirm the item before you price it

- Confirm the title, volume and edition from the user words or a photo of the box before you quote a price.

- Match the price table row to the same title, volume and edition, and to the table date, before you use its price.

- Do not warn about a reprint or a later edition unless a source shows one exists.

- Use [Verify Sell Plan Premises First](~/workspace/custom-skills/sell_plan_premises/SKILL.md) to check inventory, buyer eligibility and packing before you build a cash plan from a price.

## Quote from the benchmark shop first

- Ask the user which shop is the benchmark when no benchmark is named, and use that shop for later quotes in the same task.

- Quote the benchmark shop price first, and state the shop, the date and the edition beside every price you quote.

- Never present a cheaper shop price as the level for the item, and never use a cheaper shop price to replace a missing benchmark price.

- Report both prices with their shop and date when two sources give different prices for the same item, instead of picking one silently.

## Handle a blocked or missing price table

- Say plainly what you could not open when a price post or page is blocked, and ask the user for a screenshot or photo of the table.

- Read the image yourself and match the row by title, volume and edition before you quote from it.

- Leave the price unknown when the benchmark table is missing, and name the one step that would confirm it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a slower route with a confirmed benchmark price as the base, and treat a higher same day price as upside only.

- Suggest waiting for the benchmark table when the item is not urgent, instead of quoting a price from a cheaper shop.
