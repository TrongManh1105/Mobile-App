# KẾ HOẠCH KIỂM THỬ PHẦN MỀM (SOFTWARE TEST PLAN)
## Dự án: Vocalicious — Voice-Assisted Food Ordering & Recommendation System

| Mã tài liệu | Phiên bản | Chuẩn tham chiếu | Ngày cập nhật | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| **TP-FOOD-001** | **1.0.0** | **ISTQB / Advanced Software Engineering** | 2026-12-08 | **VERIFIED (24/24 PASSED)** |

---

## 1. MỤC TIÊU & PHẠM VI KIỂM THỬ (TEST OBJECTIVES & SCOPE)

Tài liệu này mô tả chiến lược, môi trường, 4 cấp độ kiểm thử chuẩn QA/QC (**Unit Test → Integration Test → System Test → Validation Test**) và tiêu chí nghiệm thu cho toàn bộ hệ thống **Vocalicious**:
- **Trong phạm vi (In-Scope):**
  - Backend FastAPI Async (`backend/app/`): Voice NLU Pipeline, Content-Based Cosine Similarity Recommendation, ETD Calculator, Haversine POI Locator, WhatsApp/SMS Payload Builder, REST API & WebSocket Tracking.
  - Cơ sở dữ liệu & Dữ liệu thực đơn (`food_app.db`, [seed.py](file:///d:/Mobile%20App/backend/app/infrastructure/db/seed.py)): 60 món ăn (7 nhóm), 18 combo, 4 POI, 60 ảnh cục bộ.
  - Mobile Core TypeScript (`mobile/src/`): Voice State Machine, Cart Reducer, Order Tracking Reducer, DeepLink Fallback, Waveform Visualizer.
  - Giao diện Web Mobile-First Responsive ([demo.html](file:///d:/Mobile%20App/backend/app/static/demo.html)) và triển khai Render (`https://mobile-app-wl4i.onrender.com/demo`).
- **Ngoài phạm vi MVP (Out-of-Scope):** Thanh toán cổng ngân hàng trực tuyến, thu âm Whisper STT chạy GPU server (thuộc Future Work).

---

## 2. MÔI TRƯỜNG & CÔNG CỤ KIỂM THỬ (TEST ENVIRONMENT & TOOLS)

| Thành phần | Công cụ / Phiên bản | Mục đích |
| :--- | :--- | :--- |
| **Backend Test Runner** | `pytest 9.2.0` + `pytest-asyncio` + `httpx.AsyncClient` | Chạy Unit Test & API Integration Test bất đồng bộ |
| **Mobile Core Test Runner** | `Node.js` (`node --experimental-strip-types --test`) | Chạy Unit Test TypeScript trực tiếp cho Reducers & Utils |
| **DB & Asset Verification** | Python `sqlite3` + `hashlib (MD5)` + Pillow | Kiểm chứng dữ liệu thực tế trong DB & độ duy nhất của 60 ảnh |
| **Production Environment** | Render Cloud (`https://mobile-app-wl4i.onrender.com`) + Docker | Kiểm thử triển khai & nghiệm thu người dùng cuối |

**Lệnh chạy toàn bộ bộ kiểm thử tự động:**
```powershell
$env:PYTHONPATH="d:\Mobile App\backend"; pytest backend/tests -v; node --experimental-strip-types --test mobile/tests/voiceAndCart.test.js
```

---

## 3. CHIẾN LƯỢC 4 CẤP ĐỘ KIỂM THỬ (4-LEVEL TEST STRATEGY)

### Cấp độ 1: Kiểm thử Đơn vị (Unit Testing) — 20 ca tự động
Kiểm tra độc lập từng hàm, thuật toán cốt lõi và bộ quản lý trạng thái không phụ thuộc mạng ngoài.

| Mã TC | File Kiểm Thử | Mô tả ca kiểm thử | Kết quả |
| :--- | :--- | :--- | :---: |
| **UT-01..06** | [test_voice_pipeline.py](file:///d:/Mobile%20App/backend/tests/test_voice_pipeline.py) | Bóc tách nhiều món + ghi chú khẩu vị, ConfirmOrder, RemoveFromCart, SearchDish, Reprompt khi `confidence < 0.65`, lọc tiền tố/hậu tố khẩu ngữ tiếng Việt | **6/6 PASSED** |
| **UT-07..12** | [test_recommendation_cosine.py](file:///d:/Mobile%20App/backend/tests/test_recommendation_cosine.py) | Gợi ý Cold-start, theo khung giờ bữa ăn, lọc tuyệt đối món chay (`is_vegetarian`), lọc ngân sách (`max_price`), loại trừ món hết hàng (`is_available=False`), gợi ý Combo bổ trợ | **6/6 PASSED** |
| **UT-13..14** | [test_etd_and_poi.py](file:///d:/Mobile%20App/backend/tests/test_etd_and_poi.py) | Tính ETD đơn/nhiều món theo tải bếp; tính khoảng cách Haversine và lọc POI `≤ 1.0 km` khớp quỹ thời gian chờ | **2/2 PASSED** |
| **UT-15** | [test_order_whatsapp.py](file:///d:/Mobile%20App/backend/tests/test_order_whatsapp.py) | Định dạng hóa đơn Markdown Emoji chuẩn UTF-8, tạo URL `https://wa.me/` và `sms:` | **1/1 PASSED** |
| **UT-16..20** | [voiceAndCart.test.js](file:///d:/Mobile%20App/mobile/tests/voiceAndCart.test.js) | Voice State Machine 5 trạng thái, Cart Reducer (thêm/sửa/tính tổng), Order Tracking Reducer, DeepLinkLauncher fallback SMS khi thiếu WhatsApp, WaveformVisualizer 16 thanh | **5/5 PASSED** |

---

### Cấp độ 2: Kiểm thử Tích hợp (Integration Testing) — 4 ca API + Kiểm chứng DB thật
Kiểm tra sự phối hợp giữa tầng API FastAPI, Domain Services, SQLAlchemy ORM và SQLite Database.

| Mã TC | File / Phương thức | Mô tả ca kiểm thử | Kết quả |
| :--- | :--- | :--- | :---: |
| **IT-01** | [test_api_endpoints.py](file:///d:/Mobile%20App/backend/tests/test_api_endpoints.py) | `GET /health` và `GET /` trả về HTTP 200 & trạng thái `online` | **PASSED** |
| **IT-02** | [test_api_endpoints.py](file:///d:/Mobile%20App/backend/tests/test_api_endpoints.py) | `GET /api/v1/dishes/` đọc từ DB + `POST /api/v1/recommendations/dishes` trả về đúng số lượng gợi ý | **PASSED** |
| **IT-03** | [test_api_endpoints.py](file:///d:/Mobile%20App/backend/tests/test_api_endpoints.py) | `GET /api/v1/poi/nearby?available_wait_minutes=25` tích hợp DB POI + thuật toán Haversine | **PASSED** |
| **IT-04** | [test_api_endpoints.py](file:///d:/Mobile%20App/backend/tests/test_api_endpoints.py) | `POST /api/v1/orders/` tạo đơn lưu DB + sinh `whatsapp_url`, sau đó `PATCH /api/v1/orders/{id}/status` chuyển `CREATED → PREPARING` | **PASSED** |
| **IT-05** | Truy vấn SQLite trực tiếp (`food_app.db`) | Xác nhận `60` món (7 nhóm), `18` combo không có khóa ngoại lỗi, `side_03` (*Trứng Chần Nước Béo*, `12.000đ`) hiển thị độc lập (`is_available=1`) | **PASSED** |

---

### Cấp độ 3: Kiểm thử Hệ thống (System Testing)
Kiểm tra toàn trình hệ thống (End-to-End Flow), giao diện Responsive, tài nguyên tĩnh và hiệu năng tải trang.

| Mã TC | Kịch bản kiểm thử | Tiêu chí đạt | Trạng thái |
| :--- | :--- | :--- | :---: |
| **ST-01** | Luồng gọi món giọng nói → NLU → Giỏ hàng → Gợi ý Combo → Tạo đơn → WhatsApp → Theo dõi ETD + POI | Thực hiện trọn vẹn trên [demo.html](file:///d:/Mobile%20App/backend/app/static/demo.html) không lỗi console, chuyển tab tự động | **PASSED** |
| **ST-02** | Kiểm tra toàn vẹn tài nguyên ảnh tĩnh (`backend/app/static/images/`) | `60/60` file tồn tại, **60/60 MD5 khác nhau hoàn toàn (0 trùng lặp)**, dung lượng tối ưu `26.1–83.5 KB` (`640×480` JPEG) | **PASSED** |
| **ST-03** | Lọc danh mục & tìm kiếm trên giao diện Responsive Mobile-First (`max-w-[430px]`) | Đủ 8 nút lọc (`Tất cả`, `Phở`, `Cơm`, `Bún & Mì`, `Bánh Mì`, `Ăn Kèm`, `Giải Khát`, `Tráng Miệng`), hiển thị đúng 60 món | **PASSED** |
| **ST-04** | Cơ chế WebSocket Fallback sang HTTP | Khi WebSocket `/api/v1/voice/stream` quá hạn 2s hoặc lỗi mạng, tự động gọi `POST /api/v1/voice/parse` | **PASSED** |

---

### Cấp độ 4: Kiểm thử Xác nhận / Nghiệm thu (Validation Testing / UAT)
Đối chiếu trực tiếp với 5 User Stories (`US-01`..`US-05`) trong [SPECIFICATION.md](file:///d:/Mobile%20App/SPECIFICATION.md) và yêu cầu thực tế từ người dùng.

| Mã TC | Yêu cầu nghiệm thu (User Story) | Cách xác minh | Trạng thái |
| :--- | :--- | :--- | :---: |
| **VT-01** | **US-01:** Nói câu lệnh tiếng Việt tự nhiên (*"Cho 2 bát phở tái lăn ít cay và 2 quả trứng chần"*) | Khớp đúng món, số lượng, ghi chú; phát âm báo Chime (`440Hz` / `523.25→659.25Hz`) | **PASSED** |
| **VT-02** | **US-02:** Ảnh trực quan khớp 100% tên món & món kèm trong combo (như *Trứng Chần Nước Béo*) có hiển thị riêng kèm giá trên menu | Đã kiểm duyệt trực quan toàn bộ 60/60 ảnh qua bảng đối chiếu; xác nhận `side_03` hiển thị riêng giá `12.000đ` ở tab `Ăn Kèm` và trong khung Combo | **PASSED** |
| **VT-03** | **US-03 & US-04:** Gợi ý Combo hiển thị rõ giá gốc, giá giảm, giá món lẻ và mở được liên kết WhatsApp đúng nội dung UTF-8 | Xác nhận trên API `/recommendations/combos`, `/orders/` và giao diện `demo.html` | **PASSED** |
| **VT-04** | **US-05:** Triển khai thực tế trên Production Render (`https://mobile-app-wl4i.onrender.com/demo`) | Đã push commit `0c85ad3` lên nhánh `main` GitHub, Render tự động build & chạy `seed_database()` khi khởi động | **DEPLOYED** |

---

## 4. TIÊU CHÍ ĐẦU RA (EXIT CRITERIA)
- 100% ca kiểm thử tự động đạt (**24/24 PASSED**: 19 Pytest + 5 Node Mobile Tests).
- 0 lỗi nghiêm trọng (Blocker / Critical), 0 ảnh trùng lặp MD5, 0 tham chiếu combo sai lệch trong CSDL.
- Tài liệu SRS, Test Plan và mã nguồn được đồng bộ nhất quán.
