# -*- coding: utf-8 -*-
"""moss_tools.py — MOSS-Image (ComfyUI) 提示词/生图辅助函数（提炼自 zhizhi_run 的 moss_hires.py 等，实测可用）。

用法示例：
    import moss_tools as M
    draft = M.layout_draft(1232, 1584, META, CAPTION, [([0, 990, 715, 1584], "anchor caption"), ([770, 715, 1232, 1584], "...")])
    prompt = M.compile_layout(draft, COMPILE_PY)          # layout JSON -> 编译后 JSON 字符串
    M.gen(prompt, seed=9015, w=1232, h=1584, out="out/x_s9015.png", prefix="moss_x")
    M.upscale("out/x_s9015.png", "out/x_s9015_up2464x3168.png", 2464, 3168)

依赖：ComfyUI 运行在 SERVER（默认 http://127.0.0.1:8188）；compile_prompt.py 路径由调用方传入
（本机在 lora_tools/zhizhi_run/tmp/moss/skill/compile_prompt.py）。
"""
import importlib.util
import json
import os
import shutil
import time
import urllib.parse
import urllib.request

SERVER = "http://127.0.0.1:8188"
COMFY_DIR = r"E:/ComfyUI-aki-v3/ComfyUI-aki-v3/ComfyUI"          # 放大时要拷图到 COMFY_DIR/input
LORA = "zhizhi_moss_v1-000008.safetensors"                       # 芝芝 ep8，strength 1.0 推荐
STEPS, CFG, STRENGTH = 50, 3.0, 1.0
META = ["anime illustration", "film still"]                      # 必须带（caption-only 没有 meta！）
NEG = ("nsfw, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, extra arms, extra legs, "
       "deformed hands, deformed face, watermark, text, signature, jpeg artifact, blurry, two girls, multiple girls, "
       "extra person, duplicate, clone, twins")

_CP = None


def compile_module(compile_py):
    """加载 compile_prompt.py 模块（路径：.../tmp/moss/skill/compile_prompt.py）"""
    global _CP
    if _CP is None:
        spec = importlib.util.spec_from_file_location("compile_prompt", compile_py)
        _CP = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_CP)
    return _CP


def compile_layout(draft, compile_py):
    """把 layout draft（abs xyxy 像素框）编译为 MOSS 提示词 JSON 字符串。"""
    return compile_module(compile_py).compile_prompt(draft)


def caption_prompt(caption):
    """路线 B：caption-only（无 meta！仅用于不含固定角色的镜头/背景测试）。"""
    return caption


def layout_draft(width, height, meta, caption, items):
    """items: [(bbox[x1,y1,x2,y2] 原分辨率像素, caption), ...]，至少 1 个，推荐 2 个环境锚点（不要 character 框）。"""
    assert items, "compile_prompt 要求 items 非空；想要 meta 就必须放至少一个锚点框"
    return {"width": int(width), "height": int(height), "bbox_coord_space": "abs", "bbox_format": "xyxy",
            "summary": {"meta": list(meta), "canvas": "single", "caption": caption},
            "items": [{"label": "object", "caption": c, "bbox": [int(v) for v in b]} for b, c in items]}


def scale_draft(draft, W, H):
    """换分辨率：把 draft 的 bbox 按 W/w0,H/h0 等比缩放，返回新的 layout draft（不修改原对象）。"""
    w0, h0 = draft["width"], draft["height"]
    sx, sy = W / w0, H / h0
    d = json.loads(json.dumps(draft))
    d["width"], d["height"] = int(W), int(H)
    for it in d["items"]:
        x1, y1, x2, y2 = it["bbox"]
        it["bbox"] = [max(0, int(round(x1 * sx))), max(0, int(round(y1 * sy))),
                      min(W, int(round(x2 * sx))), min(H, int(round(y2 * sy)))]
    return d


def graph(prompt, seed, w, h, prefix, neg=NEG, strength=STRENGTH, lora=LORA):
    """MOSS API prompt 图（50 steps / CFG 3.0 / euler+sgm_uniform / SLG single_layers 22 / LoRA）。"""
    return {
        "4": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["102", 0]}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"text": neg, "clip": ["102", 0]}},
        "6": {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "100": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["101", 0], "lora_name": lora, "strength_model": strength}},
        "13": {"class_type": "SkipLayerGuidanceDiTSimple", "inputs": {"model": ["100", 0], "double_layers": "", "single_layers": "22", "start_percent": 0, "end_percent": 1}},
        "16": {"class_type": "KSampler", "inputs": {"seed": int(seed), "steps": STEPS, "cfg": CFG, "sampler_name": "euler", "scheduler": "sgm_uniform", "denoise": 1.0,
                                                   "model": ["13", 0], "positive": ["4", 0], "negative": ["5", 0], "latent_image": ["6", 0]}},
        "17": {"class_type": "VAEDecode", "inputs": {"samples": ["16", 0], "vae": ["103", 0]}},
        "18": {"class_type": "SaveImage", "inputs": {"images": ["17", 0], "filename_prefix": prefix}},
        "101": {"class_type": "UNETLoader", "inputs": {"unet_name": "moss_image_base_int8_convrot.safetensors", "weight_dtype": "default"}},
        "102": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3.5_9b_int8_convrot.safetensors", "type": "moss_image", "device": "default"}},
        "103": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
    }


def _post(g):
    req = urllib.request.Request(SERVER + "/prompt", data=json.dumps({"prompt": g}).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=30))["prompt_id"]


def wait(pid, out_path, t0, timeout=1800):
    """轮询 /history 直到该 prompt 完成，成功则下载第一张图到 out_path。"""
    while True:
        time.sleep(3)
        h_ = json.load(urllib.request.urlopen(SERVER + f"/history/{pid}", timeout=30))
        if pid in h_:
            st = h_[pid].get("status", {})
            ok = st.get("status_str") == "success"
            if ok:
                for no in h_[pid].get("outputs", {}).values():
                    for im in no.get("images", []):
                        q = urllib.parse.urlencode({"filename": im["filename"], "subfolder": im.get("subfolder", ""), "type": im.get("type", "output")})
                        open(out_path, "wb").write(urllib.request.urlopen(SERVER + "/view?" + q, timeout=300).read())
            print(f"{os.path.basename(out_path)} ok={ok} {round(time.time() - t0, 1)}s", flush=True)
            return ok
        if time.time() - t0 > timeout:
            print("timeout", out_path, flush=True)
            return False


def gen(prompt, seed, w, h, out_path, prefix="moss", **kw):
    """生成一张图并保存到 out_path（已存在则跳过）。"""
    if os.path.exists(out_path):
        return True
    t0 = time.time()
    pid = _post(graph(prompt, seed, w, h, prefix, **kw))
    return wait(pid, out_path, t0)


def upscale(src_path, out_path, ow, oh):
    """RealESRGAN_x4plus_anime_6B ×4 再 lanczos 缩到 (ow,oh)。"""
    in_name = "moss_hi_" + os.path.basename(src_path)
    shutil.copyfile(src_path, os.path.join(COMFY_DIR, "input", in_name))
    g = {
        "1": {"class_type": "LoadImage", "inputs": {"image": in_name}},
        "2": {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "RealESRGAN_x4plus_anime_6B.pth"}},
        "3": {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["2", 0], "image": ["1", 0]}},
        "4": {"class_type": "ImageScale", "inputs": {"image": ["3", 0], "upscale_method": "lanczos", "width": int(ow), "height": int(oh), "crop": "disabled"}},
        "5": {"class_type": "SaveImage", "inputs": {"images": ["4", 0], "filename_prefix": "mossHIup"}},
    }
    t0 = time.time()
    pid = _post(g)
    wait(pid, out_path, t0, timeout=900)
