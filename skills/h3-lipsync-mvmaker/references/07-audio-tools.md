# 07 · Đo audio, xem render, công cụ

Claude không nghe được audio và không xem được video trực tiếp: mọi mốc lấy từ đo đạc, mọi nhận xét render lấy từ contact sheet. Script cần Python với `av`, `cv2`, `numpy`, `scipy`, `soundfile` (`pip install av opencv-python numpy scipy soundfile`); không cần ffmpeg. Chạy script bằng đường dẫn tuyệt đối tới thư mục `scripts/` của skill.

## 1. `scripts/audio_map.py`

```bash
python <skill>/scripts/audio_map.py "<file.mp3>" --bpm 78
python <skill>/scripts/audio_map.py "<mix.wav>" --start 214.6 --end 244.3
python <skill>/scripts/audio_map.py "<clip.mp3>" --bpm 78 --phase 0.45 --start 24.58
```
In ra: thời lượng, số frame H3 (lưới 17k+5) và timestamp frame cuối, envelope 0.1s (thấy chữ hát và chỗ lấy hơi), onset dải thấp (kick, boom), mốc phách trong clip dạng `00:0S.mmm`.

- **BPM tự ước lượng từ clip ngắn hay sai tỉ lệ.** Đo một lần trên full mix (hoặc dùng BPM từ Suno/DAW), rồi truyền `--bpm` cho mọi clip. Pha lưới tự chọn theo năng lượng kick (kiểm: p2 ra 0.46/1.23/2.00, khớp đo tay 0.44/1.21/1.98).
- Audio có nhạc nền: chỗ nghỉ không về im lặng; đối chiếu file lời của user và timestamp họ ghi.
- Nhạc kết: tìm boom, riser, drop, điểm beat dừng, đuôi nhỏ dần (`--start/--end` trên mix). Bài này: boom 214.6/217.6/220.6, riser 223.5–226.0, drop 226.0, beat dừng 236.5, im ở 242.5.
- Đoạn lặp (verse 2 dùng lại audio verse 1): so envelope từng cửa sổ 3s để ra offset (bài này +73.88s = 24 ô nhịp).

## 2. `scripts/contact_sheet.py`

```bash
python <skill>/scripts/contact_sheet.py "<render.mp4>" 0 8.0 0.33 <scratchpad>/sheet.jpg
```
Tham số: video, giây đầu, giây cuối, bước, file ra. Ghép lưới 4 cột, mỗi ô có nhãn thời gian; mở ảnh bằng Read. Bước 0.33s cho render 8s; 0.4s cho clip tham chiếu 15s. Dùng để:
- Xem clip tham chiếu (wand fight, singing live) và rút cấu trúc shot, đường máy, nhịp cut trước khi viết prompt.
- Chẩn đoán render: đối chiếu từng mốc trong prompt (máy ở phía nào, ai làm gì lúc nào, cut ở đâu).

## 3. Bài hát mẫu của dự án

78 BPM, phách 0.769s, ô nhịp 3.077s, pha lưới 0.45s; lên tông +2 ở 2:30.8 và +1 ở 2:55.7; kick chorus rơi mỗi 2 phách. Đây là ví dụ để kiểm script, không phải hằng số cho bài khác.
