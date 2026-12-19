# Seedance Prompt Engine

Har prompt English mein hoga. Har prompt code block mein hoga. Sirf character sheet image reference use hogi. Agent koi extra image generate nahi karega.

## Segmentation rule

```text
Total duration ko maximum 10 seconds ke segments mein todo.
Segments jitna ho sakay equal rakho.
Example: 30 seconds = 3 segments of 10 seconds.
45 seconds = 5 segments of 9 seconds.
60 seconds = 6 segments of 10 seconds.
90 seconds = 9 segments of 10 seconds.
3 minutes = 18 segments of 10 seconds.
Har segment ka last frame next segment ka continuity anchor hoga.
```

Helper script:

```text
python3 scripts/segment_plan.py 90
python3 scripts/segment_plan.py 3m
```

## Master Seedance prompt template

```text
Vertical 9:16 Pixar-style 3D cartoon animation, 1080x1920 target, bright family-friendly forest world, smooth expressive character animation, no dialogue, no narration, no subtitles, no text, no watermark.

Use the supplied character sheet only as the identity reference for the hero. Ignore the sheet layout, labels, panels, borders, and all text in the sheet. Do not show the character sheet in the video. [INSERT CHARACTER IDENTITY LOCK]

Story: [ONE LINE STORY]
Formula: [RESCUE / CHASE / PRANK / PROFESSION / MEGA CHASE / COLLECTION]
Main prop: [ONE PROP]
Villain: [ONE VILLAIN OR GROUP]
Locations: [LOCATION PATH]
Emotional arc: [CUTE TO DANGER TO BRAVE TO HUG OR LAUGH]

Segment plan:
[SEGMENT BY SEGMENT ACTION WITH TIMING]

Camera: dynamic vertical framing, hero face large and readable, quick push-in on shocked expression, smooth tracking during chase, low angle for big villain, close-up hold on final hug or laugh.
Lighting: warm sunlight, soft shadows, vibrant turquoise, green, pink, and golden accents, clean readable silhouettes.
Sound design: playful cartoon music, squeaks, boings, leaf rustles, water splashes, soft thuds, villain growl kept cute, no spoken words.
Continuity: same hero identity, same prop, same villain design, same location logic, smooth match on action between segments.
Ending: [HUG / LAUGH / SHOCKED CLOSE-UP / LOOP FRAME], hold final expression for 1 second.
```

## Single segment prompt template

```text
Segment [NUMBER] of [TOTAL], duration [SECONDS] seconds, vertical 9:16.

Reference rule: Use only the supplied character sheet as hero identity reference. Ignore sheet layout, text, labels, panels, and borders. Do not generate or use any other reference image. Do not show the sheet in the video.

Character identity lock: [INSERT IDENTITY LOCK]

Scene: [LOCATION, TIME, WEATHER, BACKGROUND DETAILS]
Characters in frame: [HERO, BABY ANIMAL OR SIDEKICK, VILLAIN]
Prop: [MAIN PROP AND WHERE IT IS]

Action timeline:
0 to 2 seconds: [HOOK ACTION, BIG EXPRESSION]
2 to 5 seconds: [PROBLEM OR CHASE ESCALATION]
5 to 8 seconds: [GAG, TRAP, RESCUE ATTEMPT, OR REVERSAL]
8 to [END] seconds: [PAYOFF OR CLIFFHANGER INTO NEXT SEGMENT]

Expressions: [SHOCKED, MISCHIEVOUS, CRYING, BRAVE, LAUGHING, SNEAKY]
Camera: [PUSH-IN, TRACKING, PAN, LOW ANGLE, CLOSE-UP, WIDE VERTICAL SHOT]
Motion: smooth Pixar-style 3D cartoon physics, squash and stretch, readable silhouettes, no morphing.
Lighting and color: [WARM SUNLIGHT, SNOW BLUE, SUNSET GOLD, UNDERWATER TURQUOISE]
Sound: [MUSIC MOOD, SFX LIST, NO DIALOGUE]
Continuity in: [PREVIOUS SEGMENT LAST FRAME DESCRIPTION]
Continuity out: [THIS SEGMENT LAST FRAME DESCRIPTION FOR NEXT SEGMENT]
Final frame: [EXACT FINAL POSE AND EXPRESSION]

Negative prompt: no dialogue, no narration, no subtitles, no text, no watermark, no logo, no price, no character redesign, no eye color swap, no duplicate hero, no extra limbs, no extra fingers, no extra toes, no morphing face, no realistic horror, no blood, no graphic injury, no death, no cruelty, no sheet layout, no labels, no panels.
```

## Negative prompt master

```text
no dialogue, no speech, no narration, no subtitles, no captions inside video, no text, no watermark, no logo, no advertisement, no price, no character sheet layout, no labels, no panels, no duplicate hero, no character redesign, no eye color change, no extra limbs, no extra fingers, no extra toes, no morphing, no flickering face, no realistic animal suffering, no blood, no graphic injury, no death, no horror, no dark muddy lighting, no blurry hero face
```

## Prompt quality rules

```text
1. Har segment mein sirf ek clear action goal rakho.
2. Hero ka face pehle 1 second mein readable ho.
3. Villain bara aur clear ho, lekin cute cartoon style mein.
4. Prop har segment mein visible ya story se connected ho.
5. Har segment ke end par next segment ka visual hook rakho.
6. Expressions naam se likho: shocked, sneaky, crying, laughing, innocent.
7. Camera movement lazmi likho.
8. Sound design lazmi likho, dialogue kabhi nahi.
9. Continuity in aur continuity out lazmi likho.
10. Negative prompt har segment ke saath do.
```
