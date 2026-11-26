# 05 · Keyframe và ảnh: Krea2, ChatGPT, Qwen Edit

## 1. Phân vai công cụ (theo dự án)

- **Krea2 + LoRA nhân vật** (trigger riêng, ví dụ `malfoyyy`): tạo keyframe có nhân vật chính đúng mặt. Nhân vật phụ không có LoRA thì tả ngoại hình chung, rồi ghép mặt từ sheet bằng Qwen/ChatGPT.
- **ChatGPT image**: sheet nhân vật, bối cảnh master, sửa chi tiết (confetti, pháo, đổi mặt, đổi đạo cụ). Có thể từ chối ảnh giống diễn viên thật.
- **Qwen Image Edit (ComfyUI)**: sửa giữ nguyên phần còn lại, đổi góc nhìn, ghép nhiều ảnh, inpaint có mask.

## 2. Prompt Krea2

- Mỗi prompt tự đủ: góc máy và cỡ cảnh đầu tiên, rồi nhân vật (trigger + ngoại hình + trang phục + biểu cảm + tay), rồi bối cảnh, cuối cùng khối style.
- Khối style dùng chung trong một cảnh (ví dụ finale): `Live-action fantasy war film still at night, thick drifting smoke and dust, scattered fires and glowing embers, cold blue-grey light with warm orange firelight, restrained desaturated color, natural skin with dirt and small scratches, torn and dusty school clothes, real stone rubble, shallow depth of field, anamorphic lens, fine film grain, cinematic 16:9 frame.`
- Khung nửa thân không nhắc tất, đùi, giày (Krea2 cho nhân vật ngồi xuống để hiện phần đó).
- Pose khó: tả từng chi riêng (chân nào gập, tay nào duỗi, hướng mặt so với màn hình); ghi `empty space at screen-left in front of the wand` nếu cần chỗ cho VFX sau.
- Tóc biến hình: `hair spiked upward like a crown of golden flames, defying gravity`. Khí năng lượng: `rises from the ground like heat, without any outline around his body`.
- Mô tả lại ảnh có sẵn để tạo lại: liệt kê đúng góc máy, phối cảnh (one-point perspective), vị trí từng vật trái/phải, ánh sáng, biểu cảm.
- Biểu cảm hỗn hợp (lo mà quyết tâm): `brows drawn together in a firm frown, slightly raised at the inner ends with worry ... lips pressed tightly together into a thin line, jaw set`.

## 3. Sửa ảnh (ChatGPT / Qwen)

Mẫu chung: `Edit this image. Keep everything exactly as it is: <liệt kê>. Change only <một thứ>: ...`

| Việc | Cách |
|---|---|
| Đổi nét mặt | Liệt kê giữ nguyên bố cục, pose, tóc, trang phục, nền, ánh sáng; chỉ tả mày, mắt, môi, hàm |
| Ghép mặt từ sheet | ảnh 1 = kết quả, ảnh 2 = sheet; `Replace only the young man's face ... Keep his expression exactly as in image 1 ... Take nothing from image 2's layout` |
| Đổi trạng thái (tóc đen → vàng) | Dùng chính ảnh đã ghép mặt làm đầu vào, để hai keyframe cùng một gương mặt |
| Đổi góc sang side view | Ghi máy đi 90° về phía nào của nhân vật, ai ở tiền cảnh, nhân vật quay mặt về phía nào màn hình. Nền thường giữ phối cảnh cũ → bước 2: thay nền (`the far parapet runs straight across the frame as one long horizontal band`) hoặc mask nền rồi inpaint |
| Thêm đạo cụ từ ảnh mẫu | ảnh 2 = ảnh đạo cụ; `exactly one launcher, same shape, proportions, colors ... in real scale`; ghi đạo cụ ở vai xa hay vai gần máy |
| Phản chiếu trong mắt | Vật bay thẳng tới = nhìn thẳng mặt trước: `a small round silhouette centered on each pupil ... the pointed tip as a single bright glinting point ... a ring of flame around the edge`; dùng mask quanh tròng mắt |
| VFX cho H3 (confetti, pháo) | Vẽ sẵn vào keyframe, H3 chỉ cho tiếp tục rơi/cháy |

## 4. Sheet nhân vật

- Mỗi giai đoạn trang phục một sheet (sân khấu, quá khứ/hồi tưởng, vũ hội...). Không trộn ref hai giai đoạn trong một clip.
- Sheet 3 đến 5 ô (cận mặt, trước, nghiêng, sau) đủ cho H3; ghi trong prompt `take nothing from the sheet's layout, panels, white background`.
- Phản diện/nhân vật mới giữa chừng: làm sheet ngay khi chốt tạo hình (tạo hình đầu trọc mới thay Voldemort gốc → sheet riêng, thay mọi ảnh tham chiếu mặt cũ).
- Chi tiết dễ trôi: bông tai (khuyên tròn bạc / thả đá đen / ngọc lục bảo), tất, mic có dây. Khi keyframe khác sheet, prompt ghi theo keyframe và dặn không lấy chi tiết đó từ sheet.

## 5. Dàn keyframe cho một cảnh

- Liệt kê keyframe theo thứ tự cảnh với mã (K1, K2, K5A/K5B...). Khi user đổi thứ tự, đổi theo mã của user.
- Cặp keyframe đầu/cuối cho biến đổi phải cùng khung, cùng nền (K5A/K5B, K6 side/K7 side).
- Hướng màn hình khóa cho cả cảnh (phản diện bên trái, đỏ đi trái sang phải; nhân vật chính bên phải, xanh đi phải sang trái); kiểm mọi keyframe theo luật này trước khi viết prompt H3.
