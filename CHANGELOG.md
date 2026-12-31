# CHANGELOG

## v1.5.2 — 2026-12-30
- 用户纠正「不是原皮，需要开衫」→ R15：原皮按 LoRA 数据集标签 = `white sailor collar, yellow ribbon, yellow cardigan, long sleeves, blue pleated skirt`（白水手领 + 黄蝴蝶结 + **黄开衫** + 长袖 + 蓝百褶裙）；修正 SKILL.md §12 的头像 2D 配方服装句。
- 带黄开衫重做 4 张（种子 9761–9764）：`outputs/moss_avatar_test/原皮开衫_*.png`、`overview_original_skin_cardigan.png`、`prompts_v4/`；复核 2D 8.5–9、原皮齐全。

## v1.5.1 — 2026-12-30
- 用户否决 v1.5.0 的「FLAT2D 平涂句」整批（6 个种子仍 3D 感重）并要求「原皮」→ 新增 R14：否定句里的 3D/render/shading/glossy 会反带 3D 感、纯色底+方形大头像手办、非原皮削弱角色锚点。
- 头像 2D 最终配方（SKILL.md §12）：D015 尾句 + 实景背景 + 原皮白水手服 + 1232×1584 生成裁 1024 方形；第 3 批 `原皮2D_A03/A04/A11/A12`（种子 9751–9755），复核 8.5–9，产物 `outputs/moss_avatar_test/`（`overview_original_skin_2d.png`、`prompts_v3/`、`原皮2D_竖版原图/`），脚本 `moss_avatar10c.py`。

## v1.5.0 — 2026-12-30
- 用户反馈 A03/A04 初版「3D 感太重」+ 要社媒头像带可爱小动作 → 重做并通过：A03r2 鼓腮+小拳头 7.5–8、A04r 惊讶+捧脸 8；新增 4 张社媒头像：A11 比耶 Wink 9、A12r2 猫爪姿势 9、A13 挥手 7.5、A14 双手托腮 8.5。产物 `outputs/moss_avatar_test/`（`overview_social_v2.png`、`prompts_v2/`），脚本 `moss_avatar10b.py`。
- SKILL.md §12 补：`FLAT2D` 平涂约束句、鼓腮/惊讶/猫爪的机制写法、可爱动作命中率。references/rejected.md 新增 R13。

## v1.4.0 — 2026-12-30
- 新增画风与头像实测：20 种画风各 1 张（`outputs/moss_style_test/`，`moss_style20b.py`）+ 10 张 1024×1024 头像（`outputs/moss_avatar_test/`，`moss_avatar10.py`）。SKILL.md §12 补充命中率与头像写法；`references/templates.md` 新增 T8 画风词表（20 行可直接抄的 meta+风格句）。
- 要点：强风格概念（简笔画/赛璐珞/厚涂/chibi/少女漫/少年漫/铅笔/波普/3D卡通/浮世绘/绘本/水墨）一次命中 8–10；水彩/扁平矢量/古典油画/涂鸦/剪纸/像素易漂（6–7，已给补词方向，待验证）。头像 10/10 构图合格；嘴型变化的表情（鼓腮/惊讶）易丢嘴。

## v1.3.0 — 2026-12-30
- 新增「日漫短篇（右→左多格）」实测：6 页《雨停之后》6/6 页阅读顺序对位、12/12 条文字全对（气泡/思考泡/旁白框/拟声词）。SKILL.md §11 与 `references/comic-multipanel.md` §7 补充：RTL 写法（summary 逐格列明位置 + `Panel N (位置):` caption 前缀）、4 种版式、`label:"text"` 四种用法、**颜色词决定黑白/彩色**、RTL 需复核。脚本 `moss_comic_story.py`；产物 `outputs/moss_manga_story/`。

## v1.2.0 — 2026-12-30
- 新增多格漫画 / 分镜实测章节（SKILL.md §11 + `references/comic-multipanel.md`）：`canvas:"multi_panel"` + 每格 `object` item + 气泡 `text` item（literal 中文台词）、`NEG_COMIC` 负面词、1232×1584 网格坐标、已登记案例（A 竖条四格 9.5、C2 2×2 9.5、B2 2×2 8、B/C 右→左初版被否）。
- 关键教训：**2×2 一律「左→右、上→下」并在 caption 写明 panel 1=top-left …；日式右→左顺序会导致下排两格对调**；竖条四格最稳。
- 实测脚本：`lora_tools/zhizhi_run/moss_comic.py`、`moss_comic_fix.py`；产物 `outputs/moss_comic_test/`。

## v1.1.0 — 2026-12-30
- 新建 skill 仓库（`anime-character-moss-prompt-skill`）。
- SKILL.md：硬参数/两条路线（layout+meta vs caption-only）/人物句（蓝眼×2）/精细度配方（D015 tail vs v5 简化词之坑）/手部规则（禁止藏手裁手）/真实景点 v6 配方/光学词表/换发型词表/验证清单/故障→对策/维护协议。
- references/accepted.md：登记被用户认可的好图 —— D015 s9015+s7015、D022 s9022、D024 s9024、D012/D014 s4014+s5014/D016/D018/D025/D011 近景组、L03 s4203（85mm f/1.2）。
- references/rejected.md：登记 R1–R12 —— D 批瞳色/手/发虚、D053 v1 手糊、D053 v3「藏手被否」、真抠图流水线被否、真实景点 v1–v5 各版被否原因与根因、v6 偶发、微距弱项、早期踩坑。
- references/templates.md：T1–T7 模板（竖版近景、横版、v6 十组 pose/outfit/前景锚点、光学词表、发型词表、NEG、seed 规则）。
- references/params-and-pitfalls.md：环境/启动命令/MOSS API 图/放大链/compile_prompt 约束/工具怪癖/脚本索引/产物布局。
- scripts/moss_tools.py：compile_layout、scale_draft、graph、gen、upscale 等（已本地验证 layout→compile 与 scale_draft）。
- 长期约定写入记忆：用户明确说「不错/好/保留正式」→ 收进 accepted 并提炼；用户明确说「有大问题」→ 写进 rejected/lesson。
