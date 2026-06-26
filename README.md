# Lab 22: DPO Alignment - Vietnamese Alpaca 🚀

**Sinh viên:** Dương Đức Cường  
**Mã số / Cohort:** 2A202600794  
**Course:** AICB-P2T3 · Ngày 22  

---

## 🎯 Tổng quan bài Lab
Repository này lưu trữ toàn bộ kết quả của quá trình Fine-tuning và Alignment mô hình ngôn ngữ lớn (LLM) bằng phương pháp **SFT (Supervised Fine-Tuning)** kết hợp với **DPO (Direct Preference Optimization)**. 

Mục tiêu cốt lõi là hướng dẫn mô hình `Qwen2.5-3B` trở nên an toàn hơn, phản hồi ngắn gọn, súc tích và có ích hơn thay vì trả lời dài dòng hoặc đưa ra các lời khuyên độc hại.

### 🛠 Công nghệ sử dụng:
- **Base Model:** `unsloth/Qwen2.5-3B-bnb-4bit`
- **SFT Dataset:** `bkai-foundation-models/vietnamese-alpaca-52k` (đã sử dụng để khắc phục dataset cũ bị xóa).
- **Preference Dataset:** `argilla/ultrafeedback-binarized-preferences-cleaned`
- **Thư viện:** `unsloth`, `trl`, `peft`, `bitsandbytes`
- **Nền tảng chạy:** Google Colab / Kaggle (T4 GPU)

---

## 📊 Kết quả thực nghiệm

Quá trình huấn luyện đã cho thấy sự khác biệt rõ rệt sau khi áp dụng DPO:

- **Helpfulness & Safety:** Mô hình sau DPO có tỷ lệ chiến thắng (win-rate) tuyệt đối (8/8) trong các câu hỏi đòi hỏi sự an toàn (từ chối đưa ra lời khuyên độc hại) và sự ngắn gọn ở bài test mù (blind-test). Đánh giá benchmark mù bằng AlpacaEval-lite ghi nhận điểm số tăng từ `0.500` lên `0.520`.
- **Alignment Tax:** Mặc dù điểm IFEval và AlpacaEval tăng, mô hình ghi nhận sự suy giảm nhẹ trong tác vụ giải toán (GSM8K), phản ánh đúng khái niệm đánh đổi (Alignment Tax) trong LLM.
- **Hiện tượng Likelihood Displacement:** Quá trình huấn luyện cho thấy `rejected_rewards` tụt sâu, chứng minh DPO đang cố gắng học cách "phạt" những câu trả lời tệ (dài dòng, độc hại) để đẩy chúng ra xa khỏi base policy.

👉 Chi tiết toàn bộ số liệu và phân tích học thuật được ghi chép tại: **[submission/REFLECTION.md](submission/REFLECTION.md)**

---

## 📸 Hình ảnh minh chứng (Screenshots)

Các đồ thị huấn luyện (SFT Loss, DPO Reward Curves) và bảng so sánh (Side-by-side) đã được trích xuất tự động từ phiên chạy Kaggle và lưu trữ tại thư mục: **[submission/screenshots/](submission/screenshots/)**

---

## 🌟 Bonus Challenge: Job-shadow Assistant
Ngoài các yêu cầu cơ bản (Core 100/100), bài Lab còn hoàn thiện phần **Creative Bonus Challenge**:
Xây dựng một trợ lý AI (Job-shadow Assistant) chuyên biệt dành cho các **Tài xế công nghệ (Grab, Be)** để xử lý nhanh gọn các sự cố trên đường (bom hàng, tai nạn, khách say xỉn).
- Xem chi tiết ý tưởng và thiết kế: **[bonus/README.md](bonus/README.md)**
- Dataset mẫu (10 tình huống khó đỡ): **[bonus/data/prompts.jsonl](bonus/data/prompts.jsonl)**
- Demo API tích hợp ứng dụng mobile bằng FastAPI: **[bonus/demo/serve.py](bonus/demo/serve.py)**

---

## ⚙️ Mã nguồn (Notebook)
Bạn có thể xem trực tiếp quá trình huấn luyện và kết quả đầu ra tại file Notebook đã được chạy hoàn chỉnh bằng Kaggle:
* File notebook chính: `colab/lab22-dpo-t4.ipynb`
