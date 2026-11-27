---
name: h3-lipsync-mvmaker
description: Làm MV ca nhạc và video nhép nhạc (lip sync) bằng MiniMax H3 (T2VA, I2VA, FL2VA, L2VA, Ref2VA) trong ComfyUI, từ tiền kỳ tới dựng. Viết prompt hát nhép theo audio, ngôn ngữ biểu diễn sân khấu (mic, nhún nhịp, ban nhạc, crowd), b-roll câu chuyện, cảnh hài và cảnh action finale; prompt keyframe Krea2, ChatGPT, Qwen Edit; đo nhịp và mốc audio; chẩn đoán render. Dùng skill này mỗi khi user nhắc tới MV, lip sync, nhép nhạc, ca sĩ hát, ban nhạc, verse/chorus, keyframe cho video H3, prompt H3, b-roll, Ref2VA hoặc gửi render H3 để sửa, kể cả khi họ không nói chữ "MV".
---

# H3 Lip Sync MV Maker

Skill rút từ dự án MV "Trái Tim Băng Giá" (4:04, khoảng 80 clip H3: lip sync, b-roll, hài, action finale). Trao đổi với user bằng tiếng Việt; prompt đích viết tiếng Anh; lời hát giữ nguyên ngôn ngữ gốc trong thẻ `<d>`. Skill chỉ soạn, đo và chẩn đoán; user tự render trong ComfyUI và báo lại bằng clip hoặc ảnh.

Nhãn chứng cứ khi nói về một kỹ thuật: `user-verified` (user xác nhận render đạt), `observed` (thấy trong clip/ảnh), `inferred` (suy luận), `untested`. Chưa có render thì không khen chất lượng.

## Đọc gì, khi nào

| Việc | Đọc |
|---|---|
| Mọi prompt H3 (format, mode, frame, thiết lập render, cách viết khẳng định) | `references/01-h3-core.md` |
| Shot hát nhép, ban nhạc, crowd, nhạc cụ, cảnh không hát chạy theo nhạc | `references/02-lipsync-performance.md` |
| Camera, keyframe neo, nhiều shot trong một lượt, arc, ánh sáng chuyển | `references/03-camera-keyframes.md` |
| B-roll câu chuyện, cảnh tình cảm, cảnh hài, thoại | `references/04-broll-story-comedy.md` |
| Prompt ảnh Krea2 / ChatGPT / Qwen, sheet nhân vật, sửa keyframe | `references/05-keyframes-images.md` |
| Cảnh phép thuật, đấu, nổ, biến hình, finale parody | `references/06-action-vfx.md` (và skill `h3-action-combat` nếu có) |
| Đo audio, BPM, mốc phách, số frame; xem render qua contact sheet | `references/07-audio-tools.md` + `scripts/` |
| Mẫu prompt hoàn chỉnh user đã chọn | `assets/` (bảng dưới) |

## Mẫu trong `assets/`

| File | Dạng |
|---|---|
| `example_lipsync_two_keyframes.txt` | Lip sync cận, rút mic giữa câu với keyframe ở mốc 4.3s, ánh sáng đổi phía, cut sang keyboard chạy ngón |
| `example_lipsync_chorus_two_shots.txt` | Chorus 2 shot đi bộ trên sân khấu (bản cũ chưa có câu "Facial Realism:", thêm vào khi dùng lại) |
| `example_broll_on_song.txt` | B-roll tình cảm chạy trên đoạn hát, "Nobody sings", drone arc + truck |
| `example_broll_pov.txt` | B-roll POV người yêu, không audio |
| `example_comedy_dialogue.txt` | Filler hài 2 shot, thoại, lật biểu cảm |
| `example_action_powerup_endframe.txt` | Biến hình 8s, neo frame đầu và frame cuối |
| `example_action_summon_prop.txt` | Triệu hồi đạo cụ từ hạt sáng, câu thần chú, neo cuối |
| `example_aura_farming_end.txt` | Kết phim: người bất động, nền nổ tốc độ thật |

## Quy trình một MV

1. **Tiền kỳ.** Khóa bài hát, lời, timestamp, các đoạn (intro, verse, chorus, break, solo, outro). Đo BPM và pha lưới phách (`scripts/audio_map.py`). Chốt look, bối cảnh, vị trí ban nhạc, trang phục từng nhân vật. Làm sheet nhân vật (một trang phục cho mỗi giai đoạn) và keyframe master.
2. **Lip sync trước.** Làm hết các shot hát theo thứ tự bài, đặt tên theo đoạn (`verse1-1` = câu 1 của verse 1, `chorus2-3`...), mỗi clip 6 đến 10 giây cắt ở chỗ lấy hơi. Xong phần hát mới làm b-roll câu chuyện để lúc dựng tự do cắt ghép.
3. **B-roll và câu chuyện.** Viết theo thứ tự bài, mỗi cảnh tự quyết nội dung và thời lượng, không cần bám nhạc từng frame.
4. **Finale / cao trào.** Cảnh action, phép thuật, parody: tách thành nhiều lượt gen ngắn, mỗi lượt một nhiệm vụ.
5. **Dựng.** Tắt audio mọi clip H3, chỉ dùng full mix master; verse/chorus lặp lại có thể dùng lại clip lần 1 với offset đo được; grade và grain đồng nhất trong DaVinci.

## Quy trình một prompt

1. Xem mọi asset user gửi (keyframe, sheet, clip tham chiếu, render cũ). Với video, tạo contact sheet bằng `scripts/contact_sheet.py` rồi đọc ảnh; không đoán nội dung video.
2. Xác định vai trò thật của từng ảnh: frame đầu của shot, frame cuối ở một mốc, tham chiếu dáng/ánh sáng/bối cảnh, sheet danh tính, đạo cụ. Đánh số slot theo đúng thứ tự user nạp.
3. Chọn mode (mặc định Ref2VA cho mọi nhân vật lặp lại) và số frame theo lưới 17k+5, sát độ dài audio.
4. Lập timeline nhân quả có mốc `00:0S.mmm`: lời và chữ rơi vào phách, động tác gắn vào chữ, mốc camera, mốc ánh sáng.
5. Viết 6 trường Ref2VA, chỉ câu khẳng định, khóa số lượng vật thể dễ bị nhân bản.
6. Lưu prompt vào file trong thư mục `prompts/` của dự án (tên theo đoạn, có hậu tố phiên bản `_v2`), đầu file ghi: thứ tự ảnh nạp, cấu trúc shot, ghi chú render cũ và rủi ro. Trả lời user ngắn: thứ tự ảnh, timeline chính, điểm tự quyết, rủi ro.
7. Khi user gửi render: dựng contact sheet, đối chiếu từng mốc, nói rõ cái đạt và cái lỗi, sửa đúng chỗ (đổi một biến mỗi lần), ghi chú lỗi vào đầu file bản mới.

## Mười hai quy tắc đã trả giá để học

1. **Mở prompt bằng câu Facial Realism, không tả da.** `Facial Realism: Create a photorealistic N-second horizontal 16:9 cinematic video with an f/2.0 aperture look and shallow depth of field.` (f/2.8 cho cảnh trung/toàn). Chữ tả lỗ chân lông, lông tơ, khuyết điểm làm mặt sần cục (user-verified).
2. **Chỉ viết khẳng định.** H3 không có nhánh negative; `do not`, `never`, `no` lôi chính khái niệm đó vào hình. Viết trạng thái mong muốn (`holds this framing perfectly still`, `exactly one launcher`).
3. **Nhân vật lặp lại luôn dùng Ref2VA + sheet**; sheet chỉ lấy mặt, tóc, trang phục; ghi rõ không lấy layout, nền trắng, trang phục khác.
4. **Camera đã chạy từ frame đầu và dừng ở mốc cụ thể** (`with the camera already moving at the very first frame`, `arrives at ... and holds it perfectly still until the last frame`).
5. **Keyframe đặt giữa shot làm H3 nhảy vào pose đó ngay khi cắt.** Ưu tiên: mở shot thẳng từ keyframe; hoặc neo keyframe ở frame cuối và tả pose mở đầu khác hẳn.
6. **Ảnh neo cuối phải cùng bối cảnh với ảnh đầu**, nếu không H3 morph nền.
7. **Arc > 120° hay đi sai phía.** Khóa vị trí máy ở 2 đến 3 mốc bằng "máy thấy phía nào của nhân vật", hoặc cắt shot.
8. **Nhịp cơ thể tách khỏi lời hát.** Chỉ môi và hàm theo âm tiết; nhún/lắc theo phách đã đo, ghi mốc; cường độ theo cảm xúc đoạn.
9. **Dấu câu trong `<d>` là chỗ nghỉ.** Chỉ đặt dấu chấm/phẩy ở chỗ audio thật sự nghỉ. Mặc định chỉ dòng lời + câu "lips and jaw move in exact sync with the vocal of <Audio 1>"; tả khẩu hình từng chữ có mốc làm H3 hát lại thay vì copy audio, chỉ thêm khi miệng mở quá ít (file 02 mục 3).
10. **Động tác tay không che miệng ở chữ đang hát**, mic để thấp hơn môi một chút.
11. **VFX đẹp phải có sẵn trong keyframe** (confetti, pháo, ánh sáng đặc biệt): sửa ảnh trước, prompt chỉ viết "tiếp tục".
12. **Một nhân vật một trang phục trong một clip**: hai keyframe khác váy là H3 đổi váy giữa chừng; bỏ bớt một keyframe thay vì mong H3 chọn.

## Thiết lập render đã chốt (user-verified, ComfyUI)

Model `minimax_h3_hybrid ref2va b25-49 int8` + LoRA `minimax_h3_turbo_v4_step600_ema_pruned` @0.7 (+ LoRA facial-realism-close cho cận/trung), 8 step, euler/simple, shift video 8 / audio 4, lowres 1248×704, upscale latent ×1.5, 1 step, denoise 0.15, 24 fps. Hybrid diễn tiết chế hơn bản DaSiWa Turbo: động tác lớn phải ghi biên độ và mốc. Không bật hai LoRA tăng tốc cùng lúc. Chi tiết và lý do: `references/01-h3-core.md`.
