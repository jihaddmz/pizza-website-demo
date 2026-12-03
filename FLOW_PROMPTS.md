# Google Flow prompts: realistic footage for the site

The reel's "real" look comes from an AI-generated video that plays forward and backward as you scroll.
You make **6 still keyframes** first, then **4 short clips** that each go from one keyframe to the next.
Because every clip starts and ends on the same frames, they join into one continuous shot.

```
K0 ── hero loop (K0 → K0)

K1 ──C1──▶ K2 ──C2──▶ K3 ──C3──▶ K4 ──C4──▶ K5      = story.mp4 (C1+C2+C3+C4)
tomato     sauce      toppings   oven       board
```

## Rules that keep it consistent (paste into every prompt if Flow drifts)

- **Camera:** locked-off, eye level slightly above the subject (about 30° down), 50mm lens. **No camera moves** unless the prompt says so.
- **Framing:** subject centred, filling about 45% of the frame width. **Top 30% of the frame is empty background**, because the site puts the headline there.
- **Backgrounds:** solid, seamless, matte studio sweep, no props or table edges:
  - peach `#F6DCCB` (hero)
  - warm cream `#F8F2E7` (story)
  - deep forest green `#1F4D33` (oven brick and final scene)
- **Look:** premium food-commercial photography, soft diffused key light from the upper left, gentle shadows, crisp detail, natural colour, no text, no logos, no hands, no people.
- **Format:** 16:9, highest quality. Mute or ignore the audio (the site plays video without sound).

---

## Step 1: keyframe images (Flow → image generation)

**K0 (hero vine)**
> Photorealistic studio food photograph, 16:9. A single living tomato vine with a curving green stem, serrated tomato leaves and three glossy ripe red tomatoes hanging on short stems, rising from the bottom right of the frame up through the right half. A few loose basil leaves float in the air. Seamless matte peach background (#F6DCCB). The left half of the frame is completely empty peach background. Soft diffused light from the upper left, subtle soft shadows, ultra sharp, premium food commercial style, no text.

**K1 (falling tomato)**
> Photorealistic studio food photograph, 16:9. One glossy ripe red tomato with a small green calyx, frozen mid-air in the centre of the frame, with two fresh basil leaves tumbling near it. Seamless warm cream background (#F8F2E7). The top 30% of the frame is empty. Locked camera, 30° above, 50mm. Soft light from the upper left, crisp detail, food commercial style, no text.

**K2 (sauce on dough)**
> Photorealistic studio food photograph, 16:9, same camera angle as before (30° above, 50mm, centred). A round raw Neapolitan pizza dough base with a puffy pale edge, freshly covered in glossy bright red San Marzano tomato sauce spread in a spiral. Small drops of sauce splattered on the cream surface around it. Seamless warm cream background (#F8F2E7). Pizza fills 45% of the frame width. Top 30% empty. Soft light from the upper left, no text.

**K3 (toppings)**
> The same pizza, camera, lighting and background as the previous image (use it as a reference), now topped with large torn pieces of fresh white fior di latte mozzarella and whole bright green basil leaves, still uncooked. Seamless warm cream background (#F8F2E7). Top 30% empty. Photorealistic, no text.

**K4 (in the oven)**
> Photorealistic, 16:9, same camera angle. A wood-fired dome pizza oven made of glossy deep forest green (#1F4D33) glazed bricks, with an arched opening, centred in the frame and filling 70% of the frame height. Inside the dark mouth, the same Margherita pizza is baking on the oven floor: blistered leopard-spotted crust, melted bubbling mozzarella, wilted basil. A warm orange glow of embers at the back. The wall around the oven is seamless warm cream (#F8F2E7). Top 20% empty. No text.

**K5 (final, on the board)**
> Photorealistic studio food photograph, 16:9, same camera angle. The baked Margherita pizza with a blistered leopard-spotted crust, melted mozzarella and fresh basil, resting on a round walnut-wood serving board with a handle pointing right. Seamless deep forest green (#1F4D33) background. Pizza centred, 45% of frame width. Top 30% empty. Soft light from the upper left, steam rising gently. No text.

> Tip: for K2–K5, add the previous keyframe as a reference/ingredient image so the pizza, angle and light stay identical.

---

## Step 2: clips (Flow → **Frames to Video**, Veo, 8 s each)

Set **start frame** and **end frame** as listed. Paste the prompt. Generate 2–4 takes and keep the smoothest one.

**HERO LOOP (start K0, end K0)**
> The tomato vine sways very gently as if in a light breeze, leaves trembling slightly, the tomatoes swinging softly on their stems, loose basil leaves drifting slowly through the air. Locked camera, no zoom. Seamless loop: ends exactly as it starts. Calm, slow, elegant motion.

**C1: tomato → sauce (start K1, end K2)**
> The tomato falls straight down in slow motion and bursts onto a round pizza dough base, transforming into glossy red tomato sauce that spreads outward in a smooth spiral to cover the dough, small droplets splashing onto the cream surface. Basil leaves drift out of frame. Locked camera, no cuts, high-speed food-commercial slow motion.

**C2: sauce → toppings (start K2, end K3)**
> Torn pieces of fresh white mozzarella and whole basil leaves fall from above in slow motion, bouncing softly and settling naturally onto the sauced pizza. Locked camera, no cuts, slow-motion food commercial.

**C3: into the oven (start K3, end K4)**
> A deep green glazed-brick wood-fired oven rises smoothly up from below the frame and closes around the pizza, so the pizza ends up inside the glowing arched oven mouth. The pizza bakes before our eyes: the crust puffs and blisters with dark leopard spots, the mozzarella melts and bubbles, the basil wilts. The ember glow flickers. Locked camera, no cuts.

**C4: out onto the board (start K4, end K5)**
> A wooden pizza peel slides in and lifts the baked pizza out of the oven toward the camera. The oven drops away out of frame as the background fills with deep forest green, and the pizza is set down on a round walnut serving board. Gentle steam rises. Smooth, continuous motion, no cuts.

---

## Step 3: join and export

1. In Flow's **Scenebuilder**, place C1 → C2 → C3 → C4 in order and trim any repeated frames at the joins. Export as **story.mp4** (1080p).
2. Download the hero loop as **hero.mp4**.
3. From the repo root run:

```bash
tools/make-frames.sh story.mp4 hero.mp4
```

4. Commit `assets/` and push. The site switches to the real footage automatically. Without the assets it keeps the drawn animation.

### Fine-tuning
- **Captions out of sync** ("Into the fire", etc.): change the progress thresholds on the `const step = p < .12 …` line in `index.html` to match where each clip starts in story.mp4 (for example, C3 starts at 16 s of 32 s, so it starts at `.5`).
- **Background colour doesn't match the page edges:** sample the video background with a colour picker and set `--cream` / `--peach` / `--green` in `index.html` to those values.
- **Scrubbing feels slow or fast:** change `.story { height: 420vh; }`. Taller means slower.
