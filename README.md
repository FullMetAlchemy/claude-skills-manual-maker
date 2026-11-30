# Claude skills

Skills for Claude covering business analysis and delivery work. Each folder is one self-contained skill: a `SKILL.md` with its instructions, plus any reference guides and scripts it uses.

| Skill | What it does |
|---|---|
| [ui-to-requirements](ui-to-requirements/) | Reverse-engineers requirements from what an application shows on screen. Turns screenshots, a live walkthrough, a screen recording, or a PDF or slide deck of screens into a screen inventory, an FRD, and user stories with acceptance criteria. Every requirement is labelled **Observed**, **Inferred** or **Unknown**, with the screen it came from. |

## Installing a skill

Copy or download the whole skill folder, not just `SKILL.md`, because the instructions rely on the reference guides and scripts beside it.

**Claude apps (web, desktop, mobile).** Zip the skill folder (for example `ui-to-requirements/` → `ui-to-requirements.zip`) and upload it in the skills section of Claude's settings. Your plan and organisation settings must allow custom skills.

**Claude Code.** Copy the folder into your skills directory:

```bash
# available in every project
cp -r ui-to-requirements ~/.claude/skills/

# or only in one project
cp -r ui-to-requirements <your-project>/.claude/skills/
```

**Claude API / Agent SDK.** Upload the folder as a custom skill. See the Agent Skills documentation at https://docs.claude.com.

## ui-to-requirements: extra requirements

The bundled `scripts/extract_screens.py` turns a screen recording, PDF or slide deck into numbered screen images. It needs:

- Python 3 with Pillow (`pip install pillow`)
- `ffmpeg` for video
- `pdftoppm` (Poppler) for PDFs
- LibreOffice for slide decks (`.pptx`, `.ppt`, `.odp`, `.key`)

Screenshots you upload directly need none of these.

## Licence

MIT. See [LICENSE](LICENSE).
