# Workflow Pipeline

## Step 0: Input

```text
User sirf duration batayega.
Default character sheet: assets/shaproot-character-sheet.jpg
Agar user apni sheet de, to wohi default ko replace karegi.
Agar duration missing hai, sirf duration poochho.
Story, style, villain, location, caption user se mat poochho.
```

## Step 1: Character lock

```text
Sheet ko visually read karo.
Visible traits se identity lock banao.
Sheet ke text, labels, panels, borders ignore karo.
Koi extra image generate mat karo.
```

## Step 2: Formula and story decision

```text
Anti-repeat log check karo.
Formula rotation se formula choose karo.
Ek baby animal ya sidekick, ek villain, ek prop, ek location path, ek payoff choose karo.
Title promise pehle likho, phir story banao.
```

## Step 3: Beat sheet

```text
Duration ke hisab se beats banao.
Hook first 3 seconds.
New gag every 5 to 7 seconds.
Location change every 10 to 15 seconds in longer videos.
Final hug, laugh, shocked close-up, ya loop frame.
```

## Step 4: Seedance prompt pack

```text
Duration ko maximum 10 second segments mein todo.
Master prompt likho.
Har segment ka detailed prompt likho.
Negative prompt har segment ke saath do.
Sab prompts code blocks mein do.
```

## Step 5: Video generation

```text
Agar video tool available hai:
Sirf character sheet ko image reference ke tor par upload karo.
Har segment generate karo.
Failed segment sirf wahi regenerate karo.
Identity drift ho to prompt mein identity lock strong karo.

Agar video tool available nahi hai:
Final prompt pack aur publish pack do.
Clearly batao ke video Seedance mein generate karna baqi hai.
Jhooti video claim mat karo.
```

## Step 6: Assembly and sound

```text
Segments ko order mein join karo.
Target export: 1080x1920, vertical 9:16, MP4.
Music: playful cartoon instrumental.
SFX: squeaks, boings, splashes, leaf rustles, soft thuds.
Dialogue bilkul nahi.
Audio loudness balanced rakho, music SFX ko dabaye nahi.
Cover frame final video se extract karo. AI thumbnail image generate mat karo.
```

Example assembly command, agar ffmpeg available ho:

```text
ffmpeg -f concat -safe 0 -i segments.txt -c:v libx264 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k final_9x16.mp4
ffmpeg -i final_9x16.mp4 -vf "select='eq(n\,30)'" -vframes 1 cover_frame.jpg
```

## Step 7: Publish pack

```text
3 title options do.
1 final recommended title choose karo.
Caption ready to copy do.
Hashtags focused rakho, generic spam nahi.
Pinned comment mein simple choice question do.
Posting checklist do.
```

## Step 8: QC and delivery

```text
QC checklist run karo.
Pass ho to final video deliver karo.
Fail ho to sirf failed segment regenerate karo.
Anti-repeat log update karo.
User ko final video, prompt pack, publish pack, cover frame, aur QC summary do.
```

## Social media automation rule

```text
Upload ya post sirf tab karo jab user account access aur clear approval de.
Approval ke baghair final ready-to-upload pack do.
Kabhi bhi password chat mein mat mango.
Login ke liye secure connect flow use karo, agar available ho.
```
