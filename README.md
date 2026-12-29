# anime-character-moss-prompt-skill

A tiny **Agent Skill** that captures how to prompt **MOSS-Image** (local ComfyUI, with the `zhizhi` / 芝芝 LoRA) for anime-character CG: layout JSON with `meta`, caption style, eye-colour / hand / sharpness rules, lens & optical tricks, hairstyle swaps via prompt, and the "2D anime character × real landmark photo" composite look.

> 中文说明：把「用 MOSS 生成芝芝 CG」的历史经验（layout 编译、meta 风格锚、瞳色、手部、精细度、镜头词、换发型、真实景点合成 v6、踩坑）整理成一个 skill。所有规则都来自实测批次（2026-12），并会随用户对成图的反馈持续更新。

## Contents

| file | what |
|---|---|
| `SKILL.md` | the skill itself: when to use, hard params, rules, checklists, failure→fix table, maintenance protocol |
| `references/accepted.md` | good images (prompt text + seed + why it works) |
| `references/rejected.md` | rejected prompts / versions and lessons learned |
| `references/templates.md` | copy-paste templates, optical word list, hairstyle list, v6 landmark set |
| `references/params-and-pitfalls.md` | environment, API graph, upscale chain, tool quirks |
| `references/comic-multipanel.md` | multi-panel comic / storyboard: `canvas:"multi_panel"`, per-panel `object` items, speech-bubble `text` items (literal Chinese), `NEG_COMIC`, grid coordinates, cases |
| `scripts/moss_tools.py` | helper: compile layout, scale draft bbox, MOSS graph, wait/download, ESRGAN upscale |
| `CHANGELOG.md` | version history of this skill |

## Install / use

- As an Agent Skill: copy this folder to your skills directory (e.g. `~/.qwenwork.../skills/anime-character-moss-prompt-skill/`), or `git clone` it there. The agent loads it when a task matches the `description` in `SKILL.md`.
- As a library: `sys.path.append("scripts")` then `import moss_tools as M`.

## Maintenance

- When the user says an image is **good** → append its prompt/seed/params to `references/accepted.md`, distill the reusable phrasing into `SKILL.md`, record in `CHANGELOG.md`.
- When the user says an image/prompt has a **big problem** → write symptom → what was written → root cause → fix into `references/rejected.md` and the failure table in `SKILL.md`.
- Do not put unverified guesses into rules; mark them 「实测」 or 「待验证」.
