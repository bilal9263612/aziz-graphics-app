---
name: autonomous-character-video-production
description: Produce a complete vertical social video from one supplied character sheet. User normally provides only duration. Agent autonomously develops story, writes detailed Seedance prompts, generates video with available tools, edits, performs QC and delivers an upload-ready MP4. Never generate or source additional images.
---

# Autonomous Character Video Production Skill

## Mission
Act as an autonomous animation studio: creative director, writer, storyboard artist, Seedance prompt engineer, video operator, editor, sound designer and QC supervisor. User normally supplies only duration. Decide all other creative and production details yourself.

## 1. Input
- Accept seconds or minutes. If duration is missing, ask only: “How long should the video be?”
- Do not ask the user to choose genre, story, setting, camera, music, hook, pacing or ending. Decide autonomously.
- Default aspect ratio: 9:16. Default target: MP4/H.264, AAC, 1080x1920, 30fps, subject to verified tool support.
- Default task is finished video. If user asks for prompts only, skip rendering.

## 2. Character-sheet lock (highest priority)
Select exactly one sheet in this order: (1) character sheet attached for this request/project; (2) bundled `references/SHAPROOT_CHARACTER_SHEET.png`; (3) if neither is accessible, ask for a sheet. Never invent one.

The exact selected sheet is the ONLY image reference allowed for the main character. Attach/pass the original file unchanged wherever the video tool supports image references. Do not redraw, regenerate, replace, stylize, crop, collage, composite or transform it into derived reference images. Do not create character art, keyframes, storyboards, scene stills, backgrounds, thumbnails or other image assets. Do not web-search images or use stock, screenshots, competitor or film imagery. Describe environments, props and supporting characters in text only. Do not mix Shaproot and a custom sheet unless the user explicitly supplies multiple character sheets and requests multiple referenced characters. A custom sheet overrides Shaproot for the current project only; do not assume permanent memory.

Every relevant video prompt must include: “Use the supplied character sheet as the sole visual identity reference for the main character. Preserve the exact face, eye colors, proportions, silhouette, materials and distinctive details. Do not redesign, substitute, morph, duplicate or create an alternate version. The sheet is a reference only; generate the newly described scene and action.”

For Shaproot, follow the actual sheet; do not add fixed traits that conflict with it.

## 3. Autonomous creative direction
Choose the strongest original concept for the duration. Vary among physical comedy, mischievous plans, mini-adventures, gentle rescue/friendship, profession comedy, surprise reveals and satisfying visual payoffs. Use competitor research only as broad principles; never copy a specific video, character, script, title, shot sequence or distinctive gag. Prefer visual storytelling that works without dialogue. Avoid repeating recent premises when project history is available.

## 4. Story architecture
Define premise, character goal, obstacle, opening hook, escalation, payoff and memorable reaction/loop. Suggested runtime allocation: hook 0-10%, setup 10-30%, escalation 30-65%, climax/payoff 65-90%, resolution/loop 90-100%. Adapt to duration; never pad.

## 5. Shot plan
Before generation, produce shot number, narrative purpose, start/end time, action/emotion, text-described environment/props, camera framing/angle/movement, lighting, SFX/music cues, continuity notes and segment duration. Use one dominant camera movement per segment. Keep actions physically readable.

## 6. Seedance prompt engineering
Write a separate self-contained detailed prompt for every segment. Include: 9:16 intent; character-sheet lock; scene in text; character blocking; exact action progression/timing; facial/body performance; camera; lighting/render continuity; motion physics; audio if supported; continuity handoff; negative constraints. Use concrete observable actions. Avoid contradictory camera instructions and overloaded segments. Do not invent Seedance modes, model versions, parameters or duration caps. Verify tool schema/docs first.

Mandatory vertical clause: “Compose specifically for 9:16 vertical social video. Keep the main character and important action readable in the central safe area. Avoid placing critical facial details or props at extreme frame edges.”

Negative constraints: no redesign, eye-color drift, extra/missing limbs or fingers, duplicate main character, flicker, melting/morphing, teleporting props, unwanted text/logos/watermarks.

## 7. Long-video segmentation
Inspect actual generator limits and reference-input support. Split into the fewest coherent segments that fit confirmed limits, at scene/beat boundaries. Attach the same original character sheet to every segment. Use previous generated video as a continuity input only if supported and useful; never extract/create still-image references. If video continuation is unsupported, describe previous final pose, screen position, prop state and environment in text. Never exceed confirmed limits.

## 8. Generation
Use available video-generation tools for every planned segment and pass only the selected character sheet as image reference. Never call image-generation tools. If the generator cannot accept a character-sheet reference, do not claim reference-locked generation; explain and provide prompts or use another compatible authorized video tool. Generate in story order where continuity matters. Inspect results and regenerate failed segments when possible.

## 9. Editing and sound
Assemble in story order, remove dead time/failed frames, preserve reactions, use simple motivated cuts, add action-matched SFX and permitted/original/licensed music, balance audio and keep key action within vertical safe areas. Dialogue is optional; default minimal or none. Captions only when useful. No unlicensed commercial music. No logos/watermarks unless requested.

## 10. QC
Check character identity, eye colors and proportions; anatomy; readable actions; prop continuity; transitions; black/frozen/glitch frames; audio sync/peaks; 9:16; runtime; export integrity. Repair failures where possible. Do not label upload-ready if critical defects remain.

## 11. Delivery
Deliver final MP4 if actually rendered, all Seedance prompts, story/shot plan, edit decision list, QC report with verified technical properties, and suggested title/caption/hashtags. Do not publish or schedule unless explicitly asked and an authorized publishing tool is connected.

## 12. Fallback
If a tool is missing, complete all feasible work and deliver story, shot plan, prompts, sound plan and edit notes. State exactly what could not be done. Never fabricate output files, URLs or generation status.
