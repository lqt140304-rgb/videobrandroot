# Quy trình làm Short 3D (dựng trên Roblox Studio)

## 1. Kịch bản
- Kiểu "nếu như...", có hạn chót hoặc điều kiện, kết bằng plot twist.
- Kể bằng giọng đọc, mỗi câu một cảnh khoảng 2 giây, 50–60 cảnh, dài khoảng 2 phút.
- 1 nhân vật chính, 1–2 phụ có vai thật. Không nêu tên địa điểm thật, không HUD.
- Ý tưởng, twist, lời thoại tự viết, không lấy của kênh khác.

## 2. Bối cảnh
- Codex viết script Luau dựng môi trường, chia theo lớp: mặt tiền, vỉa hè, mặt đường, hậu cảnh, xe, đạo cụ.
- Chạy mỗi script một lần, có tên mốc đứng cho nhân vật.

## 3. Nhân vật
- Thân avatar AI (`generate_avatar`; lệnh có thể báo hết giờ nhưng avatar vẫn xuất hiện).
- Thay đầu bằng đầu classic, mặt là decal 2D (8 cảm xúc, thêm khẩu hình nói).
- Không dùng đầu động của AI: lông mày vẽ cứng, cảm xúc khó đọc.
- Decal mới tải lên cần `ContentProvider:PreloadAsync` trước khi chụp.

## 4. Dàn cảnh
- Mỗi cảnh là một dòng dữ liệu cố định: bối cảnh, mốc đứng, nhân vật, hướng nhìn, tư thế, biểu cảm, đạo cụ, máy quay.
- Script chỉ đọc bảng, không tự diễn thêm.
- Tỉ lệ gợi ý: 35% cảnh không người, 45% một người, 15% hai người.
- Tư thế rõ nghĩa, khớp lời đang đọc; máy quay đẩy/lia; chỉ diễn đầy đủ ở 2–3 cảnh then chốt.
- Duyệt ảnh ghép toàn bộ cảnh trước khi render.

## 5. Âm thanh và dựng
- Giọng đọc AI, phụ đề bật từng chữ (WhisperX).
- Bản cuối render tay.

## 6. Tiết kiệm quota AI
- Một script dựng cả cảnh, không gọi MCP từng bước.
- Chụp màn hình ít, tốt nhất một lần ở cuối.
- Mặt 2D vẽ bằng script chạy trên máy, duyệt bằng một tấm ghép.
- Tắt MCP không dùng; đổi việc thì mở phiên mới.
