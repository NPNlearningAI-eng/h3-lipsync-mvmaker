# h3-lipsync-mvmaker: skill làm MV nhép nhạc bằng MiniMax H3

Skill giúp trợ lý AI (Claude, ChatGPT, Gemini…) **viết prompt MiniMax H3 cho MV ca nhạc**: shot hát nhép (lip sync) theo audio, b-roll câu chuyện, cảnh hài, cảnh action cuối MV, prompt ảnh keyframe, đo nhịp bài hát và soi lỗi bản render.

Skill được rút ra từ quá trình làm MV thật của kênh **NPC học dùng AI** (khoảng 80 clip H3). Bên trong là các quy tắc đã phải trả giá bằng nhiều lượt render hỏng.

## Bạn nhận được gì

- **12 quy tắc viết prompt H3 đã kiểm chứng**: câu Facial Realism, chỉ viết câu khẳng định, khóa số lượng, camera chạy từ frame đầu, nhịp cơ thể tách khỏi lời hát, đặt keyframe…
- **Cách viết prompt hát nhép**: khẩu hình theo nguyên âm, mic và tay không che miệng, ban nhạc, đám đông, lưới frame 17k+5 @24 fps.
- **B-roll chạy trên đoạn hát** ("Nobody in the video sings"), cảnh POV, cảnh hài có thoại, cảnh biến hình và VFX.
- **Prompt ảnh keyframe** (Krea2, ChatGPT, Qwen Edit), cách làm sheet nhân vật.
- **8 prompt mẫu hoàn chỉnh** trong `assets/`.
- **2 script Python**: `audio_map.py` đo BPM và mốc phách; `contact_sheet.py` cắt khung hình từ video để trợ lý "xem" bản render.

Trợ lý trao đổi với bạn bằng tiếng Việt, còn prompt cho H3 viết bằng tiếng Anh. Lời hát giữ nguyên ngôn ngữ gốc.

## Cài đặt: tải ZIP rồi nhờ trợ lý tự cài

Bấm nút xanh **Code → Download ZIP** ở đầu trang này, rồi làm theo trợ lý bạn dùng.

### Claude Code
Bỏ file zip vào thư mục dự án, mở Claude Code tại đó rồi dán:
```
Giải nén file h3-lipsync-mvmaker-main.zip, chép thư mục skills/h3-lipsync-mvmaker vào .claude/skills/ của dự án này (hoặc C:\Users\<tên tôi>\.claude\skills\ nếu tôi muốn dùng mọi nơi). Xong thì kiểm tra bạn đã nhận skill h3-lipsync-mvmaker chưa.
```
Chỉ cài ở **một** chỗ, tránh hai bản trùng tên.

### claude.ai (web, app)
Giải nén, nén lại riêng thư mục `skills/h3-lipsync-mvmaker` thành `h3-lipsync-mvmaker.zip` (thư mục skill nằm ngay gốc file zip), rồi tải lên ở **Settings → Capabilities → Skills**.

### ChatGPT, Gemini và trợ lý khác
Tải file zip lên khung chat (hoặc vào phần kiến thức của một GPT / Gem / Project), rồi dán:
```
Đây là skill h3-lipsync-mvmaker. Hãy đọc SKILL.md trước, rồi đọc các file trong references/ và assets/ khi cần như bảng "Đọc gì, khi nào" trong SKILL.md chỉ dẫn. Từ giờ, mỗi khi tôi nhờ viết prompt MiniMax H3 cho MV, lip sync hay b-roll, hãy làm theo đúng skill này.
```
Trợ lý nào chạy được code thì dùng thêm được 2 script trong `scripts/`.

## Dùng thử

Gửi cho trợ lý: ảnh keyframe (khung hình đầu), sheet nhân vật nếu có, file audio của câu hát (hoặc lời hát + mốc giây), rồi nói:
```
Viết prompt H3 Ref2VA lip sync cho câu này: ca sĩ là người trong ảnh, hát chậm, trữ tình, camera đẩy vào chậm.
```
Render xong, gửi lại clip (hoặc vài ảnh chụp từ clip) và nói chỗ nào chưa ưng để trợ lý sửa.

## Cần có

- ComfyUI có MiniMax H3 (workflow, model và custom node xem video hướng dẫn trên kênh).
- Chỉ cần nếu muốn chạy script: Python ≥ 3.10 và `pip install av opencv-python numpy scipy soundfile`.

## Nên biết trước

- **Trợ lý không nghe được audio.** Mốc giây, nhịp, lời hát phải lấy từ script đo hoặc do bạn đưa vào.
- Thiết lập render trong skill (model hybrid b25-49 int8, Turbo LoRA 0.7, 8 bước…) là bộ kênh đang dùng. Bạn dùng model khác thì báo cho trợ lý biết.
- Skill chỉ soạn prompt, đo và chẩn đoán lỗi. Bạn vẫn tự render trong ComfyUI.

## Giấy phép

[CC BY-NC-SA 4.0](LICENSE). Nói dễ hiểu:
- **Miễn phí**, ai cũng dùng và sửa được.
- **Ghi nguồn** "NPC học dùng AI" kèm link repo này khi chia sẻ lại.
- **Không dùng cho mục đích thương mại**: không bán, không đưa vào khóa học, Patreon hay nhóm kín thu phí.
- **Bản sửa phải chia sẻ lại** bằng đúng giấy phép này.

Video bạn làm ra bằng prompt của skill là của bạn. Riêng model MiniMax H3 có giấy phép riêng (MiniMax H3 Community License), hãy đọc trước khi dùng.
