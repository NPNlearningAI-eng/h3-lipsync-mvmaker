# 06 · Action, VFX và finale parody trong MV

Phần sâu về đòn đánh có ở skill `h3-action-combat`. File này giữ các mẫu đã chạy trong finale MV (đấu phép, biến hình, triệu hồi vũ khí, nổ).

## 1. Chia finale

Tách theo nhiệm vụ, mỗi lượt 4 đến 9 giây, không bám nhạc từng frame (cắt trong DaVinci). Ví dụ finale 10 lượt: hậu chiến → phản diện nhặt đũa → "It's over" + Hermione hét → lướt qua → chạy tới → tung phép + va chạm slow-mo → vòng qua phản diện → bị đánh bật → nhào đỡ → hóa vàng → filler hài → triệu hồi launcher → bắn + recoil → tên lửa chẻ tia → cận mắt + tan rã + nấm lửa → aura farming.

## 2. Đấu phép

- Mỗi phép một vật liệu riêng: đỏ = `straight, thick, violent beam of red lightning, jagged and crackling`; xanh = `stream of green light that writhes like a striking serpent, made of glowing green smoke and green-white electric threads`. Ghi phép nào to hơn.
- Tia phát ra từ đầu đũa ở mốc (`its tip holds only a small, growing red glow ... At 00:02.200 he thrusts the wand and a bolt erupts from its tip`), hai đầu tia lao vào nhau và chạm ở mốc trùng keyframe neo cuối.
- Va chạm slow-mo: `white-hot knot`, tia lửa, giọt nóng chảy, đá vụn lật chậm, `a faint shimmer of bent air`, bên mạnh phình dần về phía bên kia.
- Thua thế: ánh sáng tới trước (mục 5 file 03), nhân vật run gồng, tia đỏ nuốt luồng xanh ngược về đầu đũa, trúng ở mốc, whiteout.
- Bị hất văng: tả tư thế bay lưng trước theo sketch (`hips the lowest point; legs out toward where she came from; torso tipped back; head back; wand arm still reaching forward, hand open, the wand turning in the air in front of her fingers`); tóc và cà vạt bay về phía cô đến từ đó.

## 3. Biến hình / vận khí (K5A → K5B, 8s)

Thứ tự từng bước có mốc, mỗi bước một hiện tượng vật lý: gào → đất rung, máy rung nhẹ tăng dần → sét đánh xuống hai bên → mắt chớp sáng như bóng đèn chập → sợi điện bò từ vai xuống nắm tay rồi tắt → điện xẹt ngẫu nhiên ở vài chỗ → tóc bắt đầu dựng → khí vàng như lửa trong suốt bốc từ đất, đá nhấc lên → sóng xung kích hất tường bụi vào ống kính → cơ tay bành ra → tóc đổi màu từ gốc lên ngọn → khớp keyframe cuối. Người được ôm giữ yên, mắt nhắm suốt.

## 4. Triệu hồi vật (đũa → rocket launcher)

Câu thần chú → cắt góc nghiêng → vô số sợi sáng mảnh và hạt chảy về một điểm → nét sáng vẽ viền rỗng của vật đúng vị trí cuối (trên vai) → cùng lúc đũa tan thành bụi và hạt lấp đầy viền thành vật thật (kim loại, gỗ, màu đúng ảnh mẫu) → vật có trọng lượng rơi vài phân xuống vai → tay nắm báng → ngắm, khớp neo cuối. Khóa `exactly one launcher` và nạp ảnh đạo cụ làm `<Subject>`.

## 5. Bắn, chẻ tia, nổ

- Bắn: flash đầu nòng, đạn đi kèm vệt lửa và khói, backblast phun ngược ra sau (tránh phun vào người: `above her head`), recoil.
- Tên lửa chẻ tia: `splits apart around the warhead like water around the bow of a ship`, máy bay cạnh rồi ra sau.
- Cận mắt thấy vật tới: phản chiếu lớn dần, con ngươi co, ánh cam trên mặt sáng dần, lóe trắng.
- Tan rã kiểu anime nhưng người thật: `cracks into flat, angular, plate-like fragments like burnt ceramic and dry grey ash, the cracks glowing white-hot from inside ... stream away behind him into smaller and smaller pieces`; mặt vỡ sau cùng để giữ biểu cảm; dùng keyframe đã tan một phần làm frame đầu.
- Nấm lửa: cột lửa cuộn lên nuôi mũ, mũ tỏa ra hai bên và cuộn mép, đá cháy văng thành vệt, sóng bụi lao dọc cầu về phía máy, rung giảm dần.

## 6. Lỗi đã gặp ở finale và cách sửa

| Lỗi (observed) | Sửa |
|---|---|
| Ca sĩ vung đũa chỉ ngang vì keyframe chĩa thẳng nằm ở lượt khác | Đưa keyframe chĩa thẳng vào chính lượt đó, cắt giữa cú vung |
| Tia đỏ đứng sẵn chờ luồng xanh | Keyframe cảnh toàn thành neo cuối, frame đầu chỉ có đốm đỏ |
| Máy vòng cùng phía, không qua bên kia | Mốc "máy thấy phía nào" + mô tả hình đảo sau khi qua tia; hoặc cắt shot |
| Bị đánh bay về trước như lao người | Tả tư thế lưng trước theo sketch, thêm keyframe ánh sáng bình thường làm tham chiếu |
| Nhào bắt người thành bay thẳng vào ống kính | Góc thấp ba phần tư, cú nhào chéo, chân sau vẫn đạp đất |
| Người lướt qua lộ mặt to | Bỏ sheet người đó, cắt khung ngang eo |
| Nấm lửa chậm theo cả clip | Chỉ người bất động; nền ghi `at full real speed` |
