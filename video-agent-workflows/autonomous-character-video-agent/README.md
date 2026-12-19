# Autonomous Character Video Agent Skill Pipeline
Version 1.0

A reusable AI-agent skill for producing vertical social videos from one supplied character sheet. The user normally provides only the requested duration. The agent autonomously selects a story, creates the shot plan, writes detailed Seedance prompts, generates clips using available tools, edits, adds sound design, performs QC and delivers an upload-ready MP4.

## Quick start
1. Import `SKILL.md` into your AI agent's skills/instructions.
2. Keep `references/SHAPROOT_CHARACTER_SHEET.png` accessible.
3. Ask: `Create a 35-second video.`
4. For a different character, attach its sheet and say to use it for this project.

## Non-negotiable visual rule
The exact user-supplied character sheet is the only visual character reference. Otherwise use the bundled Shaproot sheet. Never generate new images, keyframes, thumbnails, scene stills, expression sheets or replacement character art. Never search for or use stock/competitor/movie images. Other story characters and environments may be described in text only.

## Capability boundary
This package defines the workflow; it does not include a Seedance API or video renderer. The agent must use tools actually connected to its environment. If no compatible video generation or editing tool exists, deliver the full prompt/shot/edit package and clearly say the MP4 could not be rendered. Never fake completion.

## Default export target
9:16 vertical, MP4/H.264, AAC audio, 1080x1920, 30fps. Verify actual tool support and output metadata. “Ready to upload” means prepared for user review, not automatically posted.

## Deliverables
`FINAL_VIDEO.mp4` when rendered, `SEEDANCE_PROMPTS.md`, `STORY_AND_SHOT_PLAN.md`, `EDIT_DECISION_LIST.md`, `QC_REPORT.md`, plus suggested title/caption/hashtags.
