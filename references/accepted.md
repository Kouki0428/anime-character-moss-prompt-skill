# accepted.md — 被用户认可的好图档案

> 规则：用户明确说「不错 / 可以 / 好 / 保留正式 / 选它」的图才登记。每条写：编号（正式CG 目录）、文件路径、seed、分辨率/放大链、提示词（meta + caption + 锚点框）、为什么好/学到什么。
> 提示词原文也在仓库的 `prompts/` 对应的 `lora_tools/zhizhi_run/out/.../prompts/` 文件里（源文件路径见每条）。

---

## A1. D015_花田侧脸（s9015 ｜ s7015）— 「正常 2D」的基准
- 用户：「9015，7015，9022，9024 保留正式」；被当作「之前完全 2D」的精细度参照（REF D015）。
- 文件：`outputs/正式CG/D015_花田侧脸/D015_s9015_2464x3168_esrgan.png`、`D015_s7015_2464x3168_esrgan.png`
- 源：`out/moss_d_hires2/prompts/D015_draft.json` / `D015_prompt.txt`；seed 9015 / 7015；竖图 1232×1584 → ESRGAN → 2464×3168
- 提示词（layout，`meta=["anime illustration","film still"]`，`canvas=single`）：
  - caption：
    > A soft portrait in a vertical frame, 85mm lens at eye level, shallow depth of field, standing waist-deep in a field of tall daisies at golden hour. zhizhi, a girl with long golden-blonde twintails and bright blue eyes, is shown from the waist up in the right half, turned in profile toward the left with a calm, wistful smile, her clear bright blue eyes on the horizon, hair lifted gently by the breeze; she wears a pale blue sundress, her hands hidden among the flowers. Daisies and grasses blur into cream and gold bokeh around her, some near blossoms overlap her arm softly, and warm backlight from the left traces the edge of her profile, her hair and the translucent petals.
    > Limited palette of cream, gold and soft sky blue, airy painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes, clear soft light.
  - items（bbox, caption）：
    - `[0, 990, 715, 1584]`：softly blurred white daisies and grass heads in the near lower left foreground, glowing translucent.
    - `[770, 715, 1232, 1584]`：a hazy field of daisies receding into golden backlit mist on the right.
- 学到：
  1) 结尾 `airy painterly brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes, clear soft light` 是「精细 2D 动画感」的基准 tail，真实合成 v6 直接沿用它才保住精细度。
  2) 蓝眼出现两次（人物句 + 结尾）。
  3) 「hands hidden among the flowers」在花田里只是自然遮挡，不是刻意藏手。

## A2. D022_紫花田（s9022）— 横版全身花田
- 用户：「9015，7015，9022，9024 保留正式」
- 文件：`outputs/正式CG/D022_紫花田/D022_s9022_3584x2016_esrgan.png`；源：`out/moss_d_hires2/prompts/D022_draft.json`
- 尺寸：1792×1008 → ESRGAN → 3584×2016；seed 9022
- caption（`meta=["anime illustration","film still"]`）：
  > A fragrant wide anime film still, 35mm lens at chest height in a field of purple salvia in soft late-morning light. A gentle breeze bends the flower spikes to the left, and the hazy sun glows through the haze on the upper right. zhizhi, a girl with long golden-blonde twintails and bright blue eyes, in a cream linen dress, stands waist-deep in the purple field in the right third, her arms resting at her sides with her hands hidden among the purple flower spikes, head turned slightly to the left with a soft daydreaming smile, hair drifting in the breeze. The purple spikes brush around her waist and hide her hands; the soft sunlight creates a warm rim along her hair and shoulder and lights the flower tips in pink-gold, the same glow spreading over the field.
  > Rows of purple fade into bluish hills and a pale hazy sky. Limited palette of lavender, pink-gold and sage green, painterly brushwork, film grain, gentle warm light, crisp lineart, sharp focus on her face and bright blue eyes.
- items：`[0, 728, 1792, 1008]` purple flower spikes in the near foreground swaying left, softly blurred, glowing at their tips.；`[84, 462, 784, 619]` hazy blue-green hills rising beyond the purple field on the far left horizon.
- 学到：横版 1792×1008 也走得通（`1280×720` 的放大版；`1920×1080` 会被拒）；「warm rim along her hair and shoulder」这类轮廓光在花田横版是可接受的（自然逆光）。s7022 因手臂断层被剔除，s9022 可用 → 同 prompt 多抽 seed。

## A3. D024_野花山坡（s9024）— 横版山野
- 用户：「9015，7015，9022，9024 保留正式」
- 文件：`outputs/正式CG/D024_野花山坡/D024_s9024_3584x2016_esrgan.png`；源：`out/moss_d_hires2/prompts/D024_draft.json`
- 尺寸 1792×1008 → 3584×2016；seed 9024
- caption（`meta=["anime illustration","film still"]`）：
  > A bright mountain-meadow anime film still, 35mm lens at chest height on a slope of wildflowers in the early afternoon. Puffy clouds drift in a deep blue sky, and the sun shines from the upper left. zhizhi, a girl with long golden-blonde twintails and bright blue eyes, in a white short-sleeve dress, stands knee-deep among purple and white wildflowers in the left third, her skirt hem and hands hidden by the blooms, her arms resting at her sides as she turns her head toward the viewer with a bright smile, hair lifted by a light breeze. Flowers and long grass crowd the foreground, some blurred in front of her knees; the same sunlight lights her hair and shoulder with a clean bright rim and makes the petals glow, casting a soft shadow into the grass beside her.
  > The flower slope rolls up to a ridge against the sky. Limited palette of meadow green, cornflower purple and sky blue, clean brushwork, film grain, crisp lineart, sharp focus on her face and bright blue eyes.
- items：`[0, 784, 1792, 1008]` wildflower heads and long grass in the near foreground, some petals blown out of focus, overlapping her knees.；`[1204, 364, 1736, 605]` the far flower-covered ridge rising against the sky on the right horizon.
- 学到：`turns her head toward the viewer with a bright smile` 也能在横版成立；手被花丛自然遮挡 + arms at sides 安全。

## A4. 高清批被收入正式CG的近景组（D012 / D014 / D016 / D018 / D025 / D011）
用户前期指定收入 `outputs/正式CG/`。这些是最早证明「`meta + layout + 蓝眼×2` 的 896×1152 竖图/1280×720 横图 → 高清 1232×1584 / 1792×1008」路线可行的样例。源草稿：`out/moss_cg100d/prompts/{D011,D012,D014,D016,D018,D025}_draft.json`（高清时用 `moss_hires.load_prompt_scaled(idx, W, H)` 等比放大 bbox 重编译）。
- D011_逆光回眸（s6011，D011_2464x3168_esrgan）：85mm 近景回眸，结尾 `... crisp lineart, sharp focus...`；源 D011_draft。
- D012_雪中仰望（s4012）：`A cinematic close-up ... heavy snowfall in blue dusk light ... face tilted up toward the falling snow with a soft, wondering smile ... a thick cream scarf wraps her neck, hands tucked away inside her coat.`（手在口袋里——户外厚外套的合理藏手，比「背后交握」安全）。
- D014_树隙光斑（s4014、s5014）：`85mm ... leafy grove ... face turned three-quarters toward the light with eyes half closed in a gentle, peaceful smile, dappled sun spots sliding across her cheek and collar bone; she wears a simple white cotton blouse, hands out of frame.`
- D016_夜空灯火（s4016）：`85mm ... quiet field at night ... head tilted up ... a cream scarf ... hair falling back over her shoulders; hands out of frame.`
- D018_海风长发（s4018）：`85mm ... beach ... turned three-quarters toward the sea wind, laughing softly as her hair streams across her face ... white linen shirt`
- D025_油菜花田（s4025，1792×1008→3584×2016）：`A sunny spring anime film still, 35mm lens at chest height in a bright yellow rapeseed field ... eyes closed in a contented smile ... hands held loosely behind her back`（闭眼微笑，不需要瞳色词；此张是「手在背后」少数没崩的）
- 学到：近景（胸像/腰上）是成功率最高、精细度最好的景别；景别越大（全身/远景）对手、瞳色、发虚越敏感。

## A5. L03_大光圈街头（s4203）— 85mm f/1.2 光圈效果样张
- 用户：「4203 保留正式」
- 文件：`outputs/正式CG/L03_大光圈街头/L03_s4203_2464x3168_esrgan.png`；源：`out/moss_lens10/prompts/03_f1.2_bokeh_prompt.txt`；seed 4203；1232×1584→2464×3168
- 提示词（**caption-only**，不含 zhizhi 以外的布局/meta；纯镜头测试）：
  > An 85mm f/1.2 lens portrait in a vertical frame, paper-thin depth of field, on a city street at dusk. zhizhi, a girl with long golden-blonde twintails and bright blue eyes, is framed from the chest up on the right side, turned toward the camera with a soft smile, a few loose strands of hair across her cheek, the tip of her nose and her eyelashes razor sharp, wearing a navy coat. The street behind her melts into huge round bokeh discs of amber, rose and teal neon, dozens of soft overlapping circles of light; a thin golden rim light glows along her hair. crisp lineart, sharp focus on her face and bright blue eyes, dreamy and intimate.
- 验证：同一提示词 6 个 seed（4103/4203/4303/4403/4503/4603）6/6 可用，「大光圈」是本批最稳的光学效果；s4203/s4403/s4503 评价最好。
- 学到：光学效果用「光学机制 + 画面后果」写（`f/1.2 → paper-thin depth of field`；`street melts into huge round bokeh discs of amber, rose and teal neon`）；半身构图下发型会读成「侧扎高马尾/半扎+披发」而非严格双马尾 → 要严格双马尾加写 `two matching twintails hanging on both sides`（待验证）。

---

### 待用户确认（候选，尚未被明确说「好」）
- D053 v4（`outputs/moss_hires_v2/D053_v4/D053_s15053_*.png`）：半身 + 手自然露出（一手按头顶被风吹的头发、一手脸侧掌心挡水），我的复核 9.5/10；用户未最终表态。
- 真实景点 v6 十张（`outputs/moss_real_test/`）：02 s5821、05 s5805、06 s5806 等为 v6 修复版；用户尚未逐张表态。
