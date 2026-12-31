# rejected.md — 被否的提示词 / 版本与教训

> 规则：用户明确说「不行 / 大问题 / 3D 感重 / 崩了 / 重新抽」的，登记在此：现象 → 当时怎么写的 → 根因 → 改法。
> 这里的每条都应回写到 `SKILL.md` §9 故障表或相应小节。

---

## R1. D 批（moss_cg100d）D021–D027、D053、D068 等 90 张 —— 瞳色漂移 / 手畸形 / 发虚
- 用户：「D021 之后大部分都不行：眼睛颜色不对、手畸形、发虚」。
- 当时写法：summary 里人物句只写了 `long golden-blonde twintails`，**没写 blue eyes**（只有 D011–D020 写了 `...twintails and bright blue eyes`）；手部动作写了 `hands clasped behind her back` / `holding a dandelion clock up near her lips with one hand and her hair back with the other` / `one hand pressed to her hair, the other arm raised against the spray`；柔化词 `slightly blurred` / `soft bloom` / `luminous haze` / `misty`。
- 根因：
  1) 瞳色：MOSS + LoRA 锁不住眼睛颜色，暖光/逆光/侧脸/人物小时漂成琥珀色（实测 D021 s4021、D068 s5068 琥珀；对照同提示词加回 `bright blue eyes` 后 27/27 全部蓝眼）。
  2) 手：远景（人物占画面 1/5–1/4）下复杂自指动作 → 手指糊/粘连/手臂断层（D022 s7022 手臂消失）。
  3) 发虚：人物小 + 柔化词 + ESRGAN 只平滑不回补细节。
- 改法：人物句 + 结尾各写一次 `bright blue eyes`；手改为「手与物体接触/自然垂放/藏在花丛」(见 SKILL.md §4)；删柔化词、加 `crisp lineart, sharp focus on her face and bright blue eyes`。
- 注：D022 s7022 手臂断层 / s8022、s9022 可用 → 同 prompt 多抽 seed 能救。

## R2. D053 v1（moss_d_hires2，s7053/s8053/s9053）
- 用户：「现在的53的手还是有一点问题，重新抽」。
- 当时写法（v2/hires2 里）：`turning her head back toward the viewer with a laugh ... her shoulders raised against the spray and her hands tucked behind her back`。
- 现象：s8053 双手在身前交叠糊成肉块；s7053/s9053 手几乎全藏、看不出。
- 根因：`hands tucked behind her back` 在全身景 + 侧身回眸下极不稳定。
- 改法：见 R3。

## R3. D053 v3（moss_hires3，s10053/s11053/s12053）—— 把构图改半身让手「自然出画」
- 我当时的改法：`is framed from the waist up ... her arms hanging relaxed at her sides with her hands below the bottom edge of the frame`。
- 用户：「不要故意隐藏手，这样子不就是头疼砍头吗？重新再来3张53的」。
- 根因：回避问题（把手裁掉）不是解法。
- 改法（v4）：半身 + 手真的做动作：`one hand pressing her windblown hair down on top of her head and her other hand raised beside her cheek with the palm out to shield her face from the spray` → 3 抽 1 中：s15053 双手都画出且结构自然（9.5/10 复核）；s13053/s14053 头顶手糊成团（换 seed 即可）。
- 结论：**禁止用「藏手/裁手/手在画外」来规避手畸形**；给手一个与物体/自身接触的简单动作并多抽 1–3 个 seed。

## R4. 「真抠图 + 合成 + 调光」流水线（moss_cutout_gen.py / moss_cutout_compose.py）
- 用户：「当然我没有让你实际抠角色，我指的只是这种效果」。
- 根因：用户描述的是「效果」，不是要一条真实抠图/合成流水线。
- 改法：回到纯提示词（见 R5–R9、SKILL.md §5）。

## R5. 真实景点合成 v1（moss_real10.py，seed 5101–5103 等）
- 用户：「先停一下，现在的角色是3D的感觉，而不是2D的感觉，你重新生成」。
- 当时写法（caption-only 字符串，无 meta）：
  `An anime-in-real-life composite photo ... a real travel snapshot taken on a 35mm camera at the Bund promenade ... composited into this real photograph ... wearing ... She keeps flat cel shading and clean outlines, looking like a 2D illustration pasted into the real world, her colors slightly lifted so she blends into the photo.` / 02 还有 `slightly bloomed to match the daylight`、`warm golden light touching her shoulder`、`billboards' glow wraps around her edges`。
- 根因：**caption-only 丢了 `summary.meta=["anime illustration","film still"]`**，加上「photo / real textures / natural daylight / camera grain / 提亮融入 / glow wraps」把整张图拉进照片写实模式 → 人物变成 3D/CG 渲染感。

## R6. v2（moss_real10b，seed 5201–5203）—— 加 flat 2D 词 + NEG 压 3D，仍是 caption-only
- 用户：「停一下，现在还是3D感的角色，你再重新生成」。
- 当时写法：caption-only 字符串，加了 `flat 2D anime girl ... even black ink outlines ... no gradients on her` + NEG2（`3D, CGI, figurine, nendoroid, plastic skin, glossy, airbrush, soft gradient shading...`），并把人物衣着都改成非白色。
- 根因：没 meta，仍然 3D 化（NEG 压不住）。

## R7. v3（moss_real10c，seed 5401–5410）—— 恢复 meta + 布局锚点框
- 用户：「好了一点，但是还是有3D的感觉，我要的是那种类似2D的角色抠出来，放到现实画面中，然后通过ps调整一下光照，使她看起来不违和的那种感觉」。
- 现象：二审 8.5/10 平涂，但用户仍见 3D 感。
- 根因：背景仍是「real travel photograph / real sky / real textures」+ 缺少「像修图作品」「轻微暖调/落影」之类提示；人物姿势/互动也没写。
- 改法：见 v4/v5/v6。

## R8. v4（moss_real10d，A/B 两版；seed 5601–5603）—— 「designed like a photo edit + hand-drawn 2D anime cutout」
- 用户：「1b相对还可以，但是角色2D动画感还是不够，但是2b，3b都不太行，而且动作要和环境更匹配，比如靠着扶手或者之类的」。
- 现象（02 大本钟 / 03 悉尼）：人物笔直站立正面微笑（像拍证件照）、无接地影（悬空）、悉尼那张人物比背景比例大得离谱（像巨人）、无环境光/帽子阴影；02 的描边和上色干净但姿态死板；边缘还有白晕。
- 根因：没写「与环境互动的姿势」；没有前景道具锚点框（位置/高度没依据）；没有 life-size / contact shadow 句；「Pasted over the photograph ... cutout」只剩「贴纸」没用「互动」。
- 改法：见 v5/v6：写互动姿势（扶栏杆、前倾靠、托腮、坐台阶）+ 新增前景道具锚点框 + life-size + contact shadow + 轻微环境色染。

## R9. v5（moss_real10e，seed 5701–5710）—— 加了互动姿势，但走了「极端简化平涂」路线
- 用户：「4，10还可以，5、6的3D效果还是太重了，同时现在的芝芝的角色的精细度和之前的完全的2D的相比还是不太行」。
- 当时写法（v5）：`... flat hand-drawn 2D anime cel cut out and pasted into the photo: bold uniform black outlines, flat poster colours, one hard-edged shadow tone per colour, simple flat blue eyes with one small white highlight dot, matte paper-like finish, no gradients, no glossy hair highlights, no airbrush, no rim light, no 3D.`
- 症状：
  - 04 晴空塔、10 圣托里尼 OK（8.5–9）；05 埃菲尔 6.0（黄色毛衣上塑料白高光、脸过白、坐姿双手放膝僵硬、头身比偏小）；06 富士 5.5（毛衣软阴影、腮红喷枪感、头发油亮、扶栏杆的手略糊）。
  - 所有 v5 的精细度都被「simple flat blue eyes / poster colours / matte / no glossy highlights」压低了（用户：「精细度…还是不太行」）。
- 根因：把「2D 感」理解成「简化」；其实 D015 那种「硬边赛璐璐 + 精细线稿/多层蓝眼/发丝分组」才是用户要的 2D；坐姿双手交叠在腿上易出塑料高光/手糊。
- 改法（v6 / R10 之后的最终版）：去掉简化词，换回 §3 的精细 2D 动画风格句 + D015 tail；05 改「侧坐铁椅、一手搭椅背、脚踝交叉」；06 改「手轻扶红木栏杆」。v6 实测：05 6.0→8.0；06 5.5→9.0；其余 8 张 8.5–9，精细度「与 D015 相当」。

## R10. v6 首抽仍偶发：02 s5802 背景建筑畸变+手崩；04 s5804 樱花枝突兀；04 v6r1 s5823 丢了樱花/隅田川
- 不是提示词整体失败，是单张偶然 → 同 prompt 多抽 1–2 个 seed 挑一张（02 补抽 s5821 解决；04 沿用用户已认可的 v5 s5704）。
- 结论：任何单张「背景地标畸变 / 多手 / 缺元素」都优先用换 seed 处理，不要急着改提示词。

## R11. 镜头测试里的弱项：06 微距（moss_lens10，s4106，caption-only）
- 现象：只是一张「眼睛大特写」，没有真正微距质感；左上金发上悬空一颗水滴、眼角边缘粗糙（我的复核判「否」）。
- 教训：macro/微距在这套模型下是弱项；若要做，改为具体构图（如水珠里映出人物倒影）或放弃；不要把 `5:1 magnification` 当真。

## R12. 项目早期踩坑（来自更早批次，已固定为规则）
- 加 `ModelSamplingSD3(shift=5)` → 输出纯噪声。
- 换分辨率不重算布局框（bbox 不缩放）→ 四周黑框（必须等比缩放后重新 `compile_prompt`）。
- `1920×1080` 作为生成分辨率 → 被拒（1080 不是 16 的倍数）；横版用 `1792×1008`。
- 纯 MOSS（无 LoRA）时期：写「两侧扎小束」会被打回标准双马尾；删掉扎发词变披发成功但易出克隆人/Q 版 → 结论：发型用专有名词写、保留 meta、多抽 seed（见 SKILL.md §7）。

## R13. 头像 A03 鼓腮小生气 / A04 惊讶睁大眼（初版，2026-12-30）
- **用户反馈**：「3，4 的 3D 感太重」；同时要「可以用作社交媒体的头像、带一点可爱的小动作」。
- **现象**：A03 没画嘴、只剩符号，像嘟嘴；A04 上眼睑下压、不夸张；两张都有偏 3D/柔光质感（评分 7 / 7.5）。
- **原因**：头像初版 prompt 只有 `airy painterly brushwork…` 的 D015 式尾部，没有任何"平涂/无 3D"约束；嘴型动作只在句子中轻描淡写（`pouting with her cheeks puffed out`），模型只画了符号没画鼓腮。
- **改法（已生效）**：加 `Flat 2D anime cel illustration: bold clean black ink outlines, flat bright colours with hard-edged two-tone cel shadows, simple shapes, no 3D rendering, no soft airbrush, no photoreal shading, no glossy plastic look.`；鼓腮第一次重做（s9723）仍丢鼓腮（6.5），第二次改成 `her cheeks puffed out round like a balloon in a cute sulky pout, lips pressed into a tiny tight hmph, one small clenched fist raised beside her chin` 才画出来（7.5–8）；惊讶改成 `both hands lifted to her cheeks` → 8。
- **顺带**：可爱小动作头像（比耶 Wink 9、猫爪双手 9、双手托腮 8.5、挥手 7.5）——手势要写清哪只手/手指状态；`both hands drawn the same way` 可减少一手变形（A12 初版左手像红色爪套 7 → 改写后 9）。

## R14. 头像 v2「FLAT2D 平涂句」整批（种子 9723/9724/9731/9732/9742/9743，2026-12-30）
- **用户反馈**：「9723，9724，9731，9732，9742，9743 都带有 3D 感不太行，我要的是 2D 效果的……而且要使用原皮」。
- **当时写法**：在人物句后加 `Flat 2D anime cel illustration: bold clean black ink outlines, flat bright colours with hard-edged two-tone cel shadows, simple shapes, no 3D rendering, no soft airbrush, no photoreal shading, no glossy plastic look.`；纯色背景（粉/黄/紫/奶油）+ 1024×1024 方形大头；服装混用开衫/粉缎带。
- **问题**：AI 复核当时给了 8.5–9 的「2D 平涂分」但用户仍觉 3D 感重——复核模型对「3D 感」不可靠，以用户肉眼为准。原因推测：① 否定句里的 3D / rendering / shading / glossy 等词被模型当成 3D 线索（越写越「渲染」）；② 纯色底 + 方形大头特写 = 3D 手办/渲染头像既视感；③ 非原皮服装让「这是芝芝本人」的锚点（D 批 LoRA 数据）变弱。
- **改法（第 3 批 v3，种子 9751–9755，用户尚未最终确认）**：删掉整句 FLAT2D（任何位置不出现 3D/render/shading/glossy/cel/shadow 词）；用 D015 被认可的尾句 `… airy painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes, clear soft light.`；背景改实景（樱花街道 / 春日公园 / 樱花庭院 / 阳光房间）；服装回原皮 `white sailor-style school blouse with a navy collar and a red ribbon`；1232×1584 竖图生成后居中裁 1024×1024。
- **附带**：鼓腮在 v3 第一版（s9751）又没鼓起来 → 换 `her cheeks puffed out full of air like a little hamster … lips pressed tight in a tiny hmph`（s9755）后成立。

## R15. 头像「原皮」写错：藏青领 + 红领结、无开衫（种子 9751–9755，2026-12-30）
- **用户纠正**：「现在这个不是原皮，是需要开衫的」。
- **错在哪**：把原皮写成了 `white sailor-style school blouse with a navy collar and a red ribbon`（无开衫、领结红色）。查 LoRA 训练数据（`dataset/zz_*.txt`、`dataset_v2/syn_*.txt`）里原皮标签是 **`white sailor collar, yellow ribbon, yellow cardigan, long sleeves, blue pleated skirt`** —— 白水手领、**黄**蝴蝶结、**黄**色针织开衫、长袖、蓝色百褶裙。
- **正确写法**：`wearing a white sailor-style school blouse with a white sailor collar and a yellow ribbon, a soft yellow knitted cardigan worn open over it with long sleeves, and a blue pleated skirt`（item 也要同步写 `white sailor collar with yellow ribbon, soft yellow knitted cardigan, long sleeves`）。
- **重做（种子 9761–9764）**：四张原皮齐全、2D 8.5–9；A12 猫爪 8.5（右手手指分界略糊）、A04 8.5–9、A03 8.5（情绪偏"鼓劲"）、A11 8（V 手势不标准像挥手，可换措辞重抽：`index and middle fingers raised in a clear V sign`）。
- **教训**：写「原皮/换装」之前先翻 `lora_tools/zhizhi_run/dataset*/` 的标签原文，别凭印象写。
