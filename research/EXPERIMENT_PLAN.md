# Kế hoạch thực nghiệm DSP

## Câu hỏi
Ảnh hưởng của các phương pháp tiền xử lý/khử nhiễu đến chất lượng tín hiệu và khả năng nhận dạng tiếng nói tiếng Việt.

## Baselines
- EXP01: không xử lý.
- EXP02: Butterworth high-pass.
- EXP03: Spectral Subtraction.
- EXP04: Spectral Gating.
- EXP05: Wiener filter.
- EXP06: pipeline kết hợp được chọn sau khi phân tích EXP02–EXP05.

## Điều kiện
Sử dụng cùng các file clean, noise và noisy; cùng sample rate; cùng mức SNR; cùng ASR và phiên bản model khi tính WER/CER. Cấu hình thuật toán phải được ghi lại. Chạy lặp lại nếu có yếu tố không xác định.

## Chỉ số
- SNR đầu vào/đầu ra và SNR improvement: yêu cầu cặp tham chiếu sạch đã căn chỉnh.
- PESQ/STOI: chỉ dùng khi thư viện, sampling rate và điều kiện đầu vào đáp ứng đặc tả.
- WER/CER: dùng cùng ASR và quy tắc chuẩn hóa transcript.
- Processing time và RTF: đo trên cùng máy, ghi CPU/GPU và số luồng.

## Báo cáo
Báo cáo trung bình, độ lệch chuẩn, số mẫu, điều kiện nhiễu, lỗi phát sinh và các trường hợp thuật toán làm giảm chất lượng. Không chỉ báo cáo kết quả tốt nhất.
