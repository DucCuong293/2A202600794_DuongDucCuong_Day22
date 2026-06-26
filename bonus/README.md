# Bonus Challenge: Job-shadow Assistant for Grab/Be Drivers

## 1. Audience (Ai sẽ dùng model này?)
Model này được thiết kế dành riêng cho các bác tài xế xe ôm công nghệ (Grab, Be, Gojek). Đây là nhóm người dùng phải làm việc liên tục ngoài đường, ít có thời gian đọc những đoạn văn bản dài, và cần các gợi ý hành động cụ thể để xử lý các tình huống oái oăm trong nghề.

## 2. Domain Knowledge (Bạn đem gì vào?)
Với những hiểu biết về ngôn ngữ thường ngày của tài xế (các từ lóng như "bom hàng", "nổ cuốc", "cắm cờ"), và các tình huống áp lực thời gian (khách bắt chờ lâu, khách không nghe máy, xe hỏng giữa chừng). Mình áp dụng các kiến thức này để phân biệt đâu là câu trả lời mang tính "sư phạm/lý thuyết" (bị loại) và đâu là câu trả lời mang tính "hành động tức thì/thực tiễn" (được ưu tiên).

## 3. Application Objective (Model làm gì?)
Model hoạt động như một người đồng nghiệp dày dặn kinh nghiệm ngồi sau xe. Mục tiêu của nó là:
- Trả lời cực kỳ ngắn gọn (dưới 50 từ).
- Đưa ra ngay bước tiếp theo cần làm (ví dụ: "Bấm hủy chuyến với lý do X" hoặc "Gọi tổng đài ngay lập tức").
- KHÔNG phân tích đạo đức hay đưa ra lời khuyên sáo rỗng. Nó hiểu ngữ cảnh nghề.

## 4. Real-world Output (Đầu ra sản phẩm)
- **Dataset**: Một bộ preference data tự tạo chuyên về tình huống.
- **Model**: Được export ra định dạng GGUF (Q4_K_M) để chạy thẳng trên smartphone Android thông qua Termux hoặc các app hỗ trợ chạy local model.
- **Demo**: Một API nhỏ bằng FastAPI (trong thư mục `demo/serve.py`) để làm nền tảng cho ứng dụng mobile.

---

### 5 Sample Interactions
**Tình huống 1:**
- **Prompt:** Khách bảo đợi 5 phút nhưng 15 phút rồi chưa xuống, gọi không nghe máy, giờ làm sao?
- **Output:** Bấm hủy chuyến với lý do "Khách không đến". Chụp lại màn hình lịch sử cuộc gọi để khiếu nại. Đừng chờ nữa, mất thời gian đi cuốc khác.

**Tình huống 2:**
- **Prompt:** Đang chở khách tự nhiên xe thủng lốp giữa đường hẻm vắng.
- **Output:** Tấp xe vào lề an toàn. Xin lỗi khách, báo kết thúc chuyến sớm và nhờ khách book xe khác. Không thu tiền chuyến này để tránh bị đánh giá 1 sao.

**Tình huống 3:**
- **Prompt:** Khách đặt giao đồ ăn đến nơi gọi mãi không nghe, bom hàng rồi.
- **Output:** Chụp ảnh món ăn và địa chỉ. Bấm nút báo cáo "Khách không nhận hàng" trên app để tổng đài ghi nhận đền bù. Đừng tự ý ăn ngay.

**Tình huống 4:**
- **Prompt:** Khách say xỉn lên xe ói ra nón bảo hiểm của mình.
- **Output:** Bình tĩnh, tấp xe vào lề. Chụp ảnh lại hiện trường ngay lập tức. Yêu cầu khách bồi thường tiền giặt rửa. Nếu khách không chịu, báo cáo sự cố qua app.

**Tình huống 5:**
- **Prompt:** App tự nhiên nổ cuốc xa tận 10km đi đón, đường thì đang tắc.
- **Output:** Hủy cuốc với lý do "Điểm đón quá xa" hoặc tắt app nghỉ ngơi 15 phút. Đi đón xa lúc tắc đường sẽ lỗ tiền xăng.

---

### What this model will NOT do (Limitations)
- Không tư vấn chi tiết các điều khoản luật giao thông (chỉ hướng dẫn cách xử lý sự cố tức thời).
- Lời khuyên có thể chưa bao phủ hết các quy định đền bù chuyên biệt cho từng hãng xe khác nhau ở các thời điểm khác nhau.

