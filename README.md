# Audio Database Management System (ADMS)

Dự án này triển khai một hệ thống cơ sở dữ liệu âm thanh đơn giản dựa trên các bài tập thiết kế trong chương 8 (Multimedia Databases). Hệ thống hỗ trợ trích xuất đặc trưng nội dung, lập chỉ mục và truy vấn âm thanh tương tự.

## 📌 Tính năng chính

Hệ thống được thiết kế dựa trên 5 yêu cầu cốt lõi:
1.  **Primitive Functions**: Trích xuất các đặc trưng vật lý như MFCC, Spectral Rolloff và Zero Crossing Rate bằng thư viện `Librosa`.
2.  **Data Structure**: Cấu trúc lưu trữ mở rộng kết hợp giữa Metadata (nhãn, tên file) và Feature Vectors (vector đặc trưng).
3.  **AudioSQL**: Mô phỏng ngôn ngữ truy vấn âm thanh cho phép tìm kiếm các đoạn tin có nội dung tương đồng.
4.  **Indexing Scheme**: Sử dụng thuật toán láng giềng gần nhất (Nearest Neighbors) để tối ưu hóa tốc độ tìm kiếm trong không gian đa chiều.
5.  **Implementation**: Demo thực tế với các mẫu âm thanh thực tế (Tiếng máy hút bụi, tiếng dế, tiếng chó sủa).
