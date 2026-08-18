# H3 Reference Planning

Use this reference when deciding whether H3 should receive no image, a first frame, first and last frames, or several all-reference assets. The goal is the smallest reference set that protects expensive visual facts without locking unwanted poses, backgrounds, or compositions.

## Start with the generation mode

Choose the mode from the creative requirement, not from the number of available images:

- **Text-only:** the model must invent the world; describe subject, medium, setting, action, camera, and sound.
- **First-frame:** one exact opening state matters; describe the visible forward change from it.
- **First-and-last-frame:** both endpoints matter; describe a plausible route between them.
- **Last-frame:** the final composition matters more than the opening; build toward it.
- **All-reference / multi-reference:** different assets control identity, style, scene, object, action, camera, or selected keyframes.

## Give every asset one marginal job

Add a reference only when it protects information not already protected by another asset or by clear text. Typical jobs are:

- character identity or face
- costume or transformation state
- object geometry
- environment or architecture
- medium, palette, and material
- composition or camera viewpoint
- action completion state
- motion or camera behavior from a video
- exact opening, bridge, or ending frame

If an image has no unique job, leave it out.

## Minimum sufficient character coverage

Do not generate a mandatory four-view sheet for every character.

- One clear three-quarter or frontal full-body image is often sufficient for face, silhouette, and costume.
- Add a face close-up only when facial identity is expensive and the full-body image is too small.
- Add a side or back view only when the approved shots visibly require that view and H3 is likely to invent the design incorrectly.
- Add a separate costume-state image when clothing changes materially.
- Add an action-state image when a precise body configuration is more fragile than identity.

More views can improve coverage but can also increase pose locking, background contamination, and identity blending. Treat each additional image as a tradeoff.

## Reference-role table

Before prompt writing, build this table privately or in the project ledger:

| Asset | Primary role | Loose reference or exact frame | Retain | Ignore |
|---|---|---|---|---|
| @图片1 | character identity | loose | face, hair, costume | pose, background |
| @图片2 | scene | loose | architecture, palette | character identity |
| @图片3 | ending frame | exact | composition, title, placement | none unless stated |

For Hailuo's consumer all-reference interface, use the actual `@图片N`, `@视频N`, and `@音频N` labels in the final prompt.

## Contamination audit

Inspect every reference for information H3 may bind unintentionally:

- background or location
- palette
- lighting direction
- centered composition
- character pose or gaze
- shot scale and camera angle
- prop state
- text or logo
- another person's face or clothing

State the intended binding positively. Example:

> @图片1 defines the woman's face, black curled hair, necklace, and burgundy suit. Her pose, camera angle, and environment change with the timeline.

Use negative language only when a plausible contamination would directly damage the current film.

## Temporal binding

- Bind an asset to a timestamp only when it must appear as an exact keyframe or endpoint.
- Do not turn upload order into an automatic storyboard sequence.
- A transition-state image may define only the environment, palette, or object state while the camera continues moving through it.
- For two independently generated segments, use a simple bridge state or an extracted frame when exact continuity is worth the additional constraint.

## Cheap validation before a long generation

Use a short test only when it answers a specific uncertainty, such as:

- Can text alone reproduce the medium and palette?
- Does a reference image lock an unwanted background or pose?
- Can H3 understand one fragile transformation?
- Does the proposed reference count improve or reduce motion?

Test the uncertain variable, not a compressed version of the whole film. A successful short test validates that variable only.
