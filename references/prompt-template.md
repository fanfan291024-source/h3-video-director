# H3 Short-Video Production Prompt Template

Keep only the sections that serve the chosen directing mode. Replace brackets and delete unused placeholders.

## Default copy-ready template

Use this compact official structure for ordinary Hailuo H3 delivery. The longer planning modules below are optional internal tools, not sections that must all appear in the final prompt.

```text
【参考素材说明】
@图片1是[角色／物体／场景／风格／构图／动作／运镜／分镜／首帧／尾帧]参考，保留[必要特征]。
@图片2是[用途]参考，保留[必要特征]。
[无参考素材时明确写纯文字生成，并删除引用。]

【核心创意】
[时长、画幅、主体、场景、主要可见进程、媒介或风格、整体情绪。]

【画面过程描述】
[0.00—X.XX秒] [景别与具体画面]。[一个主要动作或变化]。[必要的主要运镜]。[可见结果、转场或同步声音。]

[X.XX—X.XX秒] 切镜到[新景别、同一主体或新场景]。[一个主要动作或变化]。[可见结果、转场或同步声音。]

【声音】
[仅在需要时添加：场景声、必须同步的动作音、配乐类型与进入/退出关系。]
```

Do not add a separate camera-choreography section, progression summary, and global requirements block when they only restate the same timeline. Put each indispensable instruction in its most natural single location.

## Optional planning modules

Use the remaining sections privately or include only the rare module whose information cannot fit clearly into the default three-part prompt.

## Project setup

```text
【项目设置】
MiniMax H3，[时长]，[画幅]，[类型]，[是否原生音画同步]。
标题或核心台词：[内容／无]。

全片采用[主要导演模式与媒介]，重点表现[核心观看体验]。
```

## Optional generation-input contract

Use when images are supplied or when the delivery workflow expects structured H3 reference binding.

```text
【生成输入】
模式：[T2VA纯文字／I2VA首帧／FL2VA首尾帧／L2VA末帧]
参考绑定：[Picture 1对应0.00秒／Picture 2对应片尾时间／其他明确对应关系]
参考用途：[身份、构图、材质、动作起点、动作终点或仅风格参考]
```

## References and invariant ledger

```text
【参考素材与主体锚点】
[无上传素材，AI原创／列出参考素材及各自用途。]

主体：[人物、物体、产品或空间的身份定义。]
不可变结构：[轮廓、比例、服装或组件布局、标签、颜色、数量、材料。]
允许变化：[动作、表情、状态、表面信息、可变组件。]
禁止替换：[相似但错误的人物、物体、设备、服装或结构。]
```

## Medium and layer contract

```text
【媒介与层级契约】
媒介模式：[写实电影／纯二维／混合媒介／定格／时尚影像／产品设计／其他。]

后景：[环境、图形、景深或气氛承担什么。]
中景：[核心人物、物体或产品承担什么。]
前景：[道具、手、遮挡、文字、粒子或转场承担什么。]

材质边界：[哪些元素必须真实，哪些必须平面；哪些风格不得互相渗透。]
```

## Core directing engine

```text
【核心创意】
[一句话故事、状态或形式概念。]

全片推进规则：[什么动作、信息、节拍或材质变化推动下一阶段。]

贯穿规则：[可选：缺拍、镜像抢拍、重力翻转、触碰变媒介等。]

 progression：[按类型选择其一]
- 场景或图形链：[A]→[B]→[C]→[标题]
- 叙事状态链：[初始认知]→[异常]→[冲突]→[反转]
- 产品证明链：[结构]→[交互]→[功能]→[结果]
- 表演能量链：[静点]→[建立]→[爆发]→[硬停]
```

## Optional high-density opening map

Use only when the desired experience is a fast animation opening, worldbuilding teaser, design montage, or similarly dense short film. Define the chains before expanding shots.

```text
【高密度结构】
密度引擎：[完整场景替换／英雄构图递进变形／符号关系递进侵入；选一个主引擎，必要时一个辅助引擎。]
动作引擎：[3—5个决定性动作动词；不要用持续移动填满全片。]
特效引擎：[主体近乎静止时仍能自行发展、改变整幅画面的视觉系统。]
场景替换引擎：[一个完整构图通过何种可见过程成为下一完整构图。]
主场景链：[观众最终应记住的6—9个完整画面。]
微场景簇：[在哪些加速段出现；每簇承担信息、姿态、图形匹配或程序推进中的哪一种功能。]
镜头职责分布：[哪些段落由动作带动、哪些由特效自行发展、哪些负责动作→特效→下一场景的接力、哪里恢复可读性。]
动词链：[接收→验证→潜入→夺取→暴露→封存，或适合当前概念的动作流程。]
母题匹配链：[圆点→眼睛→钟面→杯口，或适合当前概念的轮廓接力。]
关系侵入链：[可选；接近→测量→标记→连接→困住→替代→破坏，说明每一步如何改变尺度、位置、遮挡、接触或控制权。]
世界锚点：[固定人物／物件、限制配色、重复母题、界面或材质语言、核心威胁。]
常驻设计层：[可选；始终存在的网格、边框、档案、测量或其他系统；说明其世界功能和有限运动词库。]
语义强调色：[一种稀缺颜色及其固定含义，如权力／欲望／时间／异常；不要默认红色等于危险。]
颜色归属链：[可选；颜色最初属于谁，如何逐步被另一主体、空间、规则或标题接管。]
完整颜色状态：[2—4个主导色场、对比和归属均明显不同的画面状态；不是只更换装饰线颜色。]
特效载体职责：[列出反复出现的线、刀、影、泡泡、照片、窗口等分别承担什么；避免一个载体同时承担环境、道具、力量、武器、攻击、转场和标题。]
易变结构完成态：[精确武器、机械装置、服装或产品变形后的清晰形态；必要时绑定完成态参考图。]
参考图污染检查：[参考图是否会意外锁定背景、配色、构图、姿势、景别或未展开的道具状态；明确只绑定哪些信息。]
密度曲线：[建立→爆发→恢复→升级→爆发→标题，不平均闪切。]
景别与特写链：[远景／全身／局部／极近特写如何轮换，以及每个特写揭示什么。]
画中画意象链：[可选；反射、眼睛、杯中影、屏幕、照片、标签或切口如何变成下一场景。]
```

## Audio and performance

```text
【音乐、声音与表演】
音乐：[类型、拍号或节奏体感、必要时写近似BPM、主要质感、停顿与结尾；没有明确用途时不估算小节数。]
人声或对白：[画外配乐／角色表演／无；内容与情绪。]
场景声：[环境、机械、天气或空间声音；保持简洁。]
同步动作音：[只列必须与可见动作接触点同步的脚步、响指、撞击、刀声或操作声。]

表演逻辑：[人物动作族、产品交互方式、物体运动规律或静物状态变化。]
```

## Visual and typography system

```text
【视觉系统】
画面语言：[构图、色彩、光线、材质、镜头或动画语法。]
主色与场景色彩状态：[颜色及其功能。]
运动语言：[推拉摇移、硬切、关键帧、遮罩、形变、连续镜头等。]
层级运动：[需要高密度时，说明后景、中景、前景的不同任务。]

Typography：[可选。准确可读文字、抽象字符、字体体系和最终标题停留。]
```

## Compact shot block

Use this as the default. A typical 15-second design-led film often needs roughly five to seven blocks, not one block per music bar.

```text
[起始–结束]：[不可失去的核心画面]。[主体动作或图形变化]，使[环境、构图、信息或权力关系产生的可见结果]。[必要时补充一个转场或声音落点。]
```

## Detailed shot block

Use only for dialogue, fragile mechanisms, continuity-critical blocking, or other cases that genuinely need separate fields. Repeat only as many blocks as the duration can support.

```text
Shot [编号] — [起始–结束]｜[景别、运动或场景状态]

核心画面：[本镜头唯一不可失去的视觉。]
主体与动作：[一个主要视觉事件、状态或交互；可有支持核心画面的次级动作。]
环境与变化：[用“动作＋画面结果”说明环境、构图、信息或权力关系如何响应。]
转场或动机：[如何进入下一镜；叙事动机或图形匹配。]
节奏：[对白、重拍、停顿、冲击或恢复点。]
声音：[必要的音乐、对白、环境或动作音。]
Typography：[可选且必要时才写。]
微场景簇：[可选。仅在加速段写3—5个语义有序的完整画面状态，并说明共同锚点与落回的恢复画面。]
```

## Final title or payoff

```text
【结尾】
[反转、产品结果、角色落点或最终画面。]

[若有标题]清晰显示：[FINAL TITLE]
标题在[时间点]完成，保持[时长]清晰可读；随后随[声音或动作]结束。
```

## Optional multi-segment continuity contract

Use when the film exceeds one H3 generation limit. Repeat this contract inside every independently generated segment.

```text
【跨段连续性】
每段重复锚点：[主体、媒介、配色功能、母题、声音身份。]
本段局部推进：[本段独立完成的建立→升级→恢复或悬念。]
桥接状态：[上一段结尾与下一段开头共享的形状、姿态、轴线、声音或匹配转场。]
参考帧：[若工作流支持且需要精确首帧匹配，列出使用的上一段尾帧。]
```

## Global constraints

```text
【全局要求与负面约束】
总时长：[时长]。时间轴与[音乐／对白／动作]基准一致。
必须保持：[主体、媒介、色彩、空间、文字或品牌锚点。]
条件允许：[可选；可能有帮助但需要控制的故障、粒子、闪帧、分屏、形变等，写明触发原因、用途与恢复点。]
禁止：[只列与当前创意直接冲突或会破坏本片核心结构的内容；不要继承其他项目的失败清单。]
```
