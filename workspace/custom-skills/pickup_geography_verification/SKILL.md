# Verify Pickup Geography Before Stating It

## Check the official source first

- Open the store branch official page or the mall official floor guide with `browser.open` before you name a station, a floor or a building for a pickup.

- Read the nearest station, the floor and the department name from that official page and use only those values in the route.

- Use `map.navigation` for travel times and legs after the station and the building are confirmed and never estimate a leg from an unconfirmed station.

- Leave a station, floor or building unstated when the official page does not name it and say plainly which detail is still unconfirmed.

## Separate names that look alike

- Treat two buildings in the same town as different places even when their names sound alike and check the building name on the official page before you state it.

- Treat two stations with similar names as different stations and check the line and the station name on the official page before you state either one.

- Check the branch address against the official page when a mall, a department store or a chain has more than one branch in the same area.

- Use the station the user stated when your inferred station differs from it and ask the user before you replace a station they named.

## State only what the source confirms

- Name the source beside each station, floor and building you state so the user can see where the detail came from.

- Keep a corrected station, floor or building in the plan after the user corrects it and use the corrected value in every later leg that touches that stop.

- Rebuild every leg that used a wrong station or building after a correction instead of fixing only the line that named it.

- Use [Circuit Day Check-In](~/workspace/custom-skills/circuit_day_checkin/SKILL.md) for the ordered stop list once the geography is confirmed and keep the stop order the user set.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Google Maps](https://maps.google.com/) for confirming which building a branch sits in and which station sits nearest to it. Carry the exact branch name and address into the browser task and verify the station name, the building name and the floor there.

## Alternatives for better results

- Ask the user to confirm the nearest station from the physical store page or a receipt when no official page names it.

- Offer the route with the store name and address only when the floor or the station is still unconfirmed instead of guessing either one.

- Check the official page again near the pickup day when the first read was blocked instead of carrying an earlier guess forward.
