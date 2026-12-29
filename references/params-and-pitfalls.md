# params-and-pitfalls.md — 环境、API 图、放大链、工具怪癖

## 环境（本机）
- 工作目录：`E:\下载\独立游戏制作`；运行脚本 / 中间产物：`E:\下载\独立游戏制作\lora_tools\zhizhi_run`；交付：`E:\下载\独立游戏制作\outputs`
- ComfyUI：`E:/ComfyUI-aki-v3/ComfyUI-aki-v3/ComfyUI`；Python：`E:/ComfyUI-aki-v3/ComfyUI-aki-v3/python/python.exe`；服务：`http://127.0.0.1:8188`
- 启动（sandbox bash；TMP 等指到 zhizhi_run/tmp，否则可能报错）：
```
cd "E:/ComfyUI-aki-v3/ComfyUI-aki-v3/ComfyUI" && export TMP="E:/下载/独立游戏制作/lora_tools/zhizhi_run/tmp" TEMP="$TMP" TMPDIR="$TMP" NUMBA_CACHE_DIR="$TMP/numba" && PYTHONUNBUFFERED=1 "E:/ComfyUI-aki-v3/ComfyUI-aki-v3/python/python.exe" -u main.py --port 8188 --disable-auto-launch --disable-all-custom-nodes --disable-partner-nodes > "E:/下载/独立游戏制作/lora_tools/zhizhi_run/logs/comfyui.log" 2>&1
```
- 等 `curl -s -m 3 -o /dev/null -w "%{http_code}" http://127.0.0.1:8188/system_stats` 返回 200（冷启动约 30–60s，期间不要发 prompt）。

## MOSS 采样图（API 格式，实测可用）
- 节点：`4: CLIPTextEncode(+prompt)`, `5: CLIPTextEncode(negative)`, `6: EmptyFlux2LatentImage(width,height,batch_size=1)`, `100: LoraLoaderModelOnly(model=[101,0], lora_name="zhizhi_moss_v1-000008.safetensors", strength_model=1.0)`, `13: SkipLayerGuidanceDiTSimple(model=[100,0], double_layers="", single_layers="22", start_percent=0, end_percent=1)`, `16: KSampler(seed, steps=50, cfg=3.0, sampler_name="euler", scheduler="sgm_uniform", denoise=1.0, model=[13,0], positive=[4,0], negative=[5,0], latent_image=[6,0])`, `17: VAEDecode(samples=[16,0], vae=[103,0])`, `18: SaveImage(images=[17,0], filename_prefix)`, `101: UNETLoader(unet_name="moss_image_base_int8_convrot.safetensors", weight_dtype="default")`, `102: CLIPLoader(clip_name="qwen3.5_9b_int8_convrot.safetensors", type="moss_image", device="default")`, `103: VAELoader(vae_name="flux2-vae.safetensors")`
- 不要加 `ModelSamplingSD3(shift=5)`（输出纯噪声）。
- 出图轮询 `GET /history/{prompt_id}`，取 `outputs.*.images[0]` 再 `GET /view?filename=...&type=output` 下载。
- 一步约 135–180s（视 GPU 占用）；放大 ≈9–12s。

## 放大链（`upscale(src, out, ow, oh)`）
`LoadImage → UpscaleModelLoader(model_name="RealESRGAN_x4plus_anime_6B.pth") → ImageUpscaleWithModel → ImageScale(upscale_method="lanczos", width=ow, height=oh, crop="disabled") → SaveImage`。ESRGAN 只做平滑/抗锯齿，**不会**给本来发虚的小脸补细节。
- 竖：1232×1584 → 2464×3168；横：1792×1008 → 3584×2016。

## 尺寸与布局
- 宽高都必须能被 16 整除（1080 会被 MOSS 拒绝）。
- 草稿 bbox 用**原分辨率像素** `xyxy`；换分辨率时按 `W/w0, H/h0` 等比缩放每个 bbox 再 `compile_prompt`（`scripts/moss_tools.py: scale_draft`）。否则框只覆盖中间 → 黑框。
- `compile_prompt(draft)` 规则（`lora_tools/zhizhi_run/tmp/moss/skill/compile_prompt.py`）：
  - caption 分支：`{"caption": "..."}`（唯一键）→ 直接返回字符串；**无 meta**。
  - layout 分支：必须有 `width,height,bbox_coord_space="abs",bbox_format="xyxy",summary,items`；`summary` 必填 `caption`，可选 `meta, canvas(single|multi_panel|collage), palette`；`items` **必须非空**（报错 `items must be a nonempty flat array`）；每个 item 必有 `label(object|character|text), caption, bbox`，可选 `text,tags,palette`。输出 `{"summary":...,"items":[...,"abs_centralized","yxyx"],"bbox_coord_space":"abs_centralized","bbox_format":"yxyx"}` 的 JSON 字符串。
  - 常见报错：`items must be a nonempty flat array`（caption-only 与 meta 不可兼得——要 meta 就放至少一个锚点框）；`items[i] exceeds the WxH canvas`（box 越界）。

## 工具/环境怪癖（工作流层面）
- 逐张读图复核 `qwenwork_media_read` 常 429：两次调用间 `sleep 42–55s`；或一次读拼好的对比表（≤5 张一格）。
- 偶发 `MCP_CONNECTOR_OPERATION_UNAVAILABLE` → 重试即可。
- 后台 bash 任务结束常带 `Sandbox runner failed: restore sandbox ACL ... exit code 1`，但脚本日志已有 `..._DONE` 且产物齐全 → 属沙箱收尾报错，不是生成失败。
- 停止客户端后台任务后 comfyui 可能一起被回收（`srv 000`）；重新需要的步骤先确认 `system_stats=200`，没起来就重启 comfyui。
- 长耗时批量（10 张 ≈ 25–30 min）放 `background_bash`，轮询 `ls out/... | grep png`；给用户的进度更新要简短。

## 相关脚本（zhizhi_run）
| 脚本 | 用途 |
|---|---|
| `moss_hires.py` | 核心函数：`load_prompt_scaled(idx,W,H)`（等比放大 bbox 重编译）、`graph(prompt,seed,w,h,prefix)`、`wait`、`upscale`、NEG |
| `gen_moss100d.py` / `moss_d_drafts_1..5.py` | D 批 100 张草稿与生成 |
| `moss_hires2.py` + `moss_hires2_assemble.py` | 9 编号高清重抽（蓝眼×2 + 藏手版）|
| `moss_hires3.py` | D053 v3（半身裁手，被否）|
| `moss_lens10.py` | 镜头光学 10 张（caption-only）|
| `moss_lens03_more.py` | 03 大光圈同 prompt 再抽 5 seed |
| `moss_handhair.py` | D053 v4（手自然露出）+ 发型测试（松散/马尾/丸子）|
| `moss_hair2.py` | 发型测试第二轮（水母头/波波头/双钻头）|
| `moss_real10.py` → `moss_real10f.py` + `moss_real10f_retry.py` | 真实景点合成 v1→v6（v6 为最终）；`moss_real10e.py` 里有 v5 参数，`moss_real10c.py` 里 `ANCHORS` 是 10 组景点锚点框 |
| `moss_cutout_gen.py` / `moss_cutout_compose.py` | 「真抠图合成」试验（用户否掉，仅备查）|
| `moss_real_pilot.py` | 早期强度对比试验（1.0/0.65/0.4，用户指出与强度无关，仅备查）|

## 结果文件布局（out/）
```
out/moss_cg100d/prompts/{idx}_draft.json|_prompt.txt     # D 批 100 张草稿/编译
out/moss_d_hires/prompts? → 高清批一（D011-D027,D053,D068 第一版）
out/moss_d_hires2/prompts/{idx}_draft.json|_prompt.txt   # 9 编号优化版（蓝眼×2）
out/moss_d_hires3/                                        # D053 v3
out/moss_lens10/prompts/{nn}_{name}_prompt.txt            # 镜头 10 张
out/moss_real10f/prompts/{id}_v6_prompt.txt 等            # 真实景点 v6
```
