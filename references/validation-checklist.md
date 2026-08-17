# H3 Video Prompt Validation Checklist

Revise detected conflicts before delivery.

## Official prompt architecture

- Does the final consumer-interface prompt follow `参考素材说明 → 核心创意 → 画面过程描述` unless the target workflow requires structured/API fields?
- Is every uploaded asset named and assigned a concrete role?
- Are loose style, identity, scene, motion, and composition references distinguished from exact keyframes?
- Was upload order mistakenly converted into a mandatory chronological keyframe sequence?
- Does each actual cut start a new timeline block?
- Is advanced planning kept private instead of appearing as repeated directing summaries?
- Does every indispensable instruction appear once in the most relevant section rather than in several paraphrased forms?
- Is the amount of detail appropriate to the input mode: more world-building for text-only, more role assignment and motion-between-states for multi-reference?

## Purpose and mode

- Was the creative structure approved before prompt translation began?
- Did the skill preserve the approved film instead of substituting its own preferred directing pattern?
- Did any reusable camera move, transition family, scene count, narrative arc, density engine, or ending pattern leak in from another project without a current-film reason?
- Is the intended audience response clear?
- Does the directing mode fit the idea, or were MG/action rules imposed by habit?
- If two modes are combined, are their roles separated by layer or sequence?

## Timing and sound

- Does the last timestamp equal the requested duration?
- Is the timing basis explicit: music, dialogue, action, or atmosphere?
- If beat-driven, do impacts and transitions align with the stated BPM?
- If dialogue-driven, is there enough time for speech and reactions?
- Are vocals clearly offscreen or on-character?
- Are diegetic sound cues essential rather than exhaustive?
- Does the final sound event align with the visual ending?
- Was a bar count added only because it genuinely structures the film, rather than inferred mechanically from BPM, meter, and duration?
- Did the prompt default to 128 BPM, eight bars, or eight equal 1.875-second shots without a concept-specific reason?
- Are indispensable synchronized sounds bound to visible actions rather than buried inside general music description?
- Are scene sound and non-diegetic music separated without duplicating the same cues?

## Input mode and H3 grammar

- Is the task correctly routed as text-only, first-frame, first-and-last-frame, or last-frame anchored?
- If images are supplied, is each image's role unambiguous, with a timestamp only when exact temporal binding is required?
- Is the final image treated as Shot N rather than accidentally as the opening shot?
- Are structured field names or parser tags used only when the target workflow supports them?
- Are explicit timestamps strictly increasing, non-overlapping, and within the requested duration?
- When camera motion matters, is it expressed through a compatible type, amplitude, and speed rather than competing labels?

## Directional control

- Are exact invariants locked while performance timing, camera path, secondary transitions, and visual elaboration retain useful freedom?
- Do action shots use a clear action verb plus an image-level consequence?
- Are precise coordinates, full trajectories, and sub-second effect timestamps limited to cases where they are truly essential?
- Does the prompt describe the current desired film rather than exposing corrections from previous failed generations?
- Has one locomotion verb accidentally become the dominant repeated action across the film?
- Are identity anchors written as recognition cues rather than vague pose-locking commands such as “keep the character stable”?
- Was a previous successful video's shot order, scene count, action count, or ending pattern copied as a default instead of extracting only its useful writing logic?
- Does every instruction fit the declared shot scale and remain visibly provable in that frame?
- Does any shot demand both a tiny local interaction and a remote citywide consequence without splitting them into local proof, transition bridge, and wide consequence?
- Are camera position, camera roll, world orientation, and diagonal composition stated separately when confusion is possible?
- Could a generic circle, ring, line, grid, or compression phrase be executed literally without delivering the intended scene change?
- If an abstract graphic is not itself the desired final image, does it have a concrete owner, function, source, and destination?
- For every action, are the actor or body part, concrete verb, visible displacement, and result clear at the declared shot scale?
- If local contact and whole-body force are both required, are they separated by an explicit cut instead of being compressed into one close-up?
- Does every important color, line, interface, eye, block, or outline belong to a named object rather than float as an unowned effect?
- Before any object stops, reverses, restores, misaligns, or goes dark, has its baseline state been visibly established?
- Does every effect state its trigger, carrier, development, visible consequence, and exit or recovery?
- Are vague production phrases such as “hero composition,” “new composition,” “dark outline,” or “color blocks fill the frame” replaced by observable subjects, framing, and physical events?
- When camera movement carries information, are its starting view, one primary move, followed subject, and ending view clear?
- When no camera movement is needed, does the prompt allow an explicit insert, full-frame replacement, or hard cut without inventing one?
- If H3 executes each sentence literally, would the image, motion, effect, and transition still be correct without inferred geography or intent?

## Subject and reference integrity

- Do recurring subjects keep their silhouette, proportions, layout, count, labels, colors, and material?
- Are allowed transformations distinct from forbidden substitutions?
- Is a reference image recommended when exact identity is essential?
- Are hands, faces, products, or mechanisms over-tasked without a reference?
- If a reference shows a completed weapon or mechanism that appears later, does one clear state chain define its concealed state, first deployment time, and invariant completed form?

## Medium contract

- Is every major element assigned a medium?
- In hybrid work, are foreground, midground, and background roles unambiguous?
- Does realism leak into graphic layers, or abstraction deform an object that must stay accurate?
- Are camera and lighting instructions compatible with the chosen medium?

## Progression

- Does every shot change story state, subject state, staging, feature understanding, energy, or visual law?
- Are transitions motivated by causality, performance, graphic matching, or an intentional hard cut?
- Is the result varied without becoming unrelated montage?
- Is any recurring formal rule applied consistently?
- In combat, were repeated actions differentiated by pressure, attack plane, body mechanics, shot scale, target arrangement, and visible consequence rather than suppressed with an arbitrary low attack count?
- Do enemies actively create pressure before counters, and does the final attack earn a larger environmental or compositional result than the earlier attacks?

## High-density structure

- Is the primary density engine named and appropriate: whole-scene replacement, hero-composition evolution, or symbolic/relational invasion?
- Are macro scenes and micro-scene states counted separately?
- Does the film create new complete compositions or meaningful semantic/relational state changes, rather than merely stacking effects?
- If the composition stays stable, do meaning, hierarchy, medium, containment, or power genuinely change beyond color swaps and flashes?
- In symbolic or relational invasion, does every new symbol intensify the same coherent relationship?
- Does each burst cluster have one function: information expansion, pose/action compression, graphic matching, or procedural progression?
- Are micro-scenes semantically ordered rather than an unrelated mood board?
- Do stable world anchors survive the large scene changes?
- If a persistent design layer exists, does it perform a coherent world function rather than imitate decorative UI?
- Does the density curve alternate readable anchors, bursts, and recovery points instead of cutting at one constant speed?
- Does each major action alter the environment, composition, information state, or visual law?
- Can the viewer infer a basic world through recurring systems, procedures, threats, or motifs without explanatory plot?
- Does any scarce accent color keep a stable semantic role instead of acting as generic decoration or default danger red?
- When color ownership changes, does the transfer communicate a legible shift in power, identity, contamination, authority, or control?
- For duplicate selves, shadows, mirrors, or abstract threats, would environmentalizing the opposing force reduce identity load and strengthen escalation?
- Does the shot-scale chain vary establishing views, body or object details, extreme close-ups, and payoff compositions instead of holding one central scale?
- Do associative image transitions preserve a meaningful contour, axis, motion, color, or relationship and lead into a genuine new scene?
- Could any nested image or insert be misread as a pasted-on picture because its transition source and destination are unclear?
- In a rapid monitor, map, waveform, photograph, or location cluster, is each state explicitly a full-frame replacement or part of one persistent container?
- Does every close-up insert take over the frame or return cleanly, instead of lingering as an unexplained pasted panel?
- Are rapid scale changes connected by a visible bridge or intentional hard cut rather than an impossible continuous spatial transformation?

## Effect-heavy hard gates

If the brief treats visual effects, rapid variation, or spectacle as a primary attraction, every applicable item below must pass before delivery:

- Are the action engine, autonomous effect engine, and whole-scene replacement engine all explicit and nonempty?
- Are there at least two passages where the visual system creates a major change while the subject is nearly still?
- Are there at least two relays where a subject action releases an effect, the effect takes over the frame, and its final form becomes the next scene or returns control to the subject?
- Does the macro-image chain contain materially different complete compositions rather than repeated poses against one background?
- Do effects travel across local, body/object, environmental, and full-frame scales instead of remaining decorative marks around the subject?
- Is each major effect written as a process with a source, development, visible consequence, takeover or scene-level state, and exit?
- Has every recurring carrier been checked for incompatible role overload?
- Are persistent object bodies separated from temporary trails, slash arcs, shock fields, or transition masks?
- Does every fragile transformation have either a clear target-state reference or one simple, legible transformation verb?
- After transformation, are silhouette, component count, attachment point, and scale treated as invariants?
- Has the reference image been checked for unintended binding of background, palette, composition, pose, camera scale, lighting, or prop state?
- Do color changes create complete visual states rather than merely recoloring one accent line?
- Does the title occupy only the time needed for its reading and payoff function?
- If any answer above is no, was the prompt revised before delivery?

## Shot load

- Does each shot have one indispensable image and one primary event?
- Can the action, dialogue, transformation, and recovery read within the allotted time?
- Are secondary effects supporting rather than competing?
- Does an extreme transformation include a short readable recovery point?
- For a typical 15-second design-led film, are roughly five to seven compact blocks sufficient, or is every musical bar being overwritten as a separate shot?
- Could most blocks be reduced to an anchor image, main event, visible consequence, and one indispensable transition or sound?

## Typography

- Is exact text limited to what truly matters?
- Is spelling written exactly?
- Is readable text not simultaneously shattered, hidden, or displayed too briefly?
- Does the final title or brand mark have enough clean hold time for its size, contrast, complexity, and surrounding motion?
- If the final title holds for less than 0.8 seconds, is it short, dominant, extremely high-contrast, uncluttered, and free of competing motion?
- Does a short title consume a full bar or an unnecessarily large fraction of the film merely because the timeline uses equal musical blocks?

## Contradictions

- Do positive instructions reintroduce anything banned later?
- Do palette rules allow the stated lighting, gradients, halftones, or material reflections?
- Do flat-graphic constraints conflict with perspective-heavy camera language?
- Do realism requirements conflict with cartoon, liquid, or impossible material behavior?
- Does “strict synchronization” conflict with approximate timestamps?

## Constraint relevance

- Is every negative constraint derived from the current film rather than inherited from earlier prompts or failed generations?
- Does each ban prevent a specific plausible failure that would damage a current invariant, directing mode, scene structure, action, text event, or payoff?
- Does the prompt leak private deliberations or rejected alternatives that the generation model does not need to know?
- Are broad effect families such as glitches, particles, flashes, distortion, or split screens banned unnecessarily when conditional use would preserve more creative range?
- When an effect is allowed conditionally, are its trigger, purpose, duration, and recovery state clear?
- Does any prohibition remove the positive style vocabulary without supplying a clear replacement?

## Multi-segment continuity

- Can every segment be generated independently from its own prompt?
- Does every segment repeat the minimum subject, medium, palette, motif, and sound anchors?
- Is there one simple bridge image, pose, axis, sound, or graphic match between segments?
- Does the prompt avoid relying on “continue the previous clip” or unstated model memory?
- If validated segments were merged into one generation, were their approved local timings preserved and their music unified under one BPM unless a deliberate tempo change is required?
- Is later intensity created through arrangement, dynamics, and accent density rather than an accidental BPM conflict?

## Overload test

For each shot, state the single image that must survive if H3 ignores half the prompt. If that image is unclear, simplify the shot. Detail should clarify priority, not hide it.

## Deployment robustness

- Is a separate online/local prompt variant supported by repeated evidence rather than one stochastic result?
- Would both a literal interpreter and an inventive interpreter preserve the same indispensable image, action, consequence, and sound cue?
- Did the draft become longer only to compensate for uncertainty, or did every added instruction change a meaningful priority?
