# 多格漫画 / 分镜（MOSS Layout `canvas:"multi_panel"` + `label:"text"` 气泡）

实测 2026-12-30：3 个四格故事（A 竖条黑白 9.5/10、B2 彩色 2×2 8/10、C2 黑白 2×2 9.5/10）。
产物：`outputs/moss_comic_test/`；脚本 `lora_tools/zhizhi_run/moss_comic.py`、`moss_comic_fix.py`（直接复用）。

## 1. 一句话结论
MOSS 可以**一次生成整页多格漫画**：格子数、边框、留白、分镜剧情、**中文气泡台词逐字正确**（实测 14/14 个气泡全对）；主要残留风险是格内手部畸形和跨格造型漂移。

## 2. 硬规则

1. **2×2 网格一律「左→右、上→下」**，summary caption 必须写死格位：
   `read normally from left to right and from top to bottom: panel 1 is the top-left panel, panel 2 the top-right panel, panel 3 the bottom-left panel and panel 4 the bottom-right panel.`
   - 用日式右→左（"top-right → top-left → bottom-right → bottom-left"）的下排两格会被对调（B 初版：画与气泡对调 4/10；C 初版：第 3/4 格画面对调 7.5/10），上排正常。
2. **竖条四格最稳**：4 条横带按上到下顺序列 4 个 object item，caption 用 `Strip 1: ... Strip 4:`（A 版一次 9.5 分，无需修正）。
3. `summary.canvas` 必须 `"multi_panel"`；`width/height` 仍须 16 倍数（1232×1584 竖版整页 OK）。
4. `summary.meta`：黑白竖条 `["manga","yonkoma","black and white manga"]`；黑白 2×2 `["manga","comic page","black and white manga"]`；彩色 2×2 `["manga","comic page","anime illustration"]`。
5. **每个格子一个 `label:"object"` item**（bbox=该格区域），caption 以 `Panel N (top-left): ...` 或 `Strip N: ...` 开头，写清：场景、谁、动作、表情、背景、氛围；人物写 `zhizhi, a girl with long golden-blonde twintails and bright eyes`（黑白稿写 `long twintails of light-coloured hair`）。
6. **每个气泡一个 `label:"text"` item**：`caption` 写气泡位置+样式，如
   `A speech bubble at the upper left of panel 1, White speech bubble with black outline and a small tail, containing bold hand-lettered Chinese text`；
   `text` 写台词原文（literal，可含 `——！`、`……`、`。`）；`bbox` 放在对应格内空白处。台词每条 ≤ 8 个汉字最稳。
7. **负面词用 `NEG_COMIC`**（脚本里已定义）：去掉 `text, signature, watermark`（会压掉气泡字）和 `two girls, multiple girls, extra person, duplicate, clone, twins`（两个角色同框时）。
   其余沿用 `nsfw, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, extra arms, extra legs, deformed hands, deformed face, jpeg artifact, blurry`。
8. 参数不变：50 steps / CFG 3.0 / euler / sgm_uniform / SLG 22 / LoRA ep8 1.0。

## 3. 网格坐标（1232×1584，边距 24，格间距 16）

- **竖条四格**：x `[24,1208]`；y 依次 `[24,396] [412,784] [800,1172] [1188,1560]`
- **2×2（左→右、上→下）**：
  - P1 左上 `[24,24,608,784]`；P2 右上 `[624,24,1208,784]`
  - P3 左下 `[24,800,608,1560]`；P4 右下 `[624,800,1208,1560]`
- 气泡 bbox 示例（格内上方留白）：P1 `[70,60,560,180]`；P2 `[680,60,1160,180]`；P3 `[60,860,560,980]`；P4 `[660,860,1160,980]`（按画面微调）。

## 4. 模板（python，直接改 `moss_comic.py`）

```python
NEG_COMIC = ("nsfw, worst quality, low quality, bad anatomy, bad hands, extra fingers, "
             "missing fingers, extra arms, extra legs, deformed hands, deformed face, jpeg artifact, blurry")
BUBBLE = "White speech bubble with black outline and a small tail, containing bold hand-lettered Chinese text"
draft = {"width": 1232, "height": 1584, "bbox_coord_space": "abs", "bbox_format": "xyxy",
  "summary": {"meta": ["manga", "comic page", "black and white manga"], "canvas": "multi_panel",
              "caption": "...2x2 grid ... read left to right, top to bottom: panel 1 top-left, panel 2 top-right, ..."},
  "items": [
    {"label": "object", "caption": "Panel 1 (top-left): scene, zhizhi, action, expression, background ...", "bbox": [24,24,608,784]},
    {"label": "text", "caption": "A shout bubble at the upper right of panel 1, " + BUBBLE, "text": "台词", "bbox": [120,60,580,180]},
    # ... P2, P3, P4
  ]}
prompt = compile_prompt(draft); graph["5"]["inputs"]["text"] = NEG_COMIC   # 负面词换掉
```

## 5. 已登记案例
- ✅ A `A_yonkoma_sunday_s7101`（黑白竖条 9.5/10）：黑白竖条四格一次成功。
- ✅ C2 `C2_vending_machine_s7203`（黑白 2×2，左→右 9.5/10）：完美修复下排对调。
- ✅ B2 `B2_rainy_kitten_s7202`（彩色 2×2，左→右 8/10）：顺序气泡全对，第 4 格抱猫手粘连；备选 s7302 无手崩但发型/服装/画风漂移（7/10）。
- ❌ B 初版 `B_rainy_kitten_s7102`（右→左 4/10）、C 初版 `C_vending_machine_s7103`（右→左 7.5/10）：下排两格对调。

## 6. 已知弱点与对策
- 格内手部畸形（抱猫/抱物）→ 用简单动作词（双手捧着 / 抱住 / 手扶栏杆）；多抽 1–2 个 seed；或把该格改成近景特写。
- 跨格服装/发型漂移（黄雨衣→开衫；单马尾→双马尾）→ summary caption 加一句 `zhizhi wears her <outfit> and has her hair in <style> in every panel (where she appears)`。
- 一个角色不出现的格子（如只画猫）→ 明确写 `no people in this panel`。
- 「自己淋湿」这类因果动作经常只画动作不画结果 → 把结果写成可见状态（`her shoulder is soaked, water dripping from her hair`）。

---

## 7. 日漫短篇测试（6 页，右→左多格，2026-12-30 第二批）

产物：`outputs/moss_manga_story/`（《雨停之后》6 页）；脚本 `lora_tools/zhizhi_run/moss_comic_story.py`。
**结果：6/6 页日式阅读顺序（右→左、上→下）全部对位，12/12 条文字（气泡/思考泡/旁白框/拟声词）全对。** 每页 1 次生成，未重抽。

**可行写法（与 §2 的 RTL 教训并存，务必看）**
- summary caption 开头写死：`Read in Japanese manga order, right to left and top to bottom.` 然后**逐格列明位置**：
  `Panel 1 is the wide panel across the top; panel 2 is the bottom-right panel; panel 3 is the bottom-left panel.`
  （4 格如：`Panel 1 is the top-right panel; panel 2 is the top-left panel; panel 3 is the bottom-right panel; panel 4 is the bottom-left panel.`）
- 每条 item caption 以 `Panel N (位置):` 开头（如 `Panel 2 (bottom-right): close-up of ...`）。
- 本批用过的版式（都成立）：3 格 = 上宽 + 下 2；4 格 = 上 2 + 下 2（右→左 2×2）；4 格 = 上宽 + 中 2 + 下宽；3 格 = 上 2 + 下宽。
- **RTL 不是 100% 稳定**：第一批四格测试里右→左 2×2 曾把下排对调（§5 的 B/C 初版）。所以每页生成后要复核「哪格画了什么」，错位就换 seed 重抽；反正每页约 2.5 分钟。

**label:"text" 的四种用法（全部实测成立）**
| 类型 | caption 写法 | 例 |
|---|---|---|
| 对话气泡 | `A white speech bubble with black outline and a small tail at the {位置}, containing bold hand-lettered Chinese text` | 「你也在躲雨吗？」「小铃，你回来啦。」 |
| 思考泡 | `A round thought bubble with small cloud dots trailing toward zhizhi, at the {位置}, containing hand-lettered Chinese text` | 「……在等谁呢？」 |
| 旁白框 | `A rectangular white narration box with thin black border at the {位置}, containing neat printed Chinese text` | 「梅雨季的第九天」「雨停了。」「雨还在下。」 |
| 拟声词 | `Bold hand-lettered sound effect characters with no bubble at the {位置}, playful manga lettering` | 「叮铃」「叮铃叮铃」 |

**黑白 vs 彩色由 caption 的颜色词决定**：meta 写 `["manga","comic page","black and white manga"]` 也压不住——只要 caption 写了 黄雨衣 / 红项圈 / 金铃铛 / 橙粉夕阳 等颜色词，就会出成全彩日漫（本批 6 页全是低饱和暖色调彩漫，画风统一、也好看）。要严格黑白：caption 不写颜色词，改灰度描述（`her raincoat is light grey with screentone`），这条「待验证」。

**其他经验**
- 同一道具（`a small white cat with a tiny red collar and a small golden bell`）每格复述一遍可保持前后一致；人物首次出现写全描述、之后只写 `zhizhi`。
- 格内动作细节（如「猫突然停步竖耳」）偶尔被画成别的动作——不崩就接受，或改词重抽。
- 6 页是 6 次独立生成、独立 seed（8101–8106），脚本 PAGES 字典按页配置，可只重抽单页：`python moss_comic_story.py 3`。
