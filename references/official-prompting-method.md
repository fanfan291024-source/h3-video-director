# Official H3 Prompting Method

Use this reference for every H3 prompt. It distills the reusable method from MiniMax's official H3 user manual and prompt-writing guide.

Primary sources:

- MiniMax H3 model user manual: https://vrfi1sk8a0.feishu.cn/wiki/FIWjwgL33ipnkekzk30crmKUnIh
- MiniMax H3 video prompt-writing guide: https://vrfi1sk8a0.feishu.cn/wiki/Vztzwstuqi3MQKkxs8QcGmxinxe

When instructions conflict, follow the user's current project decisions first, the official interface documentation second, and this skill's optional directing heuristics last.

## Default contract

Write the final consumer-interface prompt as:

```text
【参考素材说明】
【核心创意】
【画面过程描述】
```

Add a compact sound or music paragraph only when audio matters and is not already clear beside the corresponding actions. Do not create extra sections that merely repeat the timeline.

## Reference materials

For Hailuo's all-reference interface, name assets as `@图片1`, `@图片2`, `@视频1`, and so on. State what each asset controls:

- character identity or costume
- object or product design
- scene or architecture
- visual style, palette, or material
- composition or camera viewpoint
- action, motion, or camera behavior
- storyboard or transition idea
- exact opening frame, ending frame, or other indispensable keyframe

State any specific feature that must be retained. Do not assume that upload order means chronological order. Do not force a style reference to become a shot composition, or a scene reference to lock character pose. Multiple references may serve different layers of the same shot.

Only label an image as an exact keyframe when the generation must reproduce its composition at that moment. Otherwise call it a reference and let H3 synthesize the shot.

## Core creative sentence

Summarize the film's subject, setting, main visible progression, medium or style, and intended tone. This paragraph establishes the whole-film contract; it does not enumerate every camera move.

## Picture-process description

Organize the process by actual shots or clear timeline stages. Each block should contain only the elements that matter:

1. shot scale and concrete visible content
2. subject action or visual transformation
3. one primary camera behavior when it carries information
4. visible result or ending state
5. transition into the next shot when indispensable
6. dialogue, synchronized sound, or music change when relevant

Use an explicit new block for every cut. H3 follows declared cut points well. If continuity matters after a cut, identify the recurring character or object and the new shot scale.

Prefer observable language. Name the object, owner, direction, contact, displacement, and result. Replace metaphorical production shorthand with what appears on screen.

## Motion grammar by input mode

- Text-only: establish subject, setting, medium, action, camera, and sound because no image supplies them.
- First-frame: begin from the supplied state, initiate action, show continuous change, and reach a visible result.
- First-and-last-frame: describe the observable intermediate route by which the first state approaches the final state. Prefer one continuous shot unless montage is requested.
- Last-frame: create a plausible earlier state and a forward path that converges on the supplied final frame.
- Multi-reference/all-reference: assign roles to the references, then describe shots and transitions. Do not turn every reference into a mandatory sequential stop.

## Allocate detail intelligently

Long prompts are not inherently wrong. Unstructured, duplicated, or contradictory prompts are wrong.

- Add detail when it resolves identity, action, geography, transformation mechanics, dialogue, synchronized sound, or a fragile endpoint.
- Remove detail that repeats another section, specifies decorative camera geometry, narrates private reasoning, or lists previous failures.
- For complex animation, preserve a clear ordered transformation chain. Do not require several unrelated objects, the camera, the background, and the subject to transform simultaneously unless references make the result robust.
- Let H3 invent secondary timing, body mechanics, parallax, and incidental flourishes when they do not threaten the core image.

## Audio

Place indispensable synchronized sounds beside the visible action. For structured/API prompts, scene audio may be restated in `overall_soundscape` in event order, while score belongs in `non_diegetic_music`. Describe music entry and exit relative to visible events rather than relying only on clock time. Use relative mixing language instead of percentages or dB.

## Delivery test

Before sending the prompt, verify:

- every reference has a declared role
- exact keyframes are distinguished from loose references
- one cut equals one timeline block
- every block has one indispensable image and one primary event
- camera instructions do not compete
- transitions describe a visible source and destination
- no later section repeats or contradicts the timeline
- a literal reading still produces the intended screen action
