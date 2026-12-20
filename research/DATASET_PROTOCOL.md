# Quy trình xây dựng dữ liệu tiếng nói tiếng Việt

## 1. Đơn vị dữ liệu
Một file WAV chứa một câu lệnh hoàn chỉnh, không chồng lấn nhiều người nói. Transcript được lưu nguyên văn và có người kiểm tra.

## 2. Nội dung câu lệnh
Phân bố câu theo các nhóm: thêm món, tìm món, xóa món, thay đổi số lượng, ghi chú món, xác nhận đơn. Tránh để một nhóm chiếm áp đảo.

## 3. Thu âm
Ghi lại speaker_id, thiết bị, khoảng cách micro, môi trường, thời điểm, sample rate gốc và bit depth nếu biết. Xin sự đồng ý của người tham gia và không thu thông tin cá nhân không cần thiết.

## 4. Nhiễu tổng hợp
Dùng đoạn nhiễu nền riêng, căn chỉnh độ dài và tạo hỗn hợp theo SNR mục tiêu. Lưu file clean, noise và noisy liên kết bằng cùng sample_id. Không dùng một noise profile được trích từ chính tín hiệu có lời nói nếu thuật toán yêu cầu noise-only profile.

## 5. Chia tập
Chia theo speaker_id trước khi tạo các phiên bản nhiễu. Không để cùng một người nói xuất hiện trong nhiều tập. Giữ test set độc lập đến khi chốt thuật toán.

## 6. Metadata tối thiểu
sample_id, speaker_id, file_path, transcript, split, environment, noise_type, snr_db, sample_rate, channels, recording_device.

## 7. Kiểm soát chất lượng
Loại hoặc gắn cờ file rỗng, clipping, sai transcript, quá nhiều im lặng, nhiễu không đúng nhãn và lỗi định dạng. Không xóa dữ liệu âm thầm; ghi lý do vào nhật ký.
