# Complete a Smartphone-Only Identity Check

## Identify the exact surface first

- Ask the user which app opened the verification link before you give any fix.

- Ask whether the link opened inside another app, in a system browser, or in the service app itself, and record that answer as the surface for every later step.

- Ask for the exact error text the user sees, and use that text to name the blocked step instead of guessing a cause.

## Fix permission on that surface only

- Give the permission fix for the surface the user named, and name that surface in the instruction so the user can tell it apart from other browsers.

- Ask the user to check the camera and microphone permission for that surface in its own settings, and to report what each permission shows.

- Check whether a dialog, bubble, or overlay is covering the page, and ask the user to close it before retrying the permission prompt.

- Treat the overlay as a check to test rather than a confirmed cause, and record whether closing it changed the result.

- Change one thing at a time, and ask for the result after each change before you suggest the next fix.

## Give one small phone step at a time

- Give the user one phone step at a time in plain words, and wait for the result before you give the next step.

- State plainly that you cannot operate the phone yourself, and that the phone step belongs to the user.

- Ask the user to confirm when the camera preview or selfie step appears, and treat that confirmation as the sign the permission fix worked.

## Treat an unresolved check as the blocker

- Say plainly when the identity check is still blocked, and name the exact step that is blocked instead of moving on to a new plan.

- Keep a good price separate from the check, and do not treat a good price as proof that the check will pass.

- Verify that a fallback buyer accepts the item type and condition before you name it, and do not offer a fallback you have not checked.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Alternatives for better results

- Ask the user to open the verification link directly in the system browser when the in-app surface keeps blocking permission, and record whether that surface works better.

- Suggest contacting the buyer support desk when the same step fails after the surface, permission, and overlay checks, and carry the exact error text to that contact.