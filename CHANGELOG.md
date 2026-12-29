# CHANGELOG

## v1.1.0 — 2026-12-30
- 新建 skill 仓库（`anime-character-moss-prompt-skill`）。
- SKILL.md：硬参数/两条路线（layout+meta vs caption-only）/人物句（蓝眼×2）/精细度配方（D015 tail vs v5 简化词之坑）/手部规则（禁止藏手裁手）/真实景点 v6 配方/光学词表/换发型词表/验证清单/故障→对策/维护协议。
- references/accepted.md：登记被用户认可的好图 —— D015 s9015+s7015、D022 s9022、D024 s9024、D012/D014 s4014+s5014/D016/D018/D025/D011 近景组、L03 s4203（85mm f/1.2）。
- references/rejected.md：登记 R1–R12 —— D 批瞳色/手/发虚、D053 v1 手糊、D053 v3「藏手被否」、真抠图流水线被否、真实景点 v1–v5 各版被否原因与根因、v6 偶发、微距弱项、早期踩坑。
- references/templates.md：T1–T7 模板（竖版近景、横版、v6 十组 pose/outfit/前景锚点、光学词表、发型词表、NEG、seed 规则）。
- references/params-and-pitfalls.md：环境/启动命令/MOSS API 图/放大链/compile_prompt 约束/工具怪癖/脚本索引/产物布局。
- scripts/moss_tools.py：compile_layout、scale_draft、graph、gen、upscale 等（已本地验证 layout→compile 与 scale_draft）。
- 长期约定写入记忆：用户明确说「不错/好/保留正式」→ 收进 accepted 并提炼；用户明确说「有大问题」→ 写进 rejected/lesson。
