# Collecting screens

## Uploaded screenshots
- Read every image; don't sample. Small details (an asterisk, a greyed-out button, a hint under a field) carry requirements.
- File names and timestamps rarely reflect the journey; put screens in flow order and give each an ID.
- If two images show the same screen in different states (empty vs filled, before vs after an error), keep both as separate states of one screen (`SCR-004a`, `SCR-004b`).
- Ask for missing screens when a flow obviously continues beyond what was supplied (a "Next" button with no next screen, a menu item never opened). Record the gap rather than imagining the screen.

## Screen recording
Run `python scripts/extract_screens.py <video> <out_dir>`. It samples one frame per second, keeps a frame whenever at least 0.4% of the screen has changed since the last kept frame (app screens share headers and backgrounds, so real screen changes are often small), numbers the screens and writes contact sheets plus `manifest.json` (with each frame's timestamp).
- Look at the contact sheets first for the overall flow, then read individual frames where detail matters.
- Missed screens (fast clicking)? Rerun with `--fps 2`. Too many near-identical frames (blinking cursor, clock, animations, slow scrolling)? Raise `--change` (e.g. 0.01). Missing a small change like one error line? Lower it (e.g. 0.002).
- Typing in a field often doesn't trigger a scene change; check the frame after submission for the values used and any message shown.
- If the recording has narration, it isn't captured by frames; ask the user for a transcript or notes.

## PDF or slide deck of screens
Run `python scripts/extract_screens.py <file.pdf|.pptx> <out_dir>`. Every page or slide is kept. Read any annotations or callouts on the slides as the author's notes. They are claims about the system, not observations, so label requirements taken only from annotations as Inferred unless the screen itself shows it.

## Live walkthrough in the browser
Use the browser available in the session (load its skill first).
- **Sign-in:** the user signs in themselves; never type their credentials. Ask for each role's account if roles matter, and have the user switch.
- **Read-only on real systems.** Explore by navigating, opening menus, tabs, dialogs and filters. Do not submit, save, approve, delete, send, import or pay on a production or live system. You may open a form and trigger client-side validation (e.g. leave a required field empty and move focus) only if it doesn't submit. On a clearly test/staging environment with test data, and with the user's agreement, completing flows is fine and shows much more (confirmations, status changes, emails).
- **Capture both pixels and text.** Take a screenshot of each screen and state, and also read the page's text/structure for exact labels, options in dropdowns, column names and hidden-by-scroll content. Exact text matters for acceptance criteria.
- **Plan coverage before clicking:** list the top-level menu, then visit each item; for each screen, record its URL path (helpful for navigation and permission notes). Note which items appear disabled or absent for the current role.
- Save screenshots with SCR IDs so the deliverable can cite them.

## Coverage log
Keep a short list as you go: screens seen, roles used, states seen, and what you could not reach and why (no permission, needs data, would require submitting, out of time). It becomes the "Coverage and limitations" section of the FRD.
