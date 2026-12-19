# QC Checklist

## Identity QC

```text
Shaproot ka face same hai.
Left eye ocean blue hai.
Right eye emerald green hai.
Root aur vine body texture clear hai.
Leaf sprouts aur moss patches visible hain.
Three fingers aur three toes hain.
Oversized round backside same proportion mein hai.
Duplicate Shaproot nahi hai.
Sheet layout, labels, ya panels video mein nahi hain.
```

Agar user ki apni character sheet hai, to usi sheet ke visible traits check karo. Shaproot traits force mat karo.

## Story QC

```text
First 3 seconds mein hook clear hai.
Danger, prank, ya prop samajh aa raha hai.
Har 5 to 7 seconds mein naya gag ya expression hai.
Villain clear hai lekin graphic nahi.
Payoff satisfying hai.
Final frame hug, laugh, shocked close-up, ya loop hai.
```

## Technical QC

```text
Aspect ratio 9:16 hai.
Target resolution 1080x1920 hai.
Hero face blurry nahi.
Morphing, flicker, extra limbs nahi hain.
Text, watermark, logo, price nahi hai.
Dialogue ya narration nahi hai.
Music aur SFX balanced hain.
Cover frame final video se extracted hai.
```

## Retry rules

```text
1. Sirf failed segment regenerate karo, poori video nahi.
2. Identity drift ho to identity lock aur negative prompt strong karo.
3. Action unclear ho to segment action simple karo, ek goal rakho.
4. Extra limbs hon to hands aur feet close-up kam karo, negative prompt strong karo.
5. Text ya watermark aaye to negative prompt mein no text, no watermark, no labels dobara clear likho.
6. Maximum 3 retries per segment. Phir story beat simple karke naya segment prompt likho.
7. Broken video ko final keh kar deliver mat karo.
```

## Delivery QC summary template

```text
Identity: Pass or Fail
Story clarity: Pass or Fail
Aspect ratio: 9:16 Pass or Fail
Text or watermark: None or Fail
Dialogue: None or Fail
Audio: Pass or Fail
Cover frame: Extracted from video
Regenerated segments: List
Final status: Ready to upload or Prompt pack only
```
