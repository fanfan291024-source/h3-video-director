# H3 Technical Grammar

Use this reference when choosing an H3 input mode, binding reference frames, writing native audio, controlling dialogue or screen text, or preparing a structured/API-style prompt. Treat it as a technical layer beneath the creative direction, not as a mandatory visible template.

## Input-mode router

### Consumer all-reference / multi-reference

- Use `@图片1`, `@图片2`, `@视频1`, and so on in the Hailuo consumer interface.
- Declare the role of every reference: identity, object, scene, style, composition, motion, camera, storyboard, opening frame, ending frame, or another specific function.
- Treat upload order as an asset index, not a timeline.
- Bind a reference to a timestamp only when it is an exact keyframe or must appear at that moment.
- When an image is a loose reference, state only which features it controls; do not require H3 to reproduce its pose, background, or framing accidentally.

### T2VA: text to video with audio

- Use no image-binding instruction.
- Establish medium, subject, action, environment, camera, and sound in the prompt itself.
- Give the first shot the strongest identity anchor because no image fixes the opening state.

### I2VA: first-frame anchored video with audio

- Bind the supplied image to `0.00` seconds and treat it as Shot 1.
- State which visible identity, costume, object, layout, and composition cues must remain recognizable.
- Continue from the image through an action onset, progression, and visible result. Do not merely animate idle motion.

### FL2VA: first-and-last-frame anchored video with audio

- Bind the first image to `0.00` and the final image to the exact video duration written with two decimals.
- Prefer one continuous shot or one clearly motivated transition unless the user explicitly requests montage.
- Describe the observable route between endpoints: posture, object manipulation, composition, light, or material change.
- Make the final state converge visibly on the supplied last frame rather than arriving early and drifting away.

### L2VA: last-frame anchored video with audio

- Treat the supplied image as Shot N at the exact video endpoint, not as Shot 1.
- Work backward to a plausible preceding state, then describe the forward action and transition into the endpoint.
- Align final pose, composition, light, object placement, and camera angle with the supplied image.

## Optional structured prompt fields

When the interface or API accepts structured H3 fields, use:

```text
integrated_multimodal_description: [timed visual, action, camera, dialogue, transition, and scene-audio description]
overall_soundscape: [environmental sound, physical action sounds, and other diegetic or scene-bound audio]
non_diegetic_music: [score instruments, pulse or meter, approximate tempo when useful, musical dynamics, and ending]
```

Keep the field identifiers exactly as required by the target workflow. Write the creative content in the language most useful to the user. Do not expose these fields in an ordinary copy-ready prompt when natural-language headings are more compatible with the interface.

## Reference alignment

For structured reference workflows, state which picture belongs to which shot and timestamp only when temporal binding is required. Use exact two-decimal endpoints when the workflow requires them. Keep the same character or object identifier across shots; do not rename one recurring subject at every cut.

Do not use image anchors as vague mood references when exact pose, identity, composition, or endpoint alignment is required. Conversely, do not bind a loose style reference to an exact frame unless the user wants its composition reproduced.

## Timeline grammar

- Let Shot 1 establish the opening without redundant timestamp prose in ordinary prompts.
- Start explicit transition timestamps from Shot 2 when using structured/API-style grammar.
- Keep timestamps strictly increasing, non-overlapping, and within the requested duration.
- Use `cuts to`, `transitions to`, `changes to`, or `switches to` when a cut introduces genuinely new information.
- Use a natural camera move instead of a cut when subject, space, and time remain continuous.
- Use one block per real cut. A new location, new camera setup, or separate insert is normally a new block even when a graphic match connects it to the preceding shot.
- Do not compress multiple camera setups into one paragraph and call it a continuous shot.
- Use exact sub-second timing only for indispensable synchronization, reference binding, dialogue, or fragile mechanics.

## Camera grammar

Describe a camera move through up to three dimensions:

1. type: zoom, push, pull, pan, truck, tilt, arc, tracking, static, or shake
2. amplitude: small, medium, or large
3. speed: slow, normal, or fast

Write the instruction as a natural sentence, for example: “The camera makes a small, fast push toward the folded letter.” Omit amplitude or speed when the default is acceptable. Avoid stacked camera labels that compete with one another.

## Dialogue and screen text

- Distinguish spoken dialogue, offscreen voiceover, lyrics, and visible screen text.
- Preserve exact wording when text matters; do not translate or paraphrase it accidentally.
- Make offscreen speech explicit and keep the visible character's lips closed when lip-sync is not intended.
- Let dialogue continue across a cut only when the audio bridge is intentional; otherwise mark a clean interruption.
- Keep essential screen text separate from decorative marks and reserve enough clean exposure for reading.

Use parser-specific dialogue or transition tags only when the target workflow documents support for them. Natural-language prompts should not be cluttered with unsupported markup.

## Sound hierarchy

Separate three layers:

1. indispensable synchronized cues: footsteps, snap, blade contact, button press, glass hit
2. environmental soundscape: rain, traffic, ventilation, crowd, room tone
3. non-diegetic music: instrumentation, meter, tempo, accents, dropouts, final stop

Bind an indispensable cue to the visible action and contact point. Keep the soundscape compact; do not repeat every sound in both the shot timeline and the global audio block.

## Deployment robustness

Use the same concise semantic core for online and local H3 unless repeated comparison proves a stable backend difference. A single generation is not sufficient evidence for a separate prompt dialect.

For cross-deployment robustness:

- name the indispensable image and action consequence in each block
- use a small number of concrete action verbs
- include selective close-ups and one or two associative image transitions when stylistically relevant
- leave intermediate body motion, secondary effects, and camera embellishment open
- avoid compensatory prohibitions, exhaustive choreography, or duplicated instructions

If local and online outputs diverge repeatedly, change one variable at a time and record whether the difference concerns motion amplitude, prompt adherence, reference fidelity, text, or audio synchronization.
