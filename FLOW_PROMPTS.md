# One Google Flow prompt for the whole site animation

Generate **one 8-second video** in Google Flow. The site plays it frame by frame as you scroll: forward when you scroll down, backward when you scroll up.
The headlines ("1. Fresh has a wild side.", "It all comes together.") are added by the website on top of the video, so the video itself has **no text**.

## The prompt (Flow → Text to Video, Veo, 16:9, 8 s)

> Photorealistic premium food commercial, one continuous shot with no cuts, locked-off camera that never moves or zooms, 50mm lens, 30° above the subject, subject always centred and filling about 45% of the frame width, top third of the frame always empty background. Soft diffused studio light from the upper left, gentle soft shadows, crisp detail, natural colours, slow-motion high-speed photography feel. No text, no logos, no hands, no people.
>
> **0–1.5 s:** On a seamless matte peach studio background, a living tomato vine with a curving green stem and serrated leaves sways gently on the right side of the frame; the left half is empty. A glossy ripe red tomato detaches from the vine and falls in slow motion toward the centre, with fresh basil leaves tumbling beside it, as the background smoothly shifts to a warm cream.
>
> **1.5–3 s:** The tomato lands on a round raw Neapolitan pizza dough base in the centre and bursts into glossy bright red San Marzano tomato sauce that spreads outward in a smooth spiral to cover the dough, small red droplets splashing onto the cream surface around it.
>
> **3–4.5 s:** Torn pieces of fresh white mozzarella and whole bright green basil leaves fall from above in slow motion, bounce softly and settle naturally onto the sauced pizza.
>
> **4.5–6.5 s:** A wood-fired dome oven built from glossy deep forest-green glazed bricks rises up from below the frame and closes around the pizza, so the pizza sits inside the glowing arched oven mouth with warm orange embers flickering behind it. The pizza bakes before our eyes: the crust puffs and blisters with dark leopard spots, the mozzarella melts and bubbles, the basil wilts.
>
> **6.5–8 s:** A wooden pizza peel lifts the baked pizza out toward the camera; the oven drops away out of frame as the background fills with deep forest green, and the finished Margherita is set down on a round walnut serving board with a handle pointing right. Gentle steam rises. The final frame holds still.

### If you want more control (optional)
- **More consistent look:** generate a first image of the vine scene and a last image of the pizza on the green background. Use **Frames to Video** with them as start and end frames and paste the same prompt.
- **Missed or rushed beats:** generate 3–4 takes and keep the best one. Or use **Extend** in Scenebuilder to continue from the last good moment with only the remaining part of the prompt, then export the joined result.
- **Background colours:** the site uses peach `#F6DCCB`, cream `#F8F2E7` and green `#1F4D33`. If the video's colours differ, change `--peach`, `--cream` and `--green` at the top of `index.html` to colours sampled from the video so the edges blend in.

## Put it on the site

1. Download the video from Flow (1080p) as `story.mp4`.
2. From the repo root:

```bash
tools/make-frames.sh story.mp4
```

3. Commit the new `assets/` folder and push. GitHub Pages then shows the real footage. Without it, the page keeps the drawn animation.

### Tuning
- **Scroll speed:** change `.story { height: 420vh; }` in `index.html`. Taller means slower.
- **Text timing:** if your video's beats land at different moments, edit `FILM_STEPS` in `index.html`. The values are fractions of the video (0 = start, 1 = end); for example, a beat at 3 s of 8 s is `.38`.
