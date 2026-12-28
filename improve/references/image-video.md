# Image and video generation prompts

For Midjourney, Sora, Veo, Flux, Stable Diffusion, DALL·E, Runway, and similar. The rewritten prompt is the deliverable here — show it in a copy-ready block.

## Why these fail

Generation models render what is described. They do not infer what was meant. "A cat in a library" leaves the lighting, the camera, the medium, the palette, and the mood entirely to chance, so the model reaches for its statistical average — which is why unspecified prompts all come out looking the same.

Every slot left empty is a decision handed to the model. Improvement means taking back the decisions that matter and deliberately leaving the rest.

## Slots

Order matters. Most models weight earlier tokens more heavily, so lead with subject and work outward.

| Slot | Examples |
|---|---|
| **Subject** | Who or what, specifically, with the detail that makes it particular |
| **Action / state** | Curled asleep, mid-stride, shattering, dissolving |
| **Setting** | Where, and the detail that dates or places it |
| **Composition** | Close-up, wide, overhead, low angle, rule of thirds, centered, negative space |
| **Camera** | Focal length, aperture, film stock, sensor look |
| **Lighting** | Golden hour, overcast, single hard key, neon spill, rim light, volumetric |
| **Medium / style** | Photograph, oil painting, 3D render, ink, risograph, cel animation |
| **Palette** | Two or three named colours beats "colourful" |
| **Mood** | Serene, ominous, clinical, nostalgic |
| **Technical** | Aspect ratio, resolution, model-specific flags |
| **Negatives** | What must not appear |

## Rules that matter more than the slot list

**Concrete beats abstract.** "Beautiful" is not renderable. "Backlit, shallow depth of field, dust in the air" is. Any adjective that names a quality rather than a visible feature is doing nothing.

**Specific nouns beat modified generic ones.** "A brutalist concrete stairwell" outperforms "a very interesting building". Push toward the exact thing.

**No contradictions.** "Minimalist, highly detailed, baroque" splits the model's attention and produces mush. Every term must pull the same direction.

**Front-load.** If the subject is a red door, "red door" belongs near the front, not after four clauses of atmosphere.

**Negatives are for the model's known habits**, not a wish list — text artifacts, extra fingers, watermarks, and for photorealistic work, that plastic over-rendered skin look. Some models take a separate negative field; some take it inline. Note which if the target model is known.

**Photographic language is a shortcut.** Naming a lens, an aperture, or a film stock imports a whole coherent look in three words. "85mm f/1.4" does more work than a sentence about background blur.

## Video adds

Everything above, plus motion — which is where video prompts usually collapse.

- **Subject motion** — what moves, how fast, in what direction
- **Camera movement** — static, slow push in, handheld, orbit, crane, whip pan
- **Duration and pacing** — a single continuous shot, or cuts
- **Temporal arc** — what changes between the first frame and the last
- **Audio**, if the model supports it — ambience, score, diegetic sound

Describe one continuous shot unless a cut is explicitly wanted. Multi-shot descriptions in a single prompt usually produce incoherence.

State the camera move and the subject move separately. "Slow push in while she turns toward the window" is clear. "Dynamic movement" is not.

## Example

**Before:** `a cat in a library`

**Questions asked:** mood, and medium. User taps: cozy, photographic.

**After (shown to the user, in a code block):**

> A tabby cat curled asleep on a stack of leather-bound books, in a sunlit Victorian library with floor-to-ceiling oak shelves. 50mm, f/2, shallow depth of field. Dust motes suspended in a shaft of late-afternoon light from a tall arched window. Warm amber and deep green palette, soft contrast, fine fur detail. Cozy, still, unhurried. 3:2. No text, no people, no watermark.

Then a short note: what to change if it comes out too warm, and which term to cut if the cat loses focus.

## Ask about

Almost always the highest-value pair: **medium** (photo, painting, 3D, illustration) and **mood**. Together they determine most of the visual outcome, and users rarely state either.

Second tier: aspect ratio when the use is known (a phone wallpaper and a banner are different prompts), and whether realism or stylization is wanted.

Do not ask which model they're using unless the answer would change the syntax — if it's known, tailor flags; if not, write model-agnostic and mention that.

## Do not

- Stack style keywords indiscriminately. "Trending on artstation, 8k, ultra detailed, masterpiece, award winning" is cargo cult that mostly adds noise on current models.
- Write a paragraph of narrative backstory. The model renders one frame; it cannot render history.
- Describe what is absent in the positive prompt. "No cars" belongs in negatives — mentioning cars anywhere else tends to summon them.
- Contradict the named medium. An oil painting does not have a shutter speed.
