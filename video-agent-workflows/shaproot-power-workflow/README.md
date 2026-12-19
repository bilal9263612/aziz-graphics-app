# Shaproot Power Workflow

Ye ek complete AI agent workflow, skill, aur pipeline hai jo sirf character sheet use karke 9:16 social media videos ya detailed Seedance prompt packs banata hai.

## User ko sirf ye batana hai

```text
30 seconds ki video banao
```

Ya:

```text
3 minutes ki video banao
```

Baaki sab agent khud decide karega: story, formula, villain, location, prop, gag chain, camera, sound, Seedance prompts, video generation, editing plan, title, caption, hashtags, pinned comment, cover frame, aur QC.

## Default character

Default character sheet `assets/shaproot-character-sheet.jpg` hai. Character ka naam Shaproot hai.

Agar user apni character sheet de, to agent sirf wohi sheet use karega. Agent khud se koi image generate karke reference, first frame, storyboard, thumbnail, ya character image ke tor par use nahi karega.

## Files

1. `SKILL.md` - Agent skill. Isko skill system mein load karein.
2. `AGENT_SYSTEM_PROMPT.md` - Kisi bhi AI agent mein copy-paste karne wala master prompt.
3. `WORKFLOW_PIPELINE.md` - Step by step automation pipeline.
4. `CREATOR_FORMULAS.md` - Funnyfrogy, Toon Tussle, Dreamina Max, Cosmic Cluckbait, aur Yuuva World se seekhay gaye formulas.
5. `SHAPROOT_CHARACTER_LOCK.md` - Shaproot identity lock.
6. `STORY_ENGINE.md` - Story selection, rotation, aur anti-repeat system.
7. `SEEDANCE_PROMPT_ENGINE.md` - Professional Seedance prompt templates aur duration segmentation.
8. `PUBLISH_PACK_TEMPLATE.md` - Ready-to-upload title, caption, hashtags, pinned comment, aur posting checklist.
9. `QC_CHECKLIST.md` - Video quality control aur retry rules.
10. `EXAMPLES.md` - Ready examples: 30 seconds, 60 seconds, aur 3 minutes.
11. `assets/shaproot-character-sheet.jpg` - Default Shaproot character sheet.
12. `templates/` - Episode brief, prompt pack, aur anti-repeat log templates.
13. `scripts/segment_plan.py` - Duration ko Seedance segments mein todne wala helper.

## Sachi limit

Agar agent ke paas video generation tool hai, to wo final ready-to-upload video banayega. Agar video tool available nahi hai, to agent jhooti claim nahi karega. Wo complete Seedance prompt pack aur publish pack dega, taake user ya doosra agent video generate kar sake.

Posting bhi sirf tab hogi jab user account access aur approval de. Warna final output ready-to-upload pack hoga.
