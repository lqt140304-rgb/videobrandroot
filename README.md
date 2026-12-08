# Quy trình làm Short 3D kể chuyện twist (dựng trên Roblox Studio)

Video dọc 9:16, khoảng 2–3 phút, kể bằng giọng đọc. Dựng và diễn ngay trong Roblox Studio, quay màn hình, rồi ghép tiếng.

- [Kinh nghiệm và lỗi đã gặp](KINH_NGHIEM.md): đọc trước khi bắt đầu.
- `cong_cu/`: script dùng lại được.

| File | Dùng để |
|---|---|
| `TuTheAI.lua` | Đặt tư thế và đổi mặt cho avatar |
| `ve_mat.py` | Vẽ bộ mặt 2D (PNG), chạy bằng Blender: `blender -b -P ve_mat.py` |
| `nap.lua` | Nạp cả bộ script vào Studio bằng một dòng |
| `doc_giong.py` | Đọc lời bằng vibi (tự đặt khóa của bạn) |
| `retime.py` | Chỉnh độ dài cú theo giọng (ví dụ của một tập, cần sửa đường dẫn và bảng cảnh) |

## Cần có
Roblox Studio (bật MCP nếu muốn AI điều khiển), Claude Code và/hoặc Codex, Python, ffmpeg, `faster-whisper`, tài khoản giọng đọc AI.

## Thứ tự làm một tập
1. Kịch bản dạng bảng cảnh.
2. Bối cảnh và đạo cụ (script Luau).
3. Nhân vật và mặt.
4. Script phát: máy quay + diễn xuất.
5. Xem trong Studio, sửa.
6. **Đọc giọng, chỉnh độ dài cú theo giọng.**
7. Quay màn hình từng đoạn.
8. Ghép, phụ đề, tiếng động, nhạc.

## 1. Kịch bản
- Kiểu "nếu như...": một luật lạ, hạn chót hoặc điều kiện, kết bằng plot twist.
- Mở bằng hậu quả, nói ra luật trong khoảng 8 giây.
- 1 nhân vật chính, 1–2 phụ có vai thật, thêm quần chúng.
- Gài ít nhất 2 manh mối trước đoạn lật; kết không cần có hậu.
- 50–60 cảnh, mỗi câu một cảnh. Chữ cần đọc thì ghi lên biển trong cảnh, không HUD.
- Không nêu tên địa điểm thật. Ý tưởng, twist, lời thoại tự viết, không lấy của kênh khác.

Mỗi cảnh một dòng:

| # | Giây | Góc máy | Hình (hành động, nhân vật, bối cảnh, chữ trong cảnh) | Lời kể / thoại | Tiếng động / nhạc |
|---|---|---|---|---|---|
| 1 | 0–2 | Đặc tả | ... | **VO:** ... | ... |

## 2. Bối cảnh
- AI viết script Luau chỉ dùng part, chia theo lớp: mặt tiền, vỉa hè, mặt đường, hậu cảnh, xe, đạo cụ.
- Script chạy lại được nhiều lần (thay bộ cũ, không nhân đôi). Đặt mỗi bối cảnh cách xa nhau.

## 3. Nhân vật
- Thân avatar AI (`generate_avatar`; lệnh có thể báo hết giờ nhưng avatar vẫn xuất hiện).
- Thay đầu bằng đầu classic, mặt là decal 2D (8 cảm xúc, thêm khẩu hình nói).
- Không dùng đầu động của AI: lông mày vẽ cứng, cảm xúc khó đọc.
- Decal mới tải lên cần `ContentProvider:PreloadAsync` trước khi chụp.
- Nhân vật phụ: clone rồi đổi màu áo, tóc.

## 4. Dàn cảnh
- Mỗi cảnh là một dòng dữ liệu cố định: bối cảnh, mốc đứng, nhân vật, hướng nhìn, tư thế, biểu cảm, đạo cụ, máy quay.
- Tỉ lệ gợi ý: 35% cảnh không người, 45% một người, 15% hai người.
- Tư thế rõ nghĩa, khớp lời đang đọc; máy quay đẩy/lia.
- Duyệt ảnh ghép các cảnh trước khi quay.

## 5. Âm thanh và dựng
- Đọc giọng theo đoạn (`doc_giong.py`), file `loi.txt` mỗi dòng `cảnh|vai|lời`, ví dụ `1,2,3|VO|...`.
- Chỉnh độ dài cú theo giọng (`retime.py`), mỗi đoạn quay có một file tiếng khớp sẵn.
- Quay toàn màn hình độ phân giải cao nhất, cắt viền đen khi ghép.
- Thêm phụ đề, tiếng động, nhạc; render bản cuối bằng phần mềm dựng của bạn.

## 6. Tiết kiệm quota AI
- Một script dựng cả cảnh, không gọi MCP từng bước.
- Chụp màn hình ít.
- Mặt 2D vẽ bằng script chạy trên máy, duyệt bằng một tấm ghép.
- Tắt MCP không dùng; đổi việc thì mở phiên mới.
