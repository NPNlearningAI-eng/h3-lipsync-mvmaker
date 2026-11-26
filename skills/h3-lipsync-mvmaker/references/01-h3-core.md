# 01 · H3 core: mode, format, frame, thiết lập, cách viết

## 1. Chọn mode theo input thật

| Input đi vào generation | Mode |
|---|---|
| Chỉ chữ | T2VA |
| Một ảnh là frame mở | I2VA |
| Hai ảnh là frame đầu và frame cuối thật | FL2VA |
| Một ảnh là frame cuối | L2VA |
| Sheet danh tính, đạo cụ, audio, ảnh tham chiếu, có thể kèm frame neo | Ref2VA |

- Nhân vật xuất hiện ở nhiều clip: **luôn Ref2VA + sheet**, kể cả khi nhân vật chỉ là chấm nhỏ (T2VA riêng lệch màu và lệch người, user-verified).
- Lip sync: Ref2VA có `<Audio 1>` (mục 2 file 02).
- T2VA chỉ cho cảnh không có nhân vật lặp lại (bầu trời, vụ nổ thuần).

## 2. Format

**Base (T2VA, I2VA, FL2VA, L2VA):** `integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music`. I2VA/FL2VA/L2VA thêm dòng alignment đứng đầu, ví dụ FL2VA:
`How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot N) aligns with the S.SS-second mark of the target video.`

**Ref2VA (dùng gần như mọi lúc):** sáu trường theo thứ tự, mở bằng câu Facial Realism:

```text
Facial Realism: Create a photorealistic 6.5-second horizontal 16:9 cinematic video with an f/2.0 aperture look and shallow depth of field.

subject_definitions:
<Picture 1> is the opening keyframe of [Shot 1]: <tả đúng ảnh: cỡ cảnh, góc, người, tư thế, tay, hướng mặt, nền, ánh sáng>.
<Picture 2> is the last frame of [Shot 2], at 00:06.400: ...            (neo cuối, nếu có)
<Picture 3> is a reference for the light, the place and her clothes in [Shot 2]: ... Take its light ...; its camera angle and her pose are replaced as described.   (tham chiếu, không phải frame)
<Subject 1> is the singer, defined by her character sheet, the Nth reference image, which shows this one person in several views: preserve her face, hair, earrings ...; her clothes are as in <Picture 1>.
<Subject 2> is the rocket launcher, defined by the Nth reference image ... There is exactly one launcher in this video.
<Audio 1> is the recording of ...
All of them are young adults in their early twenties.
The whole video keeps the color grade, contrast and saturation of <Picture 1> in [Shot 1] and of <Picture 3> in [Shot 2], with soft highlight roll-off.

summary:
[keyframe completion + reference generation + audio reuse] A 6.5-second ... in two shots. [Shot 1] starts from <Picture 1>: ... At 00:03.000 a hard cut to [Shot 2], which starts from <Picture 2>: ...

retention_analysis:
<Picture 1> (appears in [Shot 1]): partially_preserved - preserve ...; X moves as described.
<Picture 3> (appears in [Shot 2]): attribute_transfer - only its light, color and place; take nothing of its camera angle or pose.
<Subject 1> (appears in [Shot 1], [Shot 2]): fully_preserved - face, hair and earrings from the sheet, clothes as in <Picture 1>; take nothing from the sheet's layout, panels, white background or other outfits.
<Audio 1>: fully_copy - the complete recording at its original speed and timing.

detailed_description:
[Shot 1] Begin directly from <Picture 1>, with the camera already moving at the very first frame.
...
[Shot 2] At 00:03.000 the camera cuts to <Picture 2>, with the camera already moving at the first frame of the shot.
...

overall_soundscape:
...

non_diegetic_music:
N/A
```

- Tiền tố summary nối bằng ` + `: `[keyframe completion]`, `[reference generation]`, `[audio reuse]`, `[audio reference]`, `[video continuation]`.
- Marker retention: `fully_preserved`, `partially_preserved`, `attribute_transfer` (chỉ lấy thuộc tính: dáng, ánh sáng, bối cảnh), `weak_reference` (bóng mờ, nhân vật lướt qua), `fully_copy` (audio).
- Nhãn đúng thứ tự slot thật. Sheet là "the Nth reference image"; ảnh frame/tham chiếu là `<Picture N>`.
- Hai sheet của cùng một người (hai trang phục) được: ghi shot nào dùng sheet nào.
- Lời thoại/hát: `<d>[English, British accent] ...</d>`, `<d>[Vietnamese] ...</d>`. Cách nói (lực, cảm xúc) viết ngoài thẻ.
- Mốc trong shot: `At 00:02.400 ...`. Cut: `[Shot N] At 00:0S.mmm the camera cuts to ...`, tăng dần, nhỏ hơn thời lượng.

## 3. Lưới frame (24 fps, 17k+5)

| Frame | Giây | | Frame | Giây |
|---|---|---|---|---|
| 73 | 3.04 | | 175 | 7.29 |
| 90 | 3.75 | | 192 | 8.00 |
| 107 | 4.46 | | 209 | 8.71 |
| 124 | 5.17 | | 226 | 9.42 |
| 141 | 5.875 | | 243 | 10.125 |
| 158 | 6.58 | | 362 | 15.08 |

Frame cuối có timestamp (N−1)/24 (124 frame → 00:05.125). Lip sync: chọn mốc nhỏ nhất ≥ độ dài audio (6.22s → 158), phần dư viết đoạn khép miệng, cười, thở ra. Clip thường 6 đến 10 giây; 12 giây vẫn chạy nhưng ít chuyển động hơn.

## 4. Thiết lập render (user-verified sau test S09 và cả MV)

- Model `minimax_h3_hybrid ref2va b25-49 int8` + LoRA `minimax_h3_turbo_v4_step600_ema_pruned` @0.7. EMA cho da mềm hơn `dmad_dareties`; hai LoRA tăng tốc không bật cùng lúc.
- LoRA `facial-realism-close` cho cảnh cận/trung, đi cùng câu mở "Facial Realism:" (user-verified ở verse1-1, verse1-2: da bớt bóng nhựa rõ).
- 8 step, euler/simple, shift video 8 / audio 4. LoRA cinematic tắt.
- Lowres 1248×704 (992×544 làm mặt nhỏ, da nhựa, tóc bệt). Upscale latent ×1.5 → 1856×1056, 1 step, denoise 0.15 (denoise cao có thể vẽ lại miệng và lệch sync, inferred).
- Workflow 2 bước: WF1 gen + lưu AV latent; ổn thì WF2 load latent + upscale. Cắt audio trên node Director.
- Tối đa đã chạy: 6 đến 7 ảnh tham chiếu + 1 audio. Thiếu slot thì bỏ sheet của người đứng xa/mờ trước.
- Model hybrid diễn tiết chế: cử chỉ lớn phải có biên độ + mốc (`fully stretched high above her head at 00:04.300`).
- SelfLift: nhiều chuyển động hơn nhưng chất lượng thấp hơn, user không dùng.

## 5. Viết khẳng định và chống rò từ khóa

H3 chạy CFG 1, không có negative thật; mọi danh từ trong prompt có thể được vẽ ở bất kỳ shot nào.

| Ý muốn | Viết |
|---|---|
| Máy đứng yên | `the camera holds this framing perfectly still` |
| Không thêm vật | `There is exactly one X in this video, and it appears only in [Shot 2]` |
| Người không quay lại nhìn | `their eyes stay on the camera the whole time, the fire staying behind them` |
| Không bay thẳng như siêu nhân | tả cú nhào: `his back leg still pushing on the stones, his upper body thrown forward` |
| Nhân vật bất động như tượng | `hold the pose of <Picture 1> perfectly still, like statues; the only movement in them is a slow blink` |
| Không máu | `dry and bloodless: cracked plates, flakes, grey ash and glowing embers only` |

- Sau khi một vật rời cảnh, bỏ tên nó ở các shot sau và ở summary.
- Hai chủ thể không dùng chung cụm tả (vệt khói của nhân vật ≠ vệt khói của phi cơ).
- Hiệu ứng khí/ánh sáng gọi bằng vật liệu (`transparent golden fire rising like heat`, `a wall of dust`), tránh `ring`, `halo`, `circle` vì ra vòng cứng; tránh `spiral` vì ra xoay như mô tơ.
- Tên nhân vật nổi tiếng/IP: tả bằng ngoại hình; tên chỉ còn trong câu thoại. Ảnh thật giống diễn viên có thể bị ChatGPT từ chối sửa; khi đó dùng Qwen.

## 6. Look và da tóc

- Da: không tả. Không `visible pores`, `vellus hair`, `imperfections`, `matte skin` (ra cục sần, user-verified). Màu chỉnh sau trong DaVinci.
- Màu: `keeps the color grade, contrast and saturation of <Picture N>`; bỏ chữ kéo bão hòa như `bloom brighter`, `warm gold washing`, `bright` lặp lại.
- Tóc: tả như một khối mềm liền (`as one connected, flowing mass, with continuous soft waves travelling along its whole length from the roots to the tips`). Tránh `separate fine strands`, `flyaways`, `streams of hair` (ra 2 đến 3 lọn cứng như ảnh động).
- Tuyết: ba lớp độ sâu (`large soft out-of-focus flakes drifting close past the lens, clear flakes falling through the beams, fine snow beyond`); muốn tuyết dày dần thì ghi mốc tăng mật độ.
- Mọi nhân vật 18+ (`young adults in their early twenties`). Trang phục ngắn: giữ máy ngang mặt hoặc ngực, không góc gợi dục.
