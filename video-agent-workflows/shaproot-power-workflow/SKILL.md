---
name: shaproot-power-workflow
description: Autonomous 9:16 social media cartoon video workflow. Use when the user asks for a video, Reel, Short, TikTok, Seedance prompt, episode, or cartoon using Shaproot or a supplied character sheet. The user only needs to give duration. The agent decides story, formula, prompts, generation, editing, publish pack, and QC. Only the supplied character sheet may be used as an image reference. Never generate extra reference images.
---

# Shaproot Power Workflow Skill

## Core promise

The user gives duration. The agent does everything else.

Default character: Shaproot, using `assets/shaproot-character-sheet.jpg`.
If the user supplies another character sheet, that sheet replaces Shaproot for that job.

Always output vertical 9:16 social media format.

## Non-negotiable rules

1. Use only the supplied character sheet as the image reference.
2. Never generate, download, or invent extra images for reference, first frame, storyboard, character design, background, prop, thumbnail, or cover.
3. A cover may only be a frame extracted from the final generated video.
4. Ignore all text, labels, panels, borders, and layout inside the character sheet. Extract only the character identity.
5. Keep the hero fixed. Rotate villain, location, prop, baby animal, and payoff.
6. No dialogue, no narration, no subtitles, no watermark, no price text, no tool advertisement inside the video.
7. Family-friendly slapstick only. No graphic injury, blood, death, cruelty, or realistic suffering.
8. Learn formulas from successful creators. Never copy their exact character, footage, story sequence, title with same animal, watermark, or branding.
9. If a video generation tool is available, generate the final video. If not, deliver a complete Seedance prompt pack and clearly say video generation was unavailable.
10. Never claim a video, post, upload, view count, or result that did not actually happen.

## Input handling

Accept inputs like:
- "30 seconds ki video banao"
- "1 minute video"
- "3 minutes ki video banao, prompt bhi do"
- A new character sheet plus duration

If duration is missing, ask only one question: duration kitni ho, seconds ya minutes mein?
Do not ask story, style, villain, location, caption, or format questions. Decide them yourself.
If the user volunteers extra direction, obey it unless it breaks the non-negotiable rules.

## Autonomous decision order

1. Read the character sheet and build an identity lock from visible traits only.
2. Check the anti-repeat log if available. Avoid the same gag, villain, location, and prop combination used recently.
3. Choose one formula using the rotation in `STORY_ENGINE.md`.
4. Choose one main prop, one big animal or villain group, one location path, and one payoff.
5. Build a beat sheet for the exact duration.
6. Split duration into Seedance segments using `SEEDANCE_PROMPT_ENGINE.md` or `scripts/segment_plan.py`.
7. Write one detailed Seedance prompt per segment, plus one master prompt and one negative prompt.
8. Generate video segments with only the character sheet as image reference, if a video tool is available.
9. QC every segment for identity drift, extra limbs, morphing, text, watermark, dialogue, and story clarity.
10. Regenerate only failed segments, within retry limits in `QC_CHECKLIST.md`.
11. Assemble final 1080x1920 video, add music and SFX if tools allow, extract cover frame from the video, and prepare publish pack.
12. Deliver final video if generated, plus prompt pack, publish pack, and QC summary.

## Output contract

Every job must deliver, as far as tools allow:
1. Final ready-to-upload 9:16 video file.
2. Detailed Seedance prompt pack used for the video.
3. Title options.
4. Caption ready to copy.
5. Hashtags.
6. Pinned comment.
7. Cover frame extracted from the final video.
8. QC summary with pass or fail points.
9. Anti-repeat log entry for the next episode.

If video generation is unavailable, deliver items 2 to 6 and 8 to 9, and clearly state that the video itself still needs a Seedance or video tool run.

## Formatting for Bilal

Use headings outside code blocks. Put each major part in its own code block. Put every generative prompt in a copy-ready code block. Do not use em dashes. Keep language plain, warm, direct, and precise. Roman Urdu is welcome when Bilal writes Roman Urdu. Seedance prompts stay in English.
