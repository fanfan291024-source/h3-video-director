---
name: h3-video-director
description: Design, rewrite, expand, and audit MiniMax H3 prompts for short native-audio videos across genres and media, including cinematic narrative, action openings, pure 2D animation, motion graphics, mixed media, fashion films, music videos, product films, surreal experiments, dialogue scenes, and object-led design films. Use when the user mentions H3, MiniMax H3, 海螺H3, H3提示词, 15秒视频, 音画同生, 多场景生成, 镜头脚本, 节拍卡点, 主体一致性, or wants an H3-generated production prompt reviewed, simplified, extended, or adapted to another story or visual style.
---

# H3 Video Director

Translate an approved video concept into an H3-native production prompt, or help develop the concept separately before prompt writing. Apply H3's official reference, timeline, motion, and audio grammar without imposing a house directing formula. Avoid overloading every shot, conflicting timing systems, excessive mandatory text, or style contradictions.

## Do not use a house directing method to write the prompt

Do not let this skill replace creative direction with its own preferred story structure, camera grammar, transition family, scene count, or visual engine. The skill is a translator and execution auditor after the creative logic is approved, not an autonomous director imposing a reusable formula.

If the events, visual anchors, motion chain, transitions, reference-image plan, or segment boundary are still under discussion, stay in concept development. Use plain language and do not produce a copy-ready H3 prompt. Only enter prompt-writing after the user approves the content structure or explicitly asks for a draft.

When translating an approved plan:

- preserve the approved shots, order, emphasis, and transitions
- resolve ambiguity without inventing a different film
- convert abstract production language into observable screen events
- apply H3 syntax, reference roles, timing, sound binding, and validation
- flag a genuinely unexecutable instruction instead of silently replacing it

Do not import a favorite camera move, density engine, continuous-object relay, MG transition, narrative arc, or ending pattern merely because it worked in another project. Treat every video as an independent project.

## Apply the official prompt contract

For ordinary Hailuo/MiniMax H3 prompting, build the final prompt in this order:

1. `参考素材说明`: identify every uploaded asset and state its job
2. `核心创意`: lock the whole film in one concise sentence or paragraph
3. `画面过程描述`: describe the visible and audible process by shot or timeline

Read [official-prompting-method.md](references/official-prompting-method.md) before drafting or auditing any H3 prompt. Treat advanced planning devices in this skill as private directing tools unless their contents must be communicated to H3. Do not expose an invariant ledger, effect-engine analysis, camera shopping list, failure history, or repeated global summary merely because it helped plan the film.

Detail is mode-dependent. Text-only generation needs enough concrete visual information to establish the world. Multi-reference generation should spend more words assigning reference roles and describing motion between states, not redescribing every visible detail in the uploaded images. Complex animation may still be detailed, but its detail must be organized into readable shot blocks rather than duplicated across several sections.

## Preserve project state without replaying the conversation

For a long-running, multi-segment, reference-heavy, or repeatedly tested project, read and apply [project-ledger.md](references/project-ledger.md). Keep one lightweight project-owned ledger containing only the current approved state, reference map, segment bridges, generation results, open decisions, and next action.

Update the ledger after an approval or generation review. Replace superseded decisions instead of storing a transcript. Keep rejected decisions project-local and never copy them into a future H3 prompt. On context compaction or task resumption, read the ledger before searching older conversation.

## Select the task mode

- **Ideate:** Offer three genuinely different directing engines and explain what generates visual change in each.
- **Draft:** Produce one complete copy-ready H3 prompt.
- **Revise:** Preserve approved anchors and change only the rejected dimension unless the concept must be rebuilt.
- **Audit:** Rank likely generation failures and give exact corrections.
- **Learn from H3:** Extract reusable grammar from an H3-expanded prompt while separating useful structure from accidental over-specification.

Prompt-writing permission depends on creative readiness, not on the task label. A request to “continue” during concept development does not automatically authorize a final prompt if essential scene or transition decisions remain unresolved.

## Establish the brief

Use supplied context before asking questions. Infer safe defaults when missing: up to 15 seconds, 16:9, original subjects, native synchronized sound when useful, and no reference assets unless supplied.

Capture seven anchors:

1. purpose and desired audience response
2. subject or protagonist
3. emotional energy
4. directing mode
5. medium and material contract
6. palette and visual identity
7. final title or spoken line

If the user names an existing work, extract high-level traits only. Do not reproduce distinctive characters, logos, interfaces, costumes, or signature assets.

## Select the generation input mode

Before writing the creative prompt, identify whether the task is text-only, first-frame anchored, first-and-last-frame anchored, or last-frame anchored. Read [h3-technical-grammar.md](references/h3-technical-grammar.md) whenever reference images, exact frame binding, dialogue, screen text, native audio, or structured H3 fields are involved.

Use the input mode to decide what must be explicit. Do not force image-binding syntax into text-only prompts, and do not treat a supplied image as general inspiration when it is meant to define an exact endpoint. For ordinary consumer-interface prompting, prefer readable natural-language sections. Use structured field names or parser tags only when the workflow supports them or the user asks for an API-style prompt.

For Hailuo's consumer all-reference interface, use `@图片1`, `@图片2`, and so on. Assign each image one or more explicit roles such as character identity, object design, scene, style, composition, action, camera, storyboard, opening frame, or ending frame. A reference list is not automatically a chronological keyframe sequence. Bind an image to a timestamp only when exact temporal placement is genuinely required.

Read [reference-planning.md](references/reference-planning.md) when deciding how many references to generate or upload. Use the minimum sufficient reference set: every extra asset must protect a fact not already protected by another asset or by clear text. Do not generate mandatory front, side, back, and face views unless the approved shots genuinely need them.

## Choose a directing mode

Read [mode-guide.md](references/mode-guide.md) and select the smallest relevant mode set. Do not impose MG rules on every video.

Typical modes:

- cinematic narrative
- action or title opening
- pure 2D animation and MG
- mixed-media object design
- fashion, performance, or music video
- product or brand film
- surreal or experimental transformation
- dialogue or character scene

Hybridize at most two primary modes unless the user explicitly wants a collage. State which rules belong to which layer.

## Define the medium and invariants

State what is photoreal, illustrated, cel-shaded, stop-motion, typographic, simulated, or abstract. For hybrid work, assign medium roles by foreground, midground, and background. Prevent one medium from accidentally contaminating another.

Create an invariant ledger for recurring subjects. Record the minimum identity-defining facts:

- silhouette and proportions
- component or costume layout
- labels, colors, and count
- material and surface behavior
- allowed transformations
- forbidden substitutions

Do not repeat the full ledger in every shot. Use it as a global anchor.

Treat identity anchors as recognition cues, not pose locks. Prefer “recurring identifiers are black hair, yellow jacket, and red cord” over a vague command such as “keep the character stable throughout,” which may accidentally suppress motion.

## Build the directing engine

Define one sentence that explains what creates progression. Choose the engine appropriate to the mode:

- **Narrative:** desire -> obstacle -> reversal or reveal
- **Action opening:** pose -> impact -> environment response -> escalation
- **MG/design:** state -> geometric mutation -> graphic match -> new state
- **Product:** problem or mechanism -> tactile interaction -> feature reveal -> payoff
- **Performance:** musical phrase -> gesture family -> staging change -> hook image
- **Experimental:** material rule -> controlled violation -> new visual law
- **Dialogue:** line intention -> reaction -> spatial or emotional turn

Plot is not mandatory. A recurring formal rule may carry the film, such as every fourth beat disappearing, reflections moving early, gravity switching at each cut, or one object changing the medium of everything it touches.

## Run the visual-engine preflight

For effect-heavy action openings, experimental shorts, music videos, worldbuilding teasers, or any brief that asks for rich visual effects, read [effect-engine.md](references/effect-engine.md) before drafting timed shots.

Privately define three separate sources of progression:

- the **action engine**: decisive subject verbs
- the **effect engine**: a visual system that can develop while the subject is nearly still
- the **scene-replacement engine**: how one complete composition becomes another

Do not begin the timeline until all three are nonempty and compatible. Assign blocks as action-led, effect-led, relay, or recovery. Audit effect-carrier overload, fragile transformations, color states, and unintended background, palette, pose, or prop-state binding from reference images.

This preflight is not permission to make the prompt longer. It should expose which few processes deserve words and which decorative instructions can be removed.

## Calibrate control and invention

Read [directional-control.md](references/directional-control.md) for action openings, dense design films, symbolic conflict, or multi-segment work.

Lock exact facts where drift is expensive: medium, subject anchors, palette roles, required text, indispensable sounds, and the main state-change chain. Give H3 more freedom in performance timing, camera path, secondary transitions, and visual elaboration.

Prefer `clear action verb + visible image consequence`: “the boot lands and the floor becomes a radial scale,” or “she slashes and the corridor folds into a station.” Do not specify the precise start coordinate, full body path, camera path, impact path, and recovery coordinate unless that geometry is essential. Direction should create a field for invention, not convert the prompt into frame-by-frame blocking.

Before any timed-shot prompt is delivered, enforce four clarity gates. These are hard gates, not optional style advice:

- **Action clarity:** name the acting subject or body part, the concrete verb, and the visible displacement or result. If local contact and whole-body force require different shot scales, separate them with an explicit cut.
- **Visual clarity:** name the physical setting, visible subjects, shot scale, and object ownership of important colors or shapes. Replace vague phrases such as “hero composition,” “dark outline,” or “enter a new composition” with observable framing.
- **Effect clarity:** write the trigger, concrete carrier, development, scene-level consequence, and exit or recovery. Do not introduce reversal, stopping, restoration, or misalignment before establishing the baseline state it changes.
- **Selective camera clarity:** describe camera motion only when it carries information. When it does, state the starting view, one primary move, direction or speed when useful, the followed subject, and the ending view. Ordinary inserts, full-frame bursts, and scene changes may use explicit hard cuts without invented camera movement.

Run a literal-execution test on every sentence: if H3 follows the words in the most literal plausible way, the resulting image must still be the intended one. Rewrite any sentence that requires the model to infer missing ownership, geography, baseline state, body continuity, or transition mechanics.

When a generated result has been validated by the user, extract the writing decisions that improved H3's interpretation: what was locked, what was left open, how actions caused visible changes, and how density was organized. Do not convert one successful film's timeline, shot order, scene count, action count, or title pattern into a reusable default.

Default to one robust creative prompt for online and local deployments. Do not add compensatory detail merely because the backend is local or online; first treat isolated differences as stochastic. Split into deployment-specific variants only after repeated A/B generations reveal a stable difference in instruction following, motion, continuity, or audio behavior.

## Design progression

Choose the right progression tool:

- For transformation-led work, write a match chain before shots.
- For narrative work, write a state or knowledge change at each beat.
- For performance work, map musical sections to pose, location, and energy changes.
- For product work, map each shot to one feature or tactile proof.
- For dialogue, map spoken lines to reactions and pauses rather than music bars.

For high-density openings, worldbuilding teasers, or design-led 15-second films, read [high-density-openings.md](references/high-density-openings.md). If effects are a major attraction, also apply [effect-engine.md](references/effect-engine.md). Before writing timed shots, choose the primary density engine: whole-scene replacement, hero-composition evolution, or symbolic/relational invasion. Use one primary engine and at most one supporting engine unless the contrast is itself the concept. Then build the relevant macro-scene, micro-scene, motif-match, action-verb, relationship-escalation, persistent-system, color-ownership, and visual-engine chains that matter. Density may come from rapid spatial replacement, meaningful internal mutation, an autonomous effect system, or a changing power relationship; do not equate density with cut rate or with a long list of effects.

When the desired result depends on stylish editing, also plan a shot-scale chain and an associative-image chain. Alternate establishing images, body or object details, extreme close-ups, and payoff compositions. Let an image inside another image become the next scene when useful: a reflection, pupil, glass, label, screen, shadow, cutout, or surface mark may reveal or transform into the next subject. These transitions must change meaning or location, not merely decorate the cut.

Before delivery, run a shot-scale visibility and literalization audit: every described event must be visible at its declared scale; local proof and environment-wide consequence should be separated when necessary; camera angle must not be confused with diagonal composition; and generic circles, rings, lines, grids, or inset images must not be left open to an unintended literal or pasted-panel interpretation. Use the concrete relay and full-frame burst rules in [directional-control.md](references/directional-control.md).

Richness comes from meaningful state changes, not instruction count. At every major transition, change enough variables to be perceptible: environment, scale, direction, lighting, palette, medium, motif, subject state, or foreground/background relationship.

## Lock timing and sound

Choose the timing system before shots:

- **Beat-driven:** calculate `beat_seconds = 60 / BPM` and `bar_seconds = 240 / BPM` for 4/4. Align impacts and transitions to named beats or subdivisions.
- **Dialogue-driven:** estimate spoken duration, reserve reaction pauses, and prevent music from masking intelligibility.
- **Action-driven:** reserve readable anticipation, impact, and recovery intervals.
- **Atmosphere-driven:** specify a small number of deliberate changes and avoid fake precision.

At 128 BPM, one 4/4 bar is 1.875 seconds and 15 seconds is exactly eight bars. Use this grid only when the user requests 128 BPM or when an exact eight-bar musical structure materially serves the concept. Never use 128 BPM, eight bars, or eight equal 1.875-second shots as an automatic H3 default.

Describe music by genre, meter or pulse, approximate tempo when useful, accents, dropouts, and final stop. Do not infer or require a bar count merely because duration, BPM, and meter are known. Add only essential diegetic sounds. Treat vocals as offscreen soundtrack unless on-character performance is intentional.

Keep scene sound and score conceptually separate: footsteps, snaps, impacts, cloth, mechanisms, weather, and room tone belong to the scene soundscape; instruments, tempo, meter, and musical dynamics belong to the non-diegetic score. When an action sound is indispensable, bind it to the visible contact or gesture and give it priority over decorative audio detail.

## Write shots with mode-appropriate grammar

Give each shot one indispensable image and one primary event. Add secondary events only when they support that image.

Use one timeline block per actual cut. If a block contains a new location, new camera setup, or a clearly separate insert, write an explicit cut and start a new block. Do not hide several shots inside one continuous paragraph. Within a continuous shot, describe the opening state, one main camera behavior, the subject's observable action or transformation, and the resulting state.

For action-led work, phrase the primary event as an action and its image-level consequence. Let the body performance, camera, environment, or graphic layer carry the transition. Avoid demanding a fully specified start, trajectory, impact, and recovery for every move; this often makes H3 execute instructions mechanically or repeat one locomotion loop.

For a deliberately dense sequence, one timed shot block may contain a readable anchor state plus one short burst cluster. Keep the cluster semantically ordered and name its function. Do not turn every shot into a burst, and always provide a recovery image after an extreme change.

- **Narrative shot:** subject state + action + environment + camera behavior + sound + outgoing motivation
- **Action shot:** anticipation + key action + impact + environmental consequence + recovery
- **MG shot:** scene state + graphic mutation + match transition + effect family
- **Product shot:** stable object + tactile interaction + material response + feature proof
- **Performance shot:** pose or gesture family + staging + musical cue + transition
- **Experimental shot:** medium state + transformation rule + controlled violation + new state

Avoid making every shot perform character action, typography, complex camera motion, multiple transformations, and several sound cues simultaneously. Extreme transformations need a short recovery point where the main subject is readable.

For a typical 15-second design-led film, default to roughly five to seven timed blocks, not eight music-bar blocks. Write each block compactly: anchor image, main action or mutation, visible consequence, and only the indispensable transition or sound. Use the detailed shot schema only for dialogue, fragile mechanisms, continuity-critical blocking, or other cases that genuinely need it.

## Extend beyond one generation limit

When a longer film must be generated as multiple clips, write each clip as a self-contained prompt. Repeat the minimum subject, medium, palette, motif, and sound invariants in every segment. Connect segments through one bridge image, pose, axis, sound, or shape match. Do not rely on phrases such as “continue the previous clip” or on the model remembering the earlier generation.

## Control text and titles

Treat typography as optional. If exact text matters, separate mandatory readable text from abstract graphic text. For a 15-second design-led video, default to no more than three readable events; a title-only brief overrides this allowance.

Do not demand perfect readability while also demanding heavy fragmentation, occlusion, or sub-0.2-second display. Reserve roughly 0.8 to 1.1 seconds for a final title when reading matters.

## Derive constraints from the current film

Write global constraints only after the positive directing system is clear. Derive them from the current film rather than accumulating a blacklist from previous projects or rejected drafts.

Keep a constraint only when it protects one of three things:

- a current subject or material invariant
- the selected directing mode and visual identity
- a likely execution failure that would directly damage the intended scene structure, action, text, or payoff

Do not expose private creative deliberations to the model. If the current brief never establishes gloves, CRT, particles, realism, or another alternative, do not mention that alternative merely because it appeared in earlier work. Avoid meta-phrases such as “not part of the costume,” “unlike the previous version,” or “do not repeat the earlier failure.” Describe only the film being generated.

Distinguish harmful drift from potentially useful effects. Do not absolutely ban glitches, particles, flashes, distortion, split screens, or other broad effect families when they could support the current visual language. Prefer conditional permission: state what triggers the effect, what function it serves, how long it may dominate, and what readable state it must recover to. Ban an effect only when its presence would inherently contradict the chosen medium or concept.

Before delivery, challenge every negative clause: “What specific, plausible failure in this film does this prevent?” Remove the clause if the answer depends only on a previous project, a private discussion, or personal habit. A short concept-specific constraint block is stronger than a comprehensive historical blacklist.

## Produce and validate

Use [prompt-template.md](references/prompt-template.md), keeping only sections relevant to the chosen mode. Do not fill every optional field merely because it exists.

Default final delivery to the official three-part contract. Keep project analysis, progression chains, density engines, and diagnostic notes outside the copy-ready prompt unless a specific item materially changes H3's execution.

Then read and apply [validation-checklist.md](references/validation-checklist.md). Correct detected conflicts before delivery. Lead audits with a verdict and rank issues by their expected effect on generation.

When a copy-ready prompt is saved as a text file, optionally run `scripts/validate_h3_prompt.py` as a deterministic preflight. Supply the target duration, exact title, and canonical subject name when relevant. Treat its warnings as review leads rather than creative truth; the script supplements the semantic validation checklist and does not replace visual judgment.

Use `evals/prompt-quality-evals.json` for forward-testing major skill revisions. The evals target concept readiness, reference contamination, history leakage, literal action clarity, effect-heavy structure, multi-segment bridges, post-generation diagnosis, title timing, and audio alignment.

For effect-heavy work, every applicable hard delivery gate in [effect-engine.md](references/effect-engine.md) must pass before output. When auditing a generated video, use its post-generation frame audit rather than judging only from a few memorable frames.

## Output expectations

When direction is undecided, output concepts rather than a premature full prompt. When approved, output one copy-ready H3 prompt in a code block. Explain major assumptions outside the code block only when they materially affect the result.
