# templates.md — 模板、词表、v6 全套参数

## T1. 竖版近/中景（D015 式，最稳的精细 2D）；1232×1584 → 2464×3168

```json
{
  "width": 1232, "height": 1584, "bbox_coord_space": "abs", "bbox_format": "xyxy",
  "summary": {"meta": ["anime illustration", "film still"], "canvas": "single",
    "caption": "A soft portrait in a vertical frame, 85mm lens at eye level, shallow depth of field, <场景>. zhizhi, a girl with long golden-blonde twintails and bright blue eyes, is shown from the waist up in the right half, <姿态/朝向/表情>, her clear bright blue eyes <看的方向>, hair <风/动作>; she wears <outfit>, <手的自然状态>. <环境元素与光的描述: 背景虚化/花瓣/光斑> ... and warm backlight from the left traces the edge of her profile, her hair and the translucent petals.\n Limited palette of <3 色>, airy painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes, clear soft light."},
  "items": [
    {"label": "object", "caption": "<近前景元素，如 softly blurred flowers ... glowing translucent.>", "bbox": [0, 990, 715, 1584]},
    {"label": "object", "caption": "<远景元素，如 a hazy field receding into ... >", "bbox": [770, 715, 1232, 1584]}
  ]
}
```

要点：两锚点框（近前景 + 远景）；人物句 `is shown from the waist up in the right half`；结尾 tail 见上。

## T2. 横版中/远景（D022 式）；1792×1008 → 3584×2016

开头 `A fragrant wide anime film still, 35mm lens at chest height in <场景> in <光线>.`，人物 `zhizhi, ..., stands waist-deep/knee-deep in <flowers> in the right/left third`，`turns her head toward the viewer with a bright smile`；结尾 `Limited palette of ..., painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes.`

## T3. 真实景点合成 v6（`moss_real10f.py` 模板）

```
meta = ["anime illustration", "film still"]；1232×1584 → 2464×3168；3 个锚点框（景点 + 次景点 + 前景道具）
caption =
"An anime illustration in a vertical frame designed like a photo edit: a real travel photograph of <地标> — <远景细微>，<前景>. "
"In the foreground zhizhi, a girl with long golden-blonde twintails and bright blue eyes, <互动姿势>, wearing <outfit>. "
"She is drawn as a hand-drawn 2D anime character pasted over the photo, in the clean style of a high-quality TV anime key frame: crisp black ink outlines of even weight, flat cel-shaded colours with hard-edged shadow shapes, detailed expressive blue eyes with layered blue tones and bright white highlights, finely grouped hair strands with a simple band highlight, delicate clothing folds, no 3D rendering, no realistic material gloss. "
"She is life-size like a real visitor on the spot; the light of the scene only slightly warms and tones her flat colours, and a soft dark contact shadow rests on the ground beneath her shoes, so she sits naturally in the photo while clearly staying a 2D anime drawing. "
"Limited palette of <3 色>, airy painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes, clear soft light, <mood>."
items（示例：外滩）=
  ([0,130,1232,800],  "the real Pudong skyline across the Huangpu River, the Oriental Pearl Tower with its pink spheres, the tall twisting Shanghai Tower and the Jin Mao Tower under a real afternoon sky, sightseeing boats on the water.")
  ([0,1180,1232,1584],"the real stone riverside railing of the Bund promenade in the near foreground.")
  （03/04/05/06/07/08/09/10 的第二锚点与“前景道具框”见 `out/moss_real10c.py: ANCHORS`、`out/moss_real10e.py: LM[..][7]`）
```

**v6 实测 10 组的 pose / outfit / 前景道具锚点**（可直接套用）：

| id | 景点 | 互动姿势（人物句片段） | 前景道具/第二锚点 | seed（v6） |
|---|---|---|---|---|
| 01 | 外滩 | `leans her forearms on the stone riverside railing in the right foreground, one hand resting on the top of the rail, and looks back over her shoulder toward the camera` | 石栏（原 anchor `[0,1180,1232,1584]`） | 5801 |
| 02 | 大本钟 | `stands at the stone parapet of Westminster Bridge in the right foreground, leaning one arm on the parapet with her hand resting on the coping stone, and looks toward the camera` | `the stone parapet railing of Westminster Bridge in the near foreground.` | 5821（补抽） |
| 03 | 悉尼歌剧院 | `stands at the waterfront railing in the left foreground, both hands resting on the top rail, and looks back over her shoulder toward the camera` | `the white waterfront railing at Circular Quay in the near foreground.` | 5803 |
| 04 | 晴空塔 | `leans her elbows on the riverside railing in the right foreground, her chin resting on one hand, and looks toward the camera` | `the riverside railing along the Sumida River in the near foreground.` | 5704（v5） |
| 05 | 埃菲尔 | `sits sideways on a green metal park chair in the right foreground beside the gravel path, one hand resting on the top of the chair back, her ankles crossed, and smiles toward the camera` | `a green metal park chair on the sunlit gravel path in the near foreground.` | 5805 |
| 06 | 富士·忠灵塔 | `stands on the stone steps in the right foreground, her hand resting lightly on the red wooden handrail beside her, and looks back toward the camera` | `the red wooden railing and stone steps in the near foreground.` | 5806 |
| 07 | 长城 | `leans her forearms on the crenellated stone parapet of the Great Wall in the right foreground and looks back over her shoulder toward the camera` | `the crenellated grey stone parapet of the Great Wall in the near foreground.` | 5807 |
| 08 | 斗兽场 | `leans one hand on a weathered stone bollard in the right foreground, her other hand on her hip, and looks toward the camera` | `a weathered stone bollard on the cobblestones in the near foreground.` | 5808 |
| 09 | 时代广场 | `sits on the red steps in the center foreground, one hand resting on the step beside her, and grins toward the camera` | `the red steps of Times Square in the near foreground.` | 5809 |
| 10 | 圣托里尼 | `leans her forearms on the whitewashed terrace wall in the right foreground, one hand resting on the wall, and looks back over her shoulder toward the camera` | `the low whitewashed terrace wall in the near foreground.` | 5810 |

## T4. 光学词表（caption-only，1232×1584；每个 seed 4101–4110 实测过）

1. 鱼眼：`A playful fish-eye lens photograph in a vertical frame, shot on an 8mm circular fish-eye from just above her, the horizon and the wooden boardwalk bending into a dramatic curve. ... barrel distortion ... dark vignette in the corners.`
2. 长焦：`... shot on a 300mm telephoto lens from far away, heavy compression flattening the whole scene. ... a huge low golden sun fills half the sky, so large it seems to sit right behind her head, and layers of blue mountain ridges are stacked flat behind her like paper cutouts.`
3. 大光圈：`An 85mm f/1.2 lens portrait in a vertical frame, paper-thin depth of field, ... The street behind her melts into huge round bokeh discs of amber, rose and teal neon ...`
4. 移轴：`A tilt-shift lens photograph ... only a narrow horizontal band across the middle of the frame is in sharp focus and everything above and below melts into soft blur ... miniature model set`
5. 超广角仰拍：`An ultra-wide 14mm lens photograph ... shot from ground level looking steeply up, extreme exaggerated perspective ... steel cables ... converge dramatically upward`
6. 微距（弱）：`An extreme macro photograph ... 5:1 magnification ...`（⚠️ 效果弱，慎用）
7. 折返镜：`A 500mm mirror lens (catadioptric) photograph ... the out-of-focus lights in the background become bright glowing donut-shaped rings instead of round discs ... fairy lights`
8. 变形镜：`A cinema anamorphic lens film still ... horizontal anamorphic lens flares ... bright lights smear sideways into long thin horizontal blue lines across the frame, oval bokeh`
9. 旋转散景：`A vintage Petzval lens photograph ... the background bokeh swirls in a spiral around the subject, and the corners of the image fall off into soft darkness ...`
10. 慢门拖影：`A long-exposure photograph ... a slow shutter of half a second with a tiny pan ... her face and bright blue eyes still sharp, while the edges of her swinging twintails, her flowing skirt ... trail into soft motion-blur streaks ... paper lanterns stretch into long glowing ribbons`

## T5. 发型词表（替换 `long golden-blonde twintails`）

- 披散长发：`long golden-blonde hair worn loose, flowing down over her shoulders and back`（✅）
- 高马尾：`long golden-blonde hair tied back into a high, swinging ponytail`（✅ 常偏单侧）
- 丸子头：`long golden-blonde hair gathered up into a high round bun with soft wisps at her temples`（⚠️ 半扎）
- 水母头：`golden-blonde hair in a jellyfish cut: a short rounded bob on top with long, straight strands falling down past her shoulders`（✅）
- 波波头：`golden-blonde hair in a chin-length bob with soft bangs`（✅）
- 双钻头：`golden-blonde twin drills, two thick spiral ringlets curling down from each side of her head`（✅）
- 要严格双马尾时：`two matching twintails hanging on both sides`（待验证；侧身时容易只画一侧）

## T6. 负面词基线（NEG）

```
nsfw, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, extra arms, extra legs, deformed hands, deformed face,
watermark, text, signature, jpeg artifact, blurry, two girls, multiple girls, extra person, duplicate, clone, twins
```
只有在明确要压人物 3D 时才谨慎加 `3D, CGI, figurine...`，且注意它可能连带影响背景。

## T7. seed 规则

- 同编号优化重抽：`原 seed + 3000 / +4000 / +5000`。
- 真实景点 v6：58xx（01–10 对应 5801–5810），补抽 5821…（02）、5823（04）。
- 每张输出 `{idx}_s{seed}.png`（1232×1584）与 `{idx}_s{seed}_up2464x3168.png`（或横版 `up3584x2016`）。

---

## T8. 画风词表（20 种实测命中度，2026-12-30）

统一主题/结构（1 个 character item + meta + caption），只换风格词。**加粗=稳（9–10）**，其余=需补机制词（待验证）。

| 画风 | meta 词 | caption 关键风格句（可直接抄） | 命中 |
|---|---|---|---|
| 简笔画涂鸦 | `["simple doodle","marker drawing"]` | `A very simple and charming doodle drawn with a black marker on plain white paper: … dot eyes and a big happy smile, stick-figure arms and legs, a round sun, two little flowers and a heart scribbled around her; no shading, no colour, lots of empty white paper` | **10** |
| Q版 chibi | `["chibi","anime illustration"]` | `An adorable chibi (super-deformed) anime illustration: huge round head and small body about two heads tall … thick clean outlines, flat bright cel colours, pastel background with stars and hearts, sticker-like kawaii style` | **9** |
| 赛璐珞 | `["anime screencap","cel shading","anime illustration"]` | `A high-quality anime screencap from a modern TV anime: … bold crisp black outlines, flat bright colours, hard-edged two-tone cel shadows, simple glossy hair highlight band` | **10** |
| 少女漫 | `["shoujo manga","anime illustration"]` | `A romantic 1990s shoujo manga illustration: … huge sparkling eyes full of highlights and tiny stars, thin elegant lineart, soft pastel watercolour tones, bubbles of light, star sparkles, dreamy soft-focus pastel background` | **9** |
| 黑白少年漫 | `["manga","comic page","black and white manga"]` | `A black-and-white Japanese shonen manga panel: … bold black ink lineart, screentone shading and halftone dots, speed lines and action lines, high-contrast inking` | **9** |
| 厚涂 | `["anime illustration","key visual"]` | `A gorgeous painterly anime key visual: … rich soft brushwork, semi-realistic rendering with detailed lighting, warm rim light, glowing highlights, cinematic depth` | **10** |
| 水彩 | `["watercolor painting","illustration"]` | `soft transparent washes, wet-on-wet bleeding edges, visible paper grain, loose brush strokes, white margins of unpainted paper`（不够！要再加强纸纹/边缘，少写动漫词） | 6 |
| 国风水墨 | `["chinese ink wash painting","shuimo","traditional chinese painting"]` | `expressive black ink brush strokes with varying wetness, dry brush texture, large areas of blank paper, a small red seal stamp in the corner` | 8 |
| 像素画 | `["pixel art","retro game"]` | `16-bit pixel art … chunky visible square pixels; limited palette, crisp pixel outlines, ordered dithering`（补 `uniform pixel grid, crisp square pixels`） | 7 |
| 扁平矢量 | `["flat vector illustration"]` | `clean geometric shapes, bold flat colour blocks, minimal outlines, subtle grainy texture`（补 `no outlines at all, geometric shapes only`；眼睛别用纯圆块） | 6 |
| 古典油画 | `["oil painting","classical painting"]` | `thick impasto brush strokes, visible canvas weave, rich warm glazing, dramatic chiaroscuro light`（模型仍画动漫脸 → 接受"厚涂油画感"或重抽） | 6 |
| 蜡笔 | `["crayon drawing","childlike drawing"]` | `child's crayon drawing: waxy crayon strokes, heavy outlines in dark brown crayon, scribbled colour filling, visible crayon grain and paper tooth` | 7 |
| 铅笔素描 | `["pencil sketch","graphite drawing"]` | `A detailed graphite pencil sketch in a sketchbook: fine pencil lines, cross-hatching for shadows, soft smudged shading, monochrome greyscale, light construction lines still visible` | **9** |
| 波普 | `["pop art","comic illustration"]` | `bold pop art illustration in 1960s pop art comics: thick black outlines, flat saturated primary colours of red, yellow and blue, Ben-Day halftone dots, dramatic diagonal composition` | **9** |
| 街头涂鸦 | `["graffiti","street art"]` | `spray paint on a weathered brick wall, bold black outlines, paint drips, spray speckles`（只涂墙不涂人 → 加 `the girl painted with spray paint too, bold black spray-paint outlines`） | 6 |
| 3D卡通 | `["3D cartoon","3D render","animation studio render"]` | `3D cartoon character render in the style of a modern 3D animated feature film: big expressive eyes, soft rounded features, subsurface scattering, rim light, depth of field` | **9** |
| 黏土定格 | `["claymation","stop motion","polymer clay"]` | `sculpted as a cute polymer clay figure with visible fingerprints, matte plasticine colours, tiny glass bead eyes, miniature handmade clay set, warm studio lighting, shallow depth of field` | 8 |
| 浮世绘 | `["ukiyo-e","woodblock print","japanese traditional art"]` | `flat colour areas with bold black keyblock outlines, visible woodgrain and paper texture, stylised waves and clouds, muted indigo, vermilion and cream palette` | **9** |
| 剪纸纸艺 | `["paper cutout art","paper craft illustration"]` | `built from clean cut paper shapes with crisp edges and subtle drop shadows for depth, textured cardstock, layered diorama look`（漂成扁平插画 → 加 `cut paper edges, drop shadows between paper layers`） | 6 |
| 绘本童话 | `["storybook illustration","children's book"]` | `soft gouache and coloured pencil textures, warm cosy palette, rounded friendly shapes, fine paper grain, whimsical details, classic picture-book charm` | 8.5 |

注：黑白画风（S01/S05/S08/S13）要**去颜色词**（不提金发蓝眼、黄雨衣等）；本批 mono 写法 `a girl with long twintails and big bright eyes` 成功。
