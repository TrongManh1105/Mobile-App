# Bộ nghiên cứu DSP cho Mobile-App / Vocalicious

## Mục tiêu
Bộ mã này bổ sung một nhánh nghiên cứu xử lý tín hiệu số độc lập, không thay thế NLU hoặc các API nghiệp vụ hiện tại.

## Phạm vi hiện đã triển khai
- Đọc/ghi WAV PCM và chuẩn hóa kiểu dữ liệu.
- Chuyển mono, resampling, chuẩn hóa peak, loại DC.
- Butterworth high-pass.
- Spectral Subtraction, Spectral Gating, Wiener filter (ước lượng từ đoạn nhiễu riêng).
- Waveform features, STFT/Spectrogram, Mel filterbank, Mel spectrogram, MFCC.
- SNR hỗn hợp, SNR improvement, WER, CER, RTF.
- Script tạo dữ liệu tổng hợp và chạy demo.
- Unit tests.

## Cài đặt
Tại thư mục gốc repository:

```bash
python -m venv .venv
# Windows CMD:
.venv\Scripts\activate
# PowerShell:
# .venv\Scripts\Activate.ps1

pip install -r backend/requirements.txt
pip install -r research/requirements-research.txt
```

## Chạy kiểm thử
Từ thư mục gốc:

```bash
# Windows PowerShell/CMD
$env:PYTHONPATH="backend"
pytest backend/tests/test_audio_dsp.py -v
```

CMD:
```bat
set PYTHONPATH=backend
pytest backend\tests\test_audio_dsp.py -v
```

## Chạy demo
```bash
python -m research.scripts.make_demo_data
python -m research.scripts.run_demo
```

Kết quả nằm trong `research/results/demo/`.

## Dùng dữ liệu thật
- WAV mono, ưu tiên 16 kHz, PCM 16-bit.
- Mỗi bản ghi phải có transcript đã được kiểm tra thủ công.
- Thu thập riêng đoạn nhiễu nền nếu dùng các thuật toán yêu cầu noise profile.
- Lưu metadata, speaker ID, điều kiện thu âm và phép chia train/validation/test.
- Chia theo người nói để tránh rò rỉ dữ liệu.
- Không dùng demo tổng hợp làm dữ liệu nghiên cứu.

## Lưu ý phương pháp
- `snr_db(reference, estimate)` đo SNR của estimate so với reference khi sai số được xem là nhiễu.
- `mixture_snr_db(clean, noise)` dùng cặp clean/noise đã căn chỉnh thời gian.
- `snr_improvement` yêu cầu clean, noisy, enhanced cùng độ dài và đã căn chỉnh.
- WER/CER trong module là phép đo edit-distance cơ bản; cần chuẩn hóa quy tắc viết hoa, dấu câu, khoảng trắng và tokenization tiếng Việt trước khi so sánh.
- PESQ/STOI chưa được tích hợp vào core mặc định; cần cài và kiểm tra tính tương thích riêng.
- Đây là baseline nghiên cứu, không bảo đảm mọi thuật toán cải thiện chất lượng trong mọi điều kiện.

## Kế hoạch tích hợp
Giai đoạn tiếp theo mới nối audio engine vào endpoint/WebSocket hiện tại. Trước khi tích hợp, cần xác minh chính xác framing PCM, sample rate, endian, số kênh và cơ chế backpressure ở client.
