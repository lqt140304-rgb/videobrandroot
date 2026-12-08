# Kinh nghiệm rút ra khi làm tập đầu (56 cảnh)

## Máy quay
- Máy trôi/lia nhẹ (xoay khoảng 10°, rung tay rất nhỏ). Cắt cứng đứng yên nhìn rất chết.
- Chỉ lướt máy giữa hai cú khi nhân vật vẫn đứng nguyên chỗ, nếu không họ biến mất/hiện ra trước mắt.
- Khung đầu giữ 3 giây phải đặt sẵn đúng máy, nếu không thấy góc mặc định nhìn xuống đất.
- Nhân vật chiếm nửa khung trở lên; đổi góc thấp, cao, qua vai, nghiêng nhẹ.
- Chừa 1/3 dưới cho phụ đề.

## Nhân vật và diễn xuất
- **Không quay riêng bàn tay** (tay rời, hay ẩn thân chỉ chừa cẳng tay): nhìn như tay cụt. Cầm đồ thì quay cận vừa, thấy đầu, thân, tay, đưa đồ về phía máy.
- Cận đồ vật (biển, đồng hồ) thì không cần tay.
- Mỗi nhịp: lấy đà, chuyển mượt có nảy nhẹ, đổi trọng tâm, đầu đi trước thân, chớp mắt, tay không đứng yên.
- Mặt "bình thường" trông như đang cười: dùng "buồn" nếu không định cười.
- Cúi đầu quá 25° thì tóc che mắt; nên quay mặt về máy.
- Đừng sửa thẳng bảng tư thế dùng chung (thở cộng dồn làm người vặn xoắn): clone trước.
- Mặt sàn bối cảnh cao y=1 thì sàn đứng phải là 1, không chân bị lún.

## Ánh sáng và màu
- Không DepthOfField, không sương, bloom và exposure thấp: người xem kêu mờ và chói.
- Giữ màu tự nhiên. Tô lại rực rỡ theo kênh khác thì bị chê "kỳ". Học cách dựng khung, đừng chép bảng màu.
- Quanh bối cảnh phải có nhà bao, không để khoảng trống đen.
- Chỉnh ánh sáng riêng cho một đoạn thì làm trong script phát, đừng sửa `Lighting` chung làm hỏng đoạn đã duyệt.

## Script phát
- Chia cảnh thành vài đoạn, mỗi đoạn một LocalScript, chỉ bật một cái.
- Thêm thuộc tính `workspace.Xem = "tên cảnh"` để đóng băng một cảnh và chụp duyệt.
- Reset đầu mỗi cú phải trả lại cả CFrame của part lẫn WorldPivot của Model.
- Kiểm cú pháp mọi script bằng `loadstring` trước khi chạy (thiếu một ngoặc là đứng hình).
- Dán xong nhớ **lưu place**.

## Giọng đọc và khớp thời lượng
- **Đọc giọng trước khi quay.** Kịch bản dự tính 118 giây, giọng thật ra 150 giây, sau khi chỉnh cú là 161 giây.
- Đọc lời kể theo đoạn, không đọc từng câu (bị rời rạc).
- Lấy mốc từng từ bằng faster-whisper rồi đặt độ dài mỗi cú = max(độ dài cũ, giọng + 0,15 s): `cong_cu/retime.py`.
- Giá vibi thực tế khoảng 1,5 credit/ký tự với giọng ElevenLabs v4, không phải 1. Đặt trần ký tự trong script.
- Muốn giọng người già mà không tốn thêm: hạ cao độ và run nhẹ bằng ffmpeg:
  `rubberband=pitch=0.84:tempo=1.1:formant=shifted,vibrato=f=5.5:d=0.08,highpass=f=90,lowpass=f=7000`
- Tắt tiếng mà xem thì khó hiểu: cần phụ đề 2–3 chữ, từ khóa tô màu.

## Làm việc với AI
- Chia việc theo **file**: mỗi AI chỉ được ghi file của mình, nếu không chúng ghi đè nhau.
- AI báo "xong" chưa chắc đúng: tự chạy, tự chụp. Nhiều lỗi (chữ bị cắt, người lọt khỏi khung) chỉ thấy khi nhìn ảnh.
- Trên Windows, dừng tác vụ Codex đang chạy nền có thể không tắt tiến trình: kiểm lại và tắt cả cây tiến trình.
- Vùng cách ly của Codex có thể không chạy được Python/mạng: phần đó chạy ngoài.
- MCP của Roblox Studio không tải được từ localhost: nạp bằng một dòng trong Command Bar (`cong_cu/nap.lua`).
- Ít gọi MCP, ít chụp màn hình: tốn quota nhất.
