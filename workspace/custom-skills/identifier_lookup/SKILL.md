# Look Up an Identifier Without Guessing

## Search authoritative sources first

- Search Gmail, messages and notifications for the exact identifier name before you offer any number.

- Check the app membership screen, the physical card, a receipt and the official account page for a field labelled with that identifier name.

- Use the format the user already stated, such as a leading letter, to test every string you find against the expected format.

## Reject lookalike strings

- Treat a number from a URL, a query string, a session token, a purchase check ID or a screenshot link as a different kind of value and never as the requested identifier.

- Refuse to offer a lookalike string as a candidate to try in a form when no source labels it as the requested identifier.

- Name the mismatch plainly when a string fails the known format, and keep it out of the answer as a candidate.

## Copy long identifiers exactly

- Never retype a long numeric identifier, such as a webhook ID, a channel ID, an application number or a membership number, by reading it visually from a screenshot or a chat message.

- Copy the identifier from its source, or parse it out of the copied URL or the service response, so no digit passes through visual transcription.

- Check the digit count and the format of the copied value against the source before you send it, test it or build a plan on it.

- Compare the length first when a test returns a not found error or a lookup finds no match, and reopen the source to recopy the value instead of guessing which digit is wrong.

- Keep a webhook URL or any identifier that carries a token in the environment file only, and never echo it in chat or write it into a skill.

## Report what was checked and stop

- List each source you checked and say plainly when the identifier was not found in it.

- Stop after the search instead of guessing a new candidate from an unrelated value.

- Give the workable next step, such as opening the app membership screen or checking a receipt, and name what that step can still unblock.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to open the app membership screen and read the labelled field aloud when mail and messages hold no copy.

- Ask the user to check a recent receipt or the physical card when the app is in maintenance and its screen cannot load.

- Suggest contacting the provider support desk when no authoritative source is reachable and the deadline is near.
