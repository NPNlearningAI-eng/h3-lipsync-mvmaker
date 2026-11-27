# 02 · Lip sync và ngôn ngữ biểu diễn

## 1. Chuẩn bị audio

- Cắt audio mỗi clip ở chỗ ca sĩ lấy hơi (đo envelope, `scripts/audio_map.py`). Câu verse dài 12s cắt đôi khoảng 6s; chorus hát liền thì giữ đoạn 6 đến 10s.
- **Vocal stem đơn:** H3 bắt khẩu hình chắc nhất, nhưng nếu không tách nhịp thì ca sĩ nhún theo từng âm tiết (observed test S09-01).
- **Audio có nhạc nền nhỏ phía dưới** (user chủ ý dùng từ verse1-1 v3): H3 vẫn giữ lip sync và bắt groove; ban nhạc đánh theo beat tốt hơn. Khai báo rõ hai vai trò.
- Đo lại từng file trước khi đặt mốc: mỗi bản cắt có thể vào hát sớm/muộn vài trăm ms so với stem cũ. Đọc mp3/wav bằng `av` (+ AudioResampler sang mono float); wav s32 đọc thô sẽ sai thời lượng.
- Phách bài: `t = phase + k × (60/BPM)`; trừ thời điểm đầu clip để ra mốc trong clip. Kiểm kick thật trước khi chọn nhún mỗi phách hay mỗi 2 phách.
- Shot không hát nhưng chạy theo nhạc (b-roll trên nền đoạn hát): nạp đoạn mix làm soundtrack và ghi `Nobody in the video sings` (xem mục 8).
- Khi dựng: tắt audio mọi clip, dùng full mix master. Verse/chorus lặp có thể dùng lại clip lần 1 nếu đo lệch nhịp nhỏ (±0.08s), đặt đúng offset.

## 2. Khai báo audio

```text
<Audio 1> is the recording of this verse line with her lead vocal clearly in front and the band's music underneath, about 6.7 seconds long, governing the singer's vocal performance, phrasing and timing and the groove of the music.
```
Retention: `<Audio 1>: fully_copy - the complete recording at its original speed and timing.`
Soundscape: `Use <Audio 1> as the complete copied track, preserving the original vocal timing, breaths and phrasing.` `non_diegetic_music: N/A`.

## 3. Lời và khẩu hình

```text
Following the original timing of <Audio 1>, <Subject 1> (S1) sings the complete line with a warm voice that grows stronger toward the end, starting at 00:00.400:
<d>[Vietnamese] Đợi chờ mình anh dưới cơn mưa qua làm giá băng, nên lòng tôi xiết lại.</d>
```
- **Mặc định chỉ viết dòng lời `<d>` + một câu đồng bộ, không tả khẩu hình từng chữ có mốc:** `her lips and jaw move in exact sync with the vocal of <Audio 1>, syllable by syllable, at the recording's own timing`. Các câu tả khẩu hình từng âm tiết kèm mốc giờ là "chữ" tranh quyền với audio: H3 dễ **tự hát lại** theo chữ thay vì copy bản thu (mất nhạc, mất beat, lệch nhịp theo mốc đoán sai); bỏ các câu đó thì H3 copy đúng audio và nhép đúng timing (user-verified, V2-1 MV Thanh xà 27/11: tương quan sóng ra/vào 0.20 khi hát lại).
- Lời nguyên văn theo file lời của user. **Dấu câu = chỗ nghỉ**: dấu chấm sau "đêm nay" làm ca sĩ ngậm miệng lấy hơi giữa câu hát liền (user-verified lỗi). Chỉ đặt dấu ở chỗ audio thật sự nghỉ; câu hát một hơi thì ghi rõ `as one continuous phrase in a single breath, "mưa qua" flowing straight on into "làm giá băng" with her lips still open`.
- Ghi hơi thở thật: `Only at the comma after "băng", at 00:04.000, she catches a quick small breath through parted lips`.
- Cue khẩu hình theo nguyên âm **chỉ khi render ra miệng mở quá ít** (user-verified V1-1 MV Thanh xà: v1 môi chỉ hé → v2 có cue thì rõ), dùng ít mốc và mốc phải đo chuẩn (tiếng Trung/hát luyến: đo cao độ f0 trên stem giọng, envelope không tách được chữ). Chữ hát lướt thì gom cả cụm vào một mốc (`glides quickly through "mong bóng" as one connected pair ... without closing her lips between them`); mỗi chữ một mốc làm H3 tách thành nhịp riêng (user-verified C1-1). Hàm mở ở nguyên âm mở (a, ơ), môi tròn ở u/ô/o, môi kéo ngang lộ răng ở i/ê/á. Chữ hay bị nuốt thì tách từng âm tiết có mốc: `her jaw opens on "làm" at 00:03.300, her lips spread wide and her teeth show on "giá" at 00:03.500, and her mouth opens round on "băng" at 00:03.700`.
- Nốt ngân cuối: `on the final word "lại" her mouth opens wide and holds the note until it fades`; sau đó `brings her lips together into a soft closed-mouth smile`.
- Biểu cảm tả bằng mắt, mày, khóe miệng (`the corners of her mouth lift between the words`), không dùng từ cảm xúc trơn.
- Miệng phải đọc được: mặt gần profile thì môi khó đọc, cho nhân vật xoay đầu về góc 3/4 với máy sớm (`slowly turns her head a little toward the camera, so that by 00:00.600 her face is in a clear three-quarter view with both lips fully visible, while her eyes keep gazing ...`); tránh chữ `softly`, `calm` cho miệng (kéo môi khép); khung trung/cận, mic thấp hơn môi một chút (`The grille stays slightly below her lips, so her mouth and jaw remain clearly visible`). Tay rút mic che miệng đúng chữ "giá" thì H3 nuốt chữ (user-verified).

## 4. Nhịp cơ thể tách khỏi lời

Mẫu đã đạt 4/4 (user-verified test S09-02):
```text
Her body keeps its own slow, steady dance pulse, separate from her singing: only her lips and jaw move with every syllable, while her knees dip exactly once per beat, four even dips for each sung line. During the first line her knees dip at 00:00.520, 00:01.290, 00:02.060 and 00:02.830; ...
```
Cường độ theo đoạn (user-verified qua nhiều lượt chê "nhún dữ quá"):

| Đoạn | Cách viết |
|---|---|
| Đầu verse, tình cảm | không nhún; đầu rung nhẹ theo giọng, tay nhỏ, một tay giữ mic, tay kia nắm thân stand, vai gần yên |
| Cuối verse có beat | `Her legs and hips stay steady. Only her shoulders sway softly from side to side in short, small movements, and her head sways lightly with them`; liệt kê chữ rơi vào phách kèm mốc. `knees bend and spring back` ở close-up = quá mạnh |
| Chorus, cảnh trung/toàn | nhún đầu gối mỗi phách (hoặc mỗi 2 phách theo kick), hông đung đưa |
| Chorus, cận góc thấp | hai tay ôm mic vừa hát vừa nhún nhẹ; giơ tay vẫy để dành cho trung/toàn |

Chưa rõ năng lượng một đoạn thì hỏi user hoặc đề xuất mức nhẹ.

## 5. Mic và tay

- Mic không dây đen một khối (`a black cordless handheld microphone, one compact solid piece`); mic có dây làm H3 vẽ dây rối.
- Câu tình cảm: hai tay ôm mic trên kẹp, mắt khép hờ, đầu nghiêng; hoặc tay phải giữ mic, tay trái nắm thân stand dưới tay phải.
- Câu sôi nổi: nhấc mic khỏi kẹp, đứng cạnh stand. Nghỉ câu: hạ mic xuống ngực, cười với crowd, liếc bạn diễn.
- **Rút mic theo bước có mốc**: tay nào nắm thân mic (chữ X), nhấc khỏi kẹp (chữ Y, giữ grille dưới môi), chỉ sau khi mic rời kẹp tay kia mới hạ xuống thân stand và nghiêng stand; xoay người trong 0.6s; tới pose keyframe 2 ở chữ Z.
- Nốt cao: ngửa đầu, cằm nâng, mic ngẩng theo, khuỷu dang.
- **Tay vẫy trên đầu như con lắc**: `rises straight up, arm extended` ra tay duỗi cứng bật ra. Viết tay đi từ khuỷu gập, nghiêng về một bên thành vòng cung che trên đầu; vẫy sang phía tay duỗi thì duỗi, vẫy về phía kia thì gập lại; vào ra nhẹ nhàng mỗi bên theo phách.
- Thư viện cử chỉ: xòe tay vươn ra crowd, tay đặt ngực, vén tóc, chỉ tay, tạo hình trái tim, quay lưng nhìn biển đèn, ra mép sân khấu cúi về hàng đầu.
- Khoảng không hát (break, solo, outro): mic thấp ngang hông, bước theo nhịp, nhìn hai bên vẫy crowd, hất tóc, cười tinh nghịch; môi khép hoặc cười.

## 6. Ban nhạc và nhạc cụ

- Chung một nhịp: `The whole band shares the same pulse: the guitarist, the keyboardist and the bassist nod their heads once on each of those same beats.` Trống đập cymbal ở phách mạnh có mốc. Guitarist quay đầu cười với ca sĩ.
- Guitar: tay trái đổi hợp âm theo nhạc, có mốc và vị trí phím (`fingers lift together, slide along the neck, land together on the beat`); câu verse dài 2 ô nhịp có khoảng 4 hợp âm, chorus đổi 1 lần mỗi câu.
- Piano/keyboard: chạy ngón tả hướng (`her right hand runs quickly along the keys toward the far end at screen-right, her fingers rippling across them note by note, her left hand pressing a chord`), vai nhấc theo đoạn chạy, gật đầu ở nốt cuối.
- Trống: dùi rơi đúng mốc kick/snare; chiêng cymbal rung sau cú đánh.
- Shot solo: nạp stem nhạc cụ; nhạc công diễn bằng tay, đầu, vai; ca sĩ ở nền cười hoặc đung đưa, môi khép.

## 7. Crowd

- Crowd vẫy mỗi người lệch nhịp nhẹ, lightstick theo phách, bóng đầu fan ngược sáng tiền cảnh, fan nhắm mắt hát theo.
- **Tay fan tiền cảnh** (`hands reach up toward her` ra cánh tay mờ đỏ quờ quạng như zombie, user-verified lỗi): tả từng tay theo vị trí khung, mọc từ mép dưới khung, hình dáng người bình thường, cử động ít (một tay cầm điện thoại giữ yên quay phim, một tay mở vẫy nhẹ ở cổ tay).
- Crowd hát theo: thử nạp vocal stem cho cận fan nhép (untested); loạn khẩu hình thì đổi sang full mix và ghi môi khép.

## 8. Cảnh không hát chạy trên nhạc (b-roll trong đoạn hát)

```text
<Audio 1> is the recording of the final-chorus line, with the lead vocal and the full band, ending on a long held note, about 9.5 seconds long; it is the soundtrack and governs the timing and the mood of the scene. Nobody in the video sings.
```
Mỗi shot nhắc `Nobody sings; their lips stay softly closed or slightly parted.` Cut đặt ở chỗ đổi câu (`At 00:05.800, right as the final line begins, the camera cuts to ...`). Mẫu đầy đủ: `assets/example_broll_on_song.txt`.

## 9. Nhiều shot trong một lượt hát

Chạy tốt khi mỗi shot có keyframe riêng và cut đặt ở chỗ lấy hơi hoặc sau nốt cuối (chorus1-3: đi ngang chữ T rồi đi tới máy lùi, user rất ưng). Shot phụ (keyboard chạy ngón dẫn vào chorus) gắn đúng đoạn nhạc trong audio. Mẫu: `assets/example_lipsync_two_keyframes.txt`.
