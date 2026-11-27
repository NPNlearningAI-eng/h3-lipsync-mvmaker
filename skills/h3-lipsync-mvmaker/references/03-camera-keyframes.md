# 03 · Camera, keyframe neo và chuyển cảnh

## 1. Camera cơ bản

- Luôn: `with the camera already moving at the very first frame` (không có thì máy bắt đầu trễ vài chữ khi audio chạy ngay frame đầu, user-verified).
- Một động tác máy là một câu: hướng + tốc độ + điểm tới + mốc dừng. `The camera pulls straight back at her eye level in one continuous unbroken move ... at 00:03.700, exactly on "băng", it arrives at the chest-up framing of <Picture 2> ... It holds that framing perfectly still from 00:03.700 until the cut.`
- Không ghi điểm dừng thì máy tiếp tục chạy ở phần thừa cuối clip.
- **Câu hát trữ tình / b-roll chậm: không cho máy dừng giữa câu.** Ghi mốc dừng + `holds perfectly still` thì H3 đi tới đích còn sớm hơn mốc rồi đứng yên, nửa sau câu thành cảnh chết (user-verified V1-3 MV Thanh xà). Viết: `keeps creeping forward at one constant, unhurried speed ... from the first frame all the way to the last frame, still moving at the last frame`, khung đích lỏng (ngực trở lên) để quãng đường ngắn → máy chậm.
- Truck: `trucks very slowly sideways toward screen-right at one gentle, even speed`. Dolly theo người chạy: `moves straight backward at her exact running speed, keeping her centered and at the same size`.
- Rack focus: `At the first frame the focus is on the wand ... At 00:03.000 the focus slides slowly back to his face, and by 00:03.600 his face is sharp and the wand is soft.`
- Zoom: `the lens zooms out smoothly and steadily at one even speed until 00:02.700` (khác với dolly).
- Rung: tả nguyên nhân và độ (`the camera starts to shake, small and fast, like the first moment of an earthquake ... growing stronger`; `jolts hard with the blast`; `shaking easing off second by second`).

## 2. Arc và đi vòng

- Arc ≤ 120° và đi về phía mặt nhân vật đang hướng tới thì chạy được. Arc dài hay đi sai phía, kể cả khi ghi `toward screen-left` (chorus1-1, finale s4.5, observed nhiều lần).
- Khóa bằng "máy thấy phía nào" tại 2 đến 3 mốc: `At 00:02.800 it is at her right side, seeing her right shoulder and the side of her face. At 00:05.000 it is behind and above her right shoulder, looking past her hair toward the stars.` (broll star magic, user-verified "arc về sau ok").
- Nếu cần vượt qua một đường (tia phép, trục cầu) để sang phía bên kia: ghi rõ máy bốc lên và đi qua đường đó, và mô tả hình ảnh sau khi qua đã đảo (`the red beam is now on the screen-left side of the frame and the far balustrade on screen-right`), thêm `The camera travels around him in one direction the whole time` (s4.5 v3).
- Phương án chắc hơn: cắt shot ở giữa cú vòng, hoặc thêm keyframe khung cuối cùng bối cảnh.
- Drone: `moves like a drone in one continuous, smooth, unbroken move at one even speed: it travels in a half arc in front of them toward screen-right while rising higher, tilting up gradually ... by 00:05.300 looking up into the open night sky`.
- Bay theo vật (tên lửa, luồng phép): máy bay cạnh vật ở tốc độ của nó, mốc góc nhìn theo phần nào của vật đối diện máy (mũi hơi hướng máy → góc ngang thuần → chếch sau thấy đuôi lửa).

## 3. Keyframe neo

| Vị trí neo | Khi nào | Rủi ro |
|---|---|---|
| Frame đầu của shot | Mặc định | Không |
| Frame cuối của shot (`is the last frame of [Shot 2], at 00:07.200`) | Chuyển trạng thái rõ: K5A tóc đen → K5B tóc vàng; tia đỏ phát rồi mới chạm nhau ở keyframe | Phải cùng bối cảnh và khung với frame đầu |
| Giữa shot (`is the keyframe of the same [Shot 1] at the 00:04.300 mark`) | Đổi tư thế lớn trong một câu hát (rút mic) | H3 nhảy vào pose ngay từ frame đầu rồi đứng chờ (observed). Phải tả pose mở đầu khác hẳn, chuyển động liên tục có mốc từng chữ, và ghi trong retention `the pose appears only at this mark` |

- Ảnh đầu và ảnh neo khác bối cảnh: H3 morph nền (refrain1-1). Bỏ neo, tả pose cuối bằng chữ.
- Keyframe có vật đứng sẵn mà muốn vật xuất hiện sau (tia đỏ có sẵn trong ảnh toàn): chuyển ảnh đó thành neo cuối, frame đầu tả "only a small red glow at the tip", có mốc bắn (finale s4 v2, sửa lỗi tia đứng chờ).
- Hai keyframe cùng nhân vật khác trang phục trong một clip: H3 đổi trang phục giữa chừng (ball scene v1). Giữ một keyframe, shot còn lại tả bằng chữ hoặc dùng cận cảnh không thấy trang phục (cận mắt).
- Frame cuối của render trước làm `<Picture 1>` cho lượt sau: nối liền tuyệt đối (s4 → s4.5, s4.5 → s4.6).

## 4. Nhiều shot trong một lượt

- Mỗi shot một nhiệm vụ, keyframe riêng nếu có. Cut ở chỗ lấy hơi, cuối nốt, hoặc trên một cú flash/whiteout (ẩn cut).
- Cắt giữa động tác (match on action): shot 1 bắt đầu cú vung, shot 2 (keyframe chính diện) đâm nốt vào ống kính (finale s4 v2).
- Shot không có keyframe: tả đủ cỡ cảnh, góc, nền, ánh sáng; dùng keyframe khác làm `attribute_transfer` cho ánh sáng/bối cảnh.
- Lượt dài nhiều sự kiện (finale C4 4.5s nhồi 6 sự kiện) dễ dồn; tách thành 2 lượt.

## 5. Ánh sáng chuyển

- Đổi hướng sáng giữa hai keyframe: ghi mốc bên này mờ dần, bên kia lên dần, xong trước mốc keyframe 2 (verse1-4, user rất thích).
- Low-key theo tia phép: `as if the exposure is set for the bright magic: the glowing beams are the brightest things, everything else falls away into deep darkness; the man is lit only by the red glow of his own beam` (s4.5, user-verified). Keyframe sáng vẫn dùng được: đánh dấu `attribute_transfer` và ghi bỏ exposure của nó.
- Ánh sáng tới trước vật: `a red glow starts to flood in from the screen-left side before any red bolt can be seen: first on her wand hand, then across her shirt ...`.
- Whiteout kết shot: `by 00:01.800 the entire frame is filled with glowing red light around a white-hot center`; shot sau mở `a last glare still covers the frame and fades away by 00:02.300`.

## 6. Quay chậm và tốc độ

- Đếm số bước/sải: `about three slow steps each in the whole shot`; `in 5 seconds he only lifts his right foot and brings it forward`; slow-mo chạy 30× = 1 sải trong 5s.
- Ramp: `the slow motion eases smoothly back to real speed by 00:01.200`.
- Trộn tốc độ: người bất động như tượng + môi trường chạy tốc độ thật (aura farming, s10 v3). Nếu viết cả clip "extreme slow motion" thì nền (nấm lửa) cũng chậm theo.
