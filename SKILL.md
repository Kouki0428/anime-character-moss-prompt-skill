---
name: anime-character-moss-prompt-skill
description: 用本地 MOSS-Image（ComfyUI + 芝芝/zhizhi LoRA）生成动画角色 CG 的提示词写作与生产技能：layout 编译（summary.meta + 布局锚点框）、自然语言 caption 写法、人物/瞳色/手部/精细度规则、特殊镜头光学词、提示词换发型、「2D 动画角色 × 真实景点照片」合成感配方、负面词、采样参数、放大链与踩坑清单。当用户要求用 MOSS 生图/重抽/写或改 MOSS 提示词，或排查「3D 感、瞳色漂移、手畸形、发虚、黑框、背景/构图/姿势不对」等问题时使用。
version: 1.5.2
---

# anime-character-moss-prompt-skill

MOSS-Image（`moss_image_base_int8_convrot` + CLIP `qwen3.5_9b_int8_convrot` 以 `type: moss_image` 加载 + `flux2-vae`）在本地 ComfyUI 上生成角色 CG 的提示词方法。所有结论来自 2026-12 的实测批次（A–G、MOSS 100c/100d、高清重生成、镜头测试、发型测试、真实景点合成 v1→v6）。

## 何时用 / 不用

- 用：用户说「用 MOSS 生成/重抽/改图」「写/改 MOSS 提示词」「为什么这张 3D 感/瞳色不对/手崩/发虚/黑框/姿势不对」。
- 不用：Anima 模型/LoRA、Qwen-Image 编辑、纯后期修图任务。

## 0. 硬参数与基线（默认值，改前先确认）

- 采样：`steps 50 / CFG 3.0 / euler / sgm_uniform`，20 框 LoRA 强度 1.0；`SkipLayerGuidanceDiTSimple(single_layers="22", double_layers="", 0→1)`。
- LoRA：`zhizhi_moss_v1-000008.safetensors`（ep8，推荐）。**不要加 `ModelSamplingSD3(shift=5)`**（会输出纯噪声）。
- 尺寸：宽高都必须是 16 的倍数。竖图 `1232×1584`（生成）→ RealESRGAN_x4plus_anime_6B ×4 → lanczos 到 `2464×3168`；横图 `1792×1008`（`1280×720` 的放大版；`1920×1080` 因 1080 不是 16 的倍数会被拒）→ `3584×2016`。
- 负面词基线（`NEG`）：
  `nsfw, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, extra arms, extra legs, deformed hands, deformed face, watermark, text, signature, jpeg artifact, blurry, two girls, multiple girls, extra person, duplicate, clone, twins`
  **不要**往负面词里加 `3D/CGI/semi-realistic…`（见 §5 真实合成，会把背景照片也压坏）；只有明确要压人物 3D 时才谨慎小剂量加。
- 种子：同编号重抽沿用 `原 seed + 3000/4000/5000`；不同目的批次用不同号段（如 4xxx 高清近景、5xxx 真实合成、57xx/58xx 版本迭代、61xx/62xx 预留）。
- 工具路径：ComfyUI `E:/ComfyUI-aki-v3/ComfyUI-aki-v3/ComfyUI`，python `E:/ComfyUI-aki-v3/ComfyUI-aki-v3/python/python.exe`，服务 `http://127.0.0.1:8188`；启动要点（TMP/TEMP 指到 zhizhi_run/tmp 等）见 `references/params-and-pitfalls.md`。

## 1. 两条路线：layout JSON（默认） vs caption-only（仅限无角色镜头）

**路线 A（默认，任何带「zhizhi」的图都走这条）**：交给 `compile_prompt.py` 编译成 `{"summary":{"meta":[...],"canvas":"single","caption":"..."},"items":[{"label":"object","caption":"...","bbox":[x1,y1,x2,y2]}...],"bbox_coord_space":"abs_centralized","bbox_format":"yxyx"}`。

```python
draft = {
  "width": 1232, "height": 1584, "bbox_coord_space": "abs", "bbox_format": "xyxy",
  "summary": {"meta": ["anime illustration", "film still"], "canvas": "single", "caption": CAPTION},
  "items": [ {"label": "object", "caption": ANCHOR1, "bbox": [0, 130, 1232, 800]},
             {"label": "object", "caption": ANCHOR2, "bbox": [0, 1180, 1232, 1584]} ],
}
prompt = compile_prompt(draft)   # 返回的是 JSON 字符串，直接喂 CLIPTextEncode
```

- **`meta` 必须有**：`["anime illustration", "film still"]`。`compile_prompt` 的 caption-only 分支（`{"caption": ...}`）**不会带 meta**，会把整张图推入「照片/写实」模式 → 人物变 3D/厚涂。**这是最容易踩的坑。**
- `items` 必须非空（`compile_prompt` 会报 `items must be a nonempty flat array`）；通常放 **2 个环境锚点框**（前景 + 远景），**不要放 character 框**（D 批 100 张验证）。真实景点合成时前景锚点画栏杆/矮墙/椅子/台阶，人物才会真的去扶/坐。
- **换分辨率必须等比缩放 bbox 再重新编译**（见 `scripts/moss_tools.py: scale_draft`），否则框只占中间一小块 → 四周黑框。

**路线 B（caption-only，无角色时）**：只用于「纯镜头/光学测试」「纯背景照片」这类不含固定角色的测试（如 `moss_lens10` 光学、`05` 的 `bg`），直接 `{"caption": ...}` 或纯字符串。

## 2. 人物句：芝芝的固定写法

- 固定公式：`zhizhi, a girl with long golden-blonde twintails and bright blue eyes, is framed from the chest up in the right half, ...`（场景 + 景别 + 姿态全用自然语言写）。
- **蓝眼词至少写两次**（人物句一次、结尾 `sharp focus on her face and bright blue eyes` 一次）。**漏写就会在暖光/逆光时漂成琥珀眼**（D021–D027、D053、D068 全部中招；见 `references/rejected.md`）。
- 闭眼微笑的镜头（如 D025）不需要瞳色词。
- 「发虚」的元凶：人物太小 + `bloom/haze/slightly blurred/misty` 等柔化词 + ESRGAN 只能平滑。对策：人物近/中景、脸部占足够像素，把柔化词换成 `crisp lineart, sharp focus on her face and bright blue eyes`。

## 3. 精细度：D015 那套「2D 动画感 + 精细」的配方

- 结尾（D015 原版，已验证被用户接受为「正常 2D」）：
  `Limited palette of <3 个颜色>, airy painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes, clear soft light.`
  横版全身体可用 `clean brushwork`/`painterly brushwork` 自选，但必须保留 `crisp lineart, sharp focus on her face and bright blue eyes`。
- `meta` 用 `["anime illustration", "film still"]`（不要换掉）。
- ❌ 别用「简化词」：`simple flat blue eyes / flat poster colours / matte / no glossy highlights / no gradients`（v5 用过 → 平涂有了但精细度崩成「低模感」，用户：「精细度不如之前的纯 2D」）。
- ❌ 别用「写实融合词」：`colors lifted so she blends into the photo / bloomed to match daylight / warm light on her shoulder / glow wraps around her` → 人物被拉成 3D 渲染感。
- 适合写进 prompt 的：`drawn as a hand-drawn 2D anime character ... crisp black ink outlines of even weight, flat cel-shaded colours with hard-edged shadow shapes, detailed expressive blue eyes with layered blue tones and bright white highlights, finely grouped hair strands with a simple band highlight, delicate clothing folds, no 3D rendering, no realistic material gloss`。

## 4. 手部规则（用户明确偏好，禁止「头疼砍头」）

- **不要故意藏手 / 不要把手裁出画面来回避畸形**（用户原话：「不要故意隐藏手，这样子不就是头疼砍头吗」）。把手的动作写自然并真的画出来，多抽 1–3 个 seed 换到合格那张。
- ✅ 推荐：**手与物体接触**——扶栏杆、前臂搭石栏、托腮、手搭椅背、手扶石墩、手轻扶红木栏杆、坐台阶一手撑台面。
- ✅ 可接受：自然垂在身侧（arms relaxed at her sides，远景时最安全）。
- ⚠️ 高风险（远景全身时易断臂/糊）：`hands clasped behind her back`、`holding X with one hand, Y with the other`、`one hand pressed to her hair`（D053 v1 三版手都糊；D022 s7022 手臂消失）。
- 花田里「hand hidden among the flowers/blooms」只能是花本身自然遮挡（D022、D024 是用户认可的搭配），**不等于**主动藏手。

## 5. 「2D 动画角色 × 真实景点照片」合成感（v6 最终配方）

目标：像 2D 平涂动画角色被抠出来贴进真实景点照片，再用 PS 调过光（环境色轻染、脚下落影）而不违和，但**不真抠图**——全由提示词一次画出。

- 开头：`An anime illustration in a vertical frame designed like a photo edit: a real travel photograph of <地标> — <远景细节>, <前景细节>.`
- 人物句：`In the foreground zhizhi, a girl with long golden-blonde twintails and bright blue eyes, <与环境互动的姿势>, wearing <outfit>.`
- 2D 风格句（v6 关键，不要简化、不要写实光照词）：见 §3 末。
- PS 调光句：`She is life-size like a real visitor on the spot; the light of the scene only slightly warms and tones her flat colours, and a soft dark contact shadow rests on the ground beneath her shoes, so she sits naturally in the photo while clearly staying a 2D anime drawing.`
- 结尾：`Limited palette of ..., airy painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes, clear soft light, <mood>.`
- 锚点框：景点框（远景，上方）+ **前景道具框**（下方：`the waist-high stone riverside railing ...` / `a green metal park chair ...` / `the red steps ...`），人物才会去扶/坐。
- 姿势必须与环境互动（扶栏杆/靠墙/坐台阶/手搭椅背），**不要笔直站立**（v4 用户：「2b、3b 都不太行，而且动作要和环境更匹配，比如靠着扶手」）。
- 偶发单张背景幻觉（大本钟建筑畸变、无逻辑樱花枝）或单张手崩 → 多抽 1–2 个 seed 挑一张。

## 6. 特殊镜头/光学词：写「光学机制 + 画面后果」

只写镜头名不够，加上它会产生的画面后果。实测 10 个里 9 个一眼成立（纯 caption-only 测试，见 `references/templates.md` 光学词表）：

| 效果 | 关键写法 |
|---|---|
| 鱼眼 | `8mm circular fish-eye` + `horizon and boardwalk bending into a dramatic curve` + `barrel distortion` + `dark vignette in the corners` |
| 长焦压缩 | `300mm telephoto lens from far away, heavy compression` + `a huge low golden sun fills half the sky right behind her head` + `mountain ridges stacked flat like paper cutouts` |
| 大光圈 | `85mm f/1.2 lens portrait, paper-thin depth of field` + `background melts into huge round bokeh discs of amber, rose and teal neon`（**最稳，6/6 可用**） |
| 移轴 | `tilt-shift lens ... only a narrow horizontal band across the middle is in sharp focus and everything above and below melts into soft blur` |
| 超广角仰拍 | `ultra-wide 14mm lens ... ground level looking steeply up, extreme exaggerated perspective` + `lines converge upward` |
| 折返镜 | `500mm mirror lens ... out-of-focus lights become bright glowing donut-shaped rings instead of round discs` |
| 变形宽银幕 | `anamorphic lens ... horizontal anamorphic lens flares ... bright lights smear sideways into long thin horizontal blue lines ... oval bokeh` |
| 旋转散景 | `vintage Petzval lens ... background bokeh swirls in a spiral around the subject ... dark vignette` |
| 慢门拖影 | `long-exposure ... slow shutter of half a second with a tiny pan ... face sharp while hair, skirt, lanterns trail into motion-blur streaks` |
| 微距（弱项） | ⚠️ MOSS 只会给「眼睛大特写」，没有真正微距质感还乱放水滴 → 改「水珠里映出人物」这类具体构图或放弃 |

## 7. 提示词换发型（LoRA 1.0 下即可，已实测）

删掉 `twintails`（以及任何「两侧扎发」描述），把人物句的发型短语换成目标发型：

| 目标 | 写法 | 结果 |
|---|---|---|
| 披散长发 | `golden-blonde hair worn loose, flowing down over her shoulders and back` | ✅ 完全成功 |
| 高马尾 | `long golden-blonde hair tied back into a high, swinging ponytail` | ✅ 基本成功（常偏单侧） |
| 丸子头 | `gathered up into a high round bun with soft wisps at her temples` | ⚠️ 易成半扎丸子（头顶有丸子，两侧/脑后长发仍在披着）；要全盘起需改写得更绝对或降 LoRA 强度（待验证） |
| 水母头 | `in a jellyfish cut: a short rounded bob on top with long, straight strands falling down past her shoulders` | ✅ 成功 |
| 波波头 | `in a chin-length bob with soft bangs` | ✅ 成功 |
| 双钻头 | `twin drills, two thick spiral ringlets curling down from each side of her head` | ✅ 成功 |

规律：专有名词（bob / drills / jellyfish cut）最有效；越「收」的发型越易被 LoRA 长发拉回一点。

## 8. 每批出图后的验证清单（抽检必看）

1) 瞳色：蓝眼？（漏写→琥珀眼） 2) 有无黑框/白边/画幅错？ 3) 手/手臂：露出的手指数量与关节正常、无断臂？ 4) 发型、服装是否漂移？ 5) 是否多人/克隆/文字水印？ 6) 清晰度：有无发虚/过曝/过度平滑？ 7) 构图与姿势是否按 prompt 做了（尤其互动姿势、回头看镜头、倒影方向等）？ 8) 背景地标是否端正无幻觉？

## 9. 常见故障 → 对策

| 症状 | 根因 | 对策 |
|---|---|---|
| 人物 3D/厚涂/写实化 | caption-only 丢了 meta；或用了「照片/真实材质/自然光/颗粒/融合/提亮」词 | 走 layout + `meta=["anime illustration","film still"]`；删写实融合词；人物句加 §3 的 2D 风格句 |
| 精细度低/像低模 | 用了 `simple flat / poster colours / matte / no glossy highlights` 等简化词 | 换回 §3 精细 2D 动画风格句 + D015 tail |
| 瞳色漂移（琥珀/褐） | 人物句漏 `bright blue eyes` | 人物句 + 结尾各写一次 |
| 手糊/多指/断臂 | 远景 + 复杂自指动作 | §4 规则；改「手与物体接触」；换 seed |
| 发虚 | 人物小、柔化词、ESRGAN 只平滑 | 近中景、去 bloom/haze、加 crisp lineart 词 |
| 四周黑框 | 换分辨率没重算 bbox | 等比缩放 bbox 重新 compile |
| 姿势僵硬/悬空/比例差 | 没写互动、没前景锚点、没接地影 | §5：互动姿势 + 前景锚点 + life-size/contact shadow 句 |
| 背景地标畸变/幻觉 | 单张偶然 | 同 prompt 换 1–2 个 seed |
| 后处理 | — | 竖图 1232×1584→ESRGAN→2464×3168；横 1792×1008→3584×2016 |

## 10. 维护协议（每次生图都要遵守）

- 当用户说某张图「不错 / 可以 / 好 / 保留正式 / 选它」：把它的 **提示词原文（caption+meta+锚点框）、seed、分辨率/放大链、参数、why it works** 追加进 `references/accepted.md`，并把可复用的新写法提炼进本文件相应小节（标出处编号，如「来自 L03」），在 `CHANGELOG.md` 记一行。
- 当用户明确说某张图/某个提示词「有大问题 / 不行 / 3D 感重 / 崩了」：把它的提示词要点、问题现象、根因、改法写入 `references/rejected.md` 与本文件 §9，必要时在 §3/§4/§5 加「不要这样写」。
- 每次更新后 `git add/commit/push`（仓库 `anime-character-moss-prompt-skill`）。
- 不要把未验证的猜测写进规则；标明「实测」或「待验证」。

## 11. 多格漫画 / 分镜（实测 2026-12-30：3 个四格故事，2 个 9.5 分 / 1 个 8 分）

- 用 Layout 的 `canvas:"multi_panel"`：**每格一个 `label:"object"` item**（bbox=格子区域，caption 以 `Panel 1 (top-left): ...` / `Strip 1: ...` 开头写清场景+动作+表情+背景），**每个气泡一个 `label:"text"` item**（`caption` 写气泡位置+样式，`text` 写中文台词原文，`bbox` 放进对应格子内）。中文气泡字**逐字正确**（14/14）。
- **2×2 网格一律「左→右、上→下」**：caption 明写 `panel 1 is the top-left panel, panel 2 the top-right panel, panel 3 the bottom-left panel and panel 4 the bottom-right panel`。用日式右→左顺序时**下排两格会对调**（B 初版 4/10、C 初版 7.5/10）；**竖条四格最稳**（4 条横带从上到下，一次 9.5 分）。
- **负面词换 `NEG_COMIC`**：去掉 `text, signature, watermark`（会压掉气泡字）和 `two girls, multiple girls, extra person, duplicate, clone, twins`（双人同框）。
- 台词每条 ≤ 8 个汉字；`summary.meta`：黑白 `["manga","comic page","black and white manga"]`（竖条可加 `yonkoma`），彩色 `["manga","comic page","anime illustration"]`。
- 风险：格内手部畸形（抱猫手粘连）、跨格服装/发型漂移 → caption 写死 `wears <outfit> in every panel`，简单手部动作，多抽 seed。
- 详见 `references/comic-multipanel.md`（含网格坐标、模板、已登记案例）；脚本 `lora_tools/zhizhi_run/moss_comic.py`、`moss_comic_fix.py`；产物 `outputs/moss_comic_test/`。
- **日漫短篇（右→左多格，6 页实测 6/6 对位，v1.3.0 补充）**：summary 开头写 `Read in Japanese manga order, right to left and top to bottom.` 并逐格列明位置（`Panel 1 is the wide panel across the top; panel 2 is the bottom-right panel; panel 3 is the bottom-left panel.`），每条 item caption 以 `Panel N (位置):` 开头。版式：上宽+下2、上2+下2、上宽+中2+下宽、上2+下宽都成立。`label:"text"` 可画四种：对话气泡 / 思考泡（cloud dots）/ 旁白框（rectangular narration box）/ 拟声词（sound effect characters with no bubble）。**黑白还是彩色由 caption 的颜色词决定**（meta 写 black and white 也压不住 黄雨衣/红项圈/金铃铛 → 出彩漫）；要黑白就别写颜色词。RTL 非 100% 稳定，生成后必须逐页复核格子对位，错位换 seed 重抽。脚本 `lora_tools/zhizhi_run/moss_comic_story.py`；产物 `outputs/moss_manga_story/`。

## 12. 画风与头像（实测 2026-12-30：20 种画风各 1 张 + 10 张头像）

**头像（1024×1024，10/10 构图合格）**：`meta ["anime illustration","film still"]` + 1 个 `label:"character"` item（bbox `[176,96,848,992]`）+ `close-up bust portrait … head and shoulders centred, facing the viewer` + 表情/服装/道具/背景 + D015 式 tail。睁眼/眨眼/闭眼/戴帽/戴眼镜/猫耳都稳（9–9.5 分）；**鼓腮、惊讶这类"嘴型+眉眼变化"容易丢嘴、不夸张（7–7.5）→ caption 明确写嘴部（`cheeks puffed and mouth pursed`、`mouth open in a round O`）并重抽**。1024×1024 约 80–90s/张。
**社媒头像·可爱小动作（v1.5.0，用户反馈 A03/A04 初版「3D 感太重」后重做）**：① ~~加 `Flat 2D anime cel illustration: … no 3D rendering, no soft airbrush, no photoreal shading, no glossy plastic look.`~~ —— **用户实测否决（v1.5.1，种子 9723/9724/9731/9732/9742/9743 仍「都带有 3D 感」）：否定句里的 3D / rendering / shading / glossy 会被当 3D 线索，纯色底+方形大头特写也像 3D 手办**。→ 按 v1.5.1 做法（见下）用 D015 尾句 + 实景背景 + 1232×1584 竖图生成后裁 1024 方形；② 嘴型/手势必须写成机制：鼓腮 `her cheeks puffed out round like a balloon in a cute sulky pout, lips pressed into a tiny tight hmph`（一次成）、惊讶 `small round open mouth … both hands lifted to her cheeks`、猫爪 `both hands raised beside her cheeks with fingers curled inward like little cat paws, both hands drawn the same way`；③ 可爱动作实测：比耶 Wink 9、猫爪双手 9、双手托腮 8.5、双手捧脸惊讶 8、挥手 7.5、鼓腮+小拳头 7.5–8 —— 手势头像可行，注意一手变形的风险多抽 1 个 seed；同套头像服装/背景每张要写同一句才统一。
**头像 2D 版最终配方（v1.5.1，用户要求「2D 效果 + 原皮」后的第 3 批，种子 9751–9755）**：`meta ["anime illustration","film still"]`；caption = `A soft anime illustration in a vertical frame: a close-up bust portrait of zhizhi, a girl with long golden-blonde twintails and bright blue eyes, head and shoulders centred, facing the viewer, wearing a white sailor-style school blouse with a white sailor collar and a yellow ribbon, a soft yellow knitted cardigan worn open over it with long sleeves, and a blue pleated skirt, <表情+手势>, behind her <实景背景（樱花街道/春日公园/阳光房间）>. Limited palette of …, airy painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes, clear soft light.`（1200 词以内，**全句不出现 3D / render / shading / glossy / cel / shadow 等词**）；先 1232×1584 生成再裁 1024×1024（裁切 y0≈180）。复核 8.5–9：A04 惊喜捧脸 9、A03 鼓腮+小拳头 8.5（`cheeks puffed out full of air like a little hamster … lips pressed tight in a tiny hmph` 一次成）、A11 比耶 8.5、A12 猫爪 8；四张服装均为原皮未被换色。产物 `outputs/moss_avatar_test/原皮2D_*.png`；脚本 `moss_avatar10c.py`。
**「原皮」的准确定义（v1.5.2，用户纠正「现在这个不是原皮，是需要开衫的」）**：以 LoRA 训练数据标签为准 —— `white sailor collar, yellow ribbon, yellow cardigan, long sleeves, blue pleated skirt`（白色水手领 + **黄色**蝴蝶结 + **黄色针织开衫** + 长袖 + 蓝色百褶裙；即：白水手服外搭黄色开衫、领口黄蝴蝶结）。自然语言写法：`wearing a white sailor-style school blouse with a white sailor collar and a yellow ribbon, a soft yellow knitted cardigan worn open over it with long sleeves, and a blue pleated skirt`。**不要写成藏青领 + 红领结、不要漏掉黄色开衫**（v1.5.1 曾写错）。带开衫重做（种子 9761–9764）复核：四张服装均齐、2D 8.5–9、A12 猫爪 8.5、A04 8.5–9、A03 8.5、A11 8（V 手势偏像挥手，可重抽）。产物 `outputs/moss_avatar_test/原皮开衫_*.png`。

**画风词命中率（同一主题、同一结构，只换风格词；1232×1584，1 个 character item `[236,60,996,1520]`）**
- 稳（9–10）：简笔画 `simple doodle / marker drawing`（10）、赛璐珞 `anime screencap / cel shading`（10）、厚涂 `anime key visual / airy painterly brushwork`（10）、Q版 `chibi`（9）、少女漫 `shoujo manga`（9）、少年黑白漫 `manga / black and white manga`（9）、铅笔素描 `pencil sketch / graphite`（9）、波普 `pop art`（9）、3D 卡通 `3D cartoon / 3D render`（9）、浮世绘 `ukiyo-e / woodblock print`（9）、绘本 `storybook illustration`（8.5）、国风水墨 `shuimo / chinese ink wash`（8）、黏土定格 `claymation / polymer clay`（8）、蜡笔 `crayon drawing`（7）。
- 易漂（6–7，需补机制词，待验证）：**水彩**（只写 `watercolor painting` → 仍是薄涂数字插画；补 `wet-on-wet bleeding edges / cold-press paper grain / white unpainted margins`）；**扁平矢量**（会留动漫描线 → `no outlines, geometric shapes only`）；**古典油画**（动漫脸压不住 → 只能到"厚涂油画感"）；**街头涂鸦**（只涂墙不涂人 → `figure painted with spray paint, bold black spray-paint outlines`）；**剪纸纸艺**（退化成扁平插画 → `cut paper edges, drop shadows between layers`）；**像素画**（像缩小图 → `limited palette, uniform pixel grid, crisp square pixels`）。
- 详见 `references/templates.md` §T8 画风词表；产物 `outputs/moss_style_test/`、`outputs/moss_avatar_test/`；脚本 `moss_style20b.py`、`moss_avatar10.py`。

## 13. 参考文件

- `references/accepted.md`：被用户认可的好图档案（完整提示词 + seed + 结论）。
- `references/rejected.md`：被否的提示词/版本与教训。
- `references/comic-multipanel.md`：多格漫画/分镜专章（multi_panel + 气泡 text + 网格坐标 + 模板 + 案例）。
- `references/templates.md`：可套用的模板、光学词表、发型词表、真实景点 v6 模板。
- `references/params-and-pitfalls.md`：环境、启动命令、尺寸、放大、工具怪癖（media_read 429 等）。
- `scripts/moss_tools.py`：编译 layout、缩放草稿 bbox、构图、放大等可直接调用的函数。
- `CHANGELOG.md`：版本与每次 skill 更新记录。
