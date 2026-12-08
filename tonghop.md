# TỔNG HỢP TOÀN BỘ QUY TRÌNH DỰ ÁN & ỨNG DỤNG WEB
## Dự án: Vocalicious — Ứng Dụng Gọi Món Ẩm Thực Việt Nam Bằng Giọng Nói & Gợi Ý AI

| Thông tin | Chi tiết |
| :--- | :--- |
| **Tên đề tài** | Vocalicious — Voice-Assisted Food Ordering & Recommendation System |
| **Cơ sở học thuật** | Kế thừa & cải tiến từ bài báo *VOCALICIOUS - Voice-Assisted Food Ordering Web Application* (IJRASET, 05/2023, DOI: `10.22214/ijraset.2023.52445`) |
| **Công nghệ cốt lõi** | **Backend:** Python 3.12 + FastAPI Async + SQLAlchemy 2.0 + Scikit-learn · **Web UI:** HTML5 + Tailwind CSS + JS (Mobile-First) · **Mobile Core:** TypeScript · **DB:** SQLite / PostgreSQL |
| **Link Production (Live)** | https://mobile-app-wl4i.onrender.com/demo (API Docs: `/docs`) |
| **Kho mã nguồn & Docker** | GitHub: `TrongManh1105/Mobile-App` · Docker Hub: `trongmanhhh/voice-food-app:latest` |
| **Trạng thái nghiệm thu** | **60 món ăn (7 nhóm), 18 combo, 4 POI, 60/60 ảnh MD5 duy nhất, 24/24 bài test tự động PASSED** |

---

## 1. BẢN ĐỒ ĐỐI CHIẾU CHUẨN MÔN *ADVANCED SOFTWARE ENGINEERING*

Toàn bộ dự án được tổ chức khép kín theo đúng RoadMap Kỹ nghệ Phần mềm nâng cao từ khâu Phân tích yêu cầu đến Triển khai:

```mermaid
flowchart LR
    A["1. RE & BA\nUser Story + SRS\n(SPECIFICATION.md)"] --> B["2. Architecture & Docs\nClean Architecture\n(PLAN.md, PRODUCT.md)"]
    B --> C["3. Dev (Web & Mobile)\nPython FastAPI + REST/WS\n+ demo.html + TS Core"]
    C --> D["4. QA/QC (4 Cấp Độ)\nUnit → Integration → System → Validation\n(TEST_PLAN.md: 24/24 PASSED)"]
    D --> E["5. Deploy & Operate\nGitHub → Render Cloud\n& Docker Container"]
```

| Khối kiến thức trên bảng | Tài liệu / Mã nguồn tương ứng trong dự án |
| :--- | :--- |
| **RE (Requirement Engineering) → SRS** | [SPECIFICATION.md](file:///d:/Mobile%20App/SPECIFICATION.md) — Đặc tả `FR-1..FR-5`, công thức toán học, Data Models, API Contracts, phân định MVP vs. Future Work |
| **BA / Agile → User Story** | Mục `1.3` trong [SPECIFICATION.md](file:///d:/Mobile%20App/SPECIFICATION.md) — 5 User Stories chuẩn công thức `As a <actor>, I want to <actions> so that <Constraints>` kèm ràng buộc Giao diện, Màu sắc, Responsive và Quy trình |
| **BA / Agile → Architecture & Docs** | [CONSTITUTION.md](file:///d:/Mobile%20App/CONSTITUTION.md), [PLAN.md](file:///d:/Mobile%20App/PLAN.md), [TASKS.md](file:///d:/Mobile%20App/TASKS.md), [PRODUCT.md](file:///d:/Mobile%20App/PRODUCT.md), [CONVERGENCE.md](file:///d:/Mobile%20App/CONVERGENCE.md), [README.md](file:///d:/Mobile%20App/README.md) |
| **Dev (Web FE/BE, RESTful API, WebSocket, Mobile)** | `backend/app/` (Python FastAPI Async), [demo.html](file:///d:/Mobile%20App/backend/app/static/demo.html), `mobile/src/` (TypeScript Clean Architecture Core) |
| **QA/QC (Test Plan & 4 Cấp Kiểm Thử)** | [TEST_PLAN.md](file:///d:/Mobile%20App/TEST_PLAN.md), `backend/tests/` (19 Pytest), `mobile/tests/voiceAndCart.test.js` (5 Node tests) |

---

## 2. TỔNG HỢP 5 USER STORIES CỐT LÕI (THEO CÔNG THỨC CHUẨN)

| Mã US | Công thức `As a <actor>, I want to <actions> so that <Constraints>` | Ràng buộc Giao diện & Quy trình |
| :--- | :--- | :--- |
| **US-01** | *As a* Thực khách đang bận tay, *I want to* gọi món bằng giọng nói tiếng Việt kèm số lượng và ghi chú khẩu vị *so that* hoàn tất dưới 30 giây, tự lọc từ đệm và hỏi lại nếu độ tin cậy `< 0.65`. | Dark Theme (`Slate-950/Amber-500`), nút mic `≥ 48x48dp`, 16 thanh sóng âm, âm báo Chime (`440Hz` & `523.25→659.25Hz`), WS fallback HTTP. |
| **US-02** | *As a* Thực khách xem thực đơn, *I want to* duyệt 60 món ăn Việt theo 7 danh mục và xem giá bán lẻ từng món kèm (như Trứng chần `12.000đ`) *so that* tự do gọi lẻ với ảnh chụp 100% đúng món và tải nhanh. | Lưới Bento 2 cột Responsive Mobile-First (`max-w-[430px]`), 8 nút lọc danh mục (có `Bánh Mì`), 60/60 ảnh `640×480` (`26–84KB`, 0 trùng MD5). |
| **US-03** | *As a* Thực khách đã chọn món chính, *I want to* nhận gợi ý Combo tiết kiệm kèm giá gốc, giá giảm và tên/giá món kèm bán lẻ *so that* dễ chọn ghép combo giảm `10–15%` hoặc mở xem để gọi lẻ. | Khung gợi ý AI trong Giỏ hàng, link xem chi tiết món lẻ kèm giá, nút `+ Kèm` thêm nhanh vào giỏ. |
| **US-04** | *As a* Thực khách chốt đơn, *I want to* tự động xuất hóa đơn Markdown Emoji và mở sẵn WhatsApp/SMS tới chủ quán *so that* đặt món chính xác với chi phí 0đ SMS Gateway. | Form thông tin bàn/SĐT 1 cột, nút mở `https://wa.me/...` (fallback `sms:` trên Mobile Core) và nút sao chép tin nhắn. |
| **US-05** | *As a* Thực khách đang chờ bếp, *I want to* theo dõi đồng hồ đếm ngược ETD, trạng thái bếp thời gian thực và gợi ý điểm dạo chơi `< 1km` *so that* tận dụng thời gian chờ thoải mái. | Đồng hồ đếm ngược `MM:SS`, thanh tiến trình 6 bước qua WebSocket, thẻ POI kèm khoảng cách mét & nút mở Google Maps. |

---

## 3. KIẾN TRÚC HỆ THỐNG & LÝ DO CHỌN PYTHON FASTAPI

### 3.1. Kiến trúc phân tầng (Clean Architecture)
1. **Tầng Giao diện (Presentation Layer):**
   - Web App Mobile-First Responsive ([demo.html](file:///d:/Mobile%20App/backend/app/static/demo.html)) gồm 4 màn hình chính: **Thực đơn (Menu)**, **Trợ lý Giọng nói (Voice)**, **Giỏ hàng & Combo AI (Cart)**, **Theo dõi đơn & POI (Tracking)**.
   - Tầng lõi Mobile Client (`mobile/src/`): Domain Entities (`dish.ts`, `order.ts`, `poi.ts`), Reducers bất biến (`voiceSlice.ts`, `cartSlice.ts`, `orderTrackingSlice.ts`), `apiClient.ts`, `deepLinkLauncher.ts`, `WaveformVisualizer.ts`.
2. **Tầng API Gateway (`backend/app/api/v1/`):**
   - `GET /api/v1/dishes/` — Truy vấn 60 món ăn & lọc danh mục/tìm kiếm.
   - `WS /api/v1/voice/stream` & `POST /api/v1/voice/parse` — Phân tích giọng nói NLU.
   - `POST /api/v1/recommendations/dishes` & `GET /api/v1/recommendations/combos` — Gợi ý AI.
   - `GET /api/v1/poi/nearby` — Gợi ý điểm tham quan lân cận.
   - `POST /api/v1/orders/`, `PATCH /api/v1/orders/{id}/status`, `WS /api/v1/tracking/ws/{id}` — Đặt đơn & theo dõi thời gian thực.
3. **Tầng Nghiệp vụ Lõi (`backend/app/domain/services/`):**
   - [voice_pipeline.py](file:///d:/Mobile%20App/backend/app/domain/services/voice_pipeline.py): NLU tiếng Việt (4 Intent, lọc tiền tố/hậu tố, bóc tách số lượng, lượng từ `bát/tô/quả/cuốn/ly...` và ghi chú khẩu vị).
   - [recommendation_engine.py](file:///d:/Mobile%20App/backend/app/domain/services/recommendation_engine.py): Content-Based Filtering dùng **Cosine Similarity** trên vector đặc trưng 8 chiều.
   - [etd_calculator.py](file:///d:/Mobile%20App/backend/app/domain/services/etd_calculator.py): Dự báo thời gian hoàn thành theo tải bếp động.
   - [poi_locator.py](file:///d:/Mobile%20App/backend/app/domain/services/poi_locator.py): Công thức **Haversine** lọc điểm tham quan `≤ 1.0 km` khớp quỹ thời gian chờ.
   - [whatsapp_builder.py](file:///d:/Mobile%20App/backend/app/domain/services/whatsapp_builder.py): Định dạng hóa đơn Markdown Emoji chuẩn UTF-8 & Deep Link `wa.me` / `sms`.
4. **Tầng Dữ liệu (`backend/app/infrastructure/db/`):**
   - SQLAlchemy 2.0 Async ORM + SQLite (`food_app.db`, sẵn sàng chuyển PostgreSQL).
   - [seed.py](file:///d:/Mobile%20App/backend/app/infrastructure/db/seed.py): Tự động kiểm tra chữ ký dữ liệu và nạp **60 món ăn** (`Pho`: 11, `Com`: 9, `Bun`: 10, `BanhMi`: 5, `DoAnKem`: 8, `DoUong`: 13, `TrangMieng`: 4), **18 combo** và **4 POI**.

### 3.2. Lý do chọn Python FastAPI (so với ASP.NET / Java Spring)
- Đóng vai trò tương đương ASP.NET Core / Spring Boot (xây dựng RESTful API + WebSocket bất đồng bộ chuẩn công nghiệp, có sẵn Swagger UI `/docs`).
- **Lợi thế vượt trội cho đề tài AI:** Chạy trực tiếp `scikit-learn` (Cosine Similarity) và bộ phân tích ngôn ngữ tự nhiên tiếng Việt ngay trong cùng một Backend, không phải tách microservice phức tạp.

---

## 4. QUY TRÌNH HOẠT ĐỘNG END-TO-END CỦA ỨNG DỤNG WEB (TỪ ĐẦU TỚI CUỐI)

```mermaid
sequenceDiagram
    actor User as Thực khách
    participant UI as Web App (demo.html)
    participant API as FastAPI Backend
    participant AI as Domain AI (NLU / Cosine / ETD / Haversine)
    participant DB as SQLite (food_app.db)
    participant WA as WhatsApp / Google Maps

    Note over API,DB: Bước 0: Khởi động Server (lifespan)
    API->>DB: init_db() & seed_database() (60 món, 18 combo, 4 POI)

    Note over User,UI: Bước 1: Mở Web & Tải Thực Đơn
    User->>UI: Truy cập /demo
    UI->>API: GET /api/v1/dishes/
    API->>DB: SELECT * FROM dishes
    DB-->>UI: 60 món ăn + 60 ảnh cục bộ (26-84KB)

    Note over User,AI: Bước 2: Gọi Món Bằng Giọng Nói (hoặc Chạm Tay)
    User->>UI: Chạm Micro & nói "Cho 2 bát phở tái lăn ít cay và 2 quả trứng chần"
    UI->>UI: Phát Chime 440Hz + Web Speech API (vi-VN)
    UI->>API: WS /api/v1/voice/stream (fallback POST /api/v1/voice/parse)
    API->>AI: VoiceNLUPipeline.parse_transcript()
    AI-->>UI: Intent=AddToCart, items=[Phở Tái Lăn x2 (ít cay), Trứng Chần x2]
    UI->>UI: Phát Chime 523.25→659.25Hz + Thêm vào Giỏ hàng

    Note over UI,AI: Bước 3: Gợi Ý Combo AI & Xem Giá Món Lẻ
    UI->>API: GET /api/v1/recommendations/combos?cart_dish_ids=pho_01
    API->>AI: Đối chiếu 18 combo & Cosine Similarity
    AI-->>UI: Trả về Combo (giá gốc, giá giảm 10-15%, món lẻ kèm giá)

    Note over User,WA: Bước 4: Xác Nhận Đơn Hàng & Gửi WhatsApp
    User->>UI: Nhập bàn/SĐT & bấm "Xác nhận đặt đơn"
    UI->>API: POST /api/v1/orders/
    API->>AI: Tính ETD theo tải bếp + Tạo hóa đơn Markdown & wa.me URL
    API->>DB: INSERT orders & order_items (status = CREATED)
    DB-->>UI: Trả về order_id, ETD, whatsapp_url
    User->>WA: Bấm "Mở WhatsApp" gửi hóa đơn tới quán

    Note over UI,WA: Bước 5: Đếm Ngược ETD, Gợi Ý POI & Tracking Real-time
    UI->>API: GET /api/v1/poi/nearby?available_wait_minutes=ETD
    API->>AI: Lọc Haversine ≤ 1km khớp thời gian chờ
    AI-->>UI: 4 địa điểm dạo chơi (Vườn hoa Lý Thái Tổ, Hồ Hoàn Kiếm...)
    UI->>API: WS /api/v1/tracking/ws/{order_id}
    API-->>UI: Đẩy sự kiện trạng thái (CREATED → PREPARING → READY → COMPLETED)
    User->>WA: Bấm "Chỉ đường" mở Google Maps dạo chơi lúc chờ món
```

---

## 5. QUY TRÌNH CHUẨN HÓA DỮ LIỆU & HÌNH ẢNH (ĐÃ THỰC HIỆN)
1. **Rà soát hiện trạng:** Phát hiện 6 nhóm ảnh bị trùng MD5, nhiều ảnh sai món (Trứng chần hiện cà phê trứng, Red Bull hiện túi vải, Chè bưởi hiện cơm gà...) và thiếu tab lọc `Bánh Mì`.
2. **Mở rộng thực đơn:** Nâng cấp từ `35 → 60 món` (phủ đủ các biến thể Phở, Cơm, Bún/Mì/Hủ tiếu, Bánh mì, Đồ ăn kèm, Đồ uống, Tráng miệng) và `10 → 18 combo`.
3. **Chuẩn hóa trực quan 100% ảnh:** Kết hợp ảnh món Việt tạo mới + ảnh chụp thực tế Wikimedia Commons, nén đồng bộ `640×480` JPEG (`26.1–83.5 KB`), kiểm tra **60/60 MD5 khác nhau hoàn toàn** và duyệt trực quan toàn bộ 60 ảnh.
4. **Đảm bảo minh bạch giá món kèm:** Mọi món kèm trong combo (như *Trứng Chần Nước Béo — `12.000đ`*) đều hiển thị độc lập trên menu và có dòng xem giá món lẻ ngay trong khung gợi ý Combo.

---

## 6. KẾT QUẢ KIỂM THỬ & TRIỂN KHAI PRODUCTION

### 6.1. Kết quả kiểm thử 4 cấp độ (Chi tiết tại [TEST_PLAN.md](file:///d:/Mobile%20App/TEST_PLAN.md))
- **Unit Test + Integration Test (Tự động):** **24/24 PASSED** (`19` Pytest backend + `5` Node.js Mobile Core).
- **Kiểm chứng tầng DB thật (`food_app.db`):** Đủ `60` món (7 nhóm), `18` combo hợp lệ, `0` lỗi khóa ngoại, `60/60` file ảnh tồn tại & duy nhất MD5.
- **System & Validation Test:** Đã đối chiếu đủ 5 User Stories (`US-01..US-05`) và rà soát giao diện Mobile-First.

### 6.2. Triển khai (Deployment)
- **GitHub → Render Cloud:** Cấu hình qua [render.yaml](file:///d:/Mobile%20App/render.yaml). Mỗi khi push lên nhánh `main` (commit mới nhất `0c85ad3`), Render tự động build và chạy `seed_database()` khi khởi động.
- **Docker Container:** Hỗ trợ chạy cục bộ hoặc cloud qua [Dockerfile](file:///d:/Mobile%20App/Dockerfile) & [docker-compose.yml](file:///d:/Mobile%20App/docker-compose.yml).

### 6.3. Kịch bản Demo 2 phút khi trình bày trước giảng viên
1. **Mở Swagger API (`/docs`):** Giới thiệu kiến trúc FastAPI RESTful + WebSocket & các endpoint nghiệp vụ.
2. **Mở Web Demo (`/demo`):** Cho thầy xem 60 món ăn đủ 7 danh mục (nhấn tab `Bánh Mì`, tab `Ăn Kèm` chỉ vào `Trứng Chần Nước Béo 12.000đ` và ảnh thật khớp món).
3. **Demo Giọng nói:** Bấm Micro (nghe chime `440Hz`) và nói *"Cho 2 bát phở tái lăn ít cay và 1 trà đá"* → tự động thêm vào giỏ hàng kèm ghi chú `ít cay` (nghe chime `523.25→659.25Hz`).
4. **Demo Combo AI & WhatsApp:** Xem khung gợi ý Combo AI (giá gốc, giá giảm, giá món lẻ) → bấm Xác nhận đơn → hiện mã đơn, đồng hồ đếm ngược ETD, danh sách điểm tham quan lân cận (`< 1km`) và nút mở WhatsApp.
5. **Chạy lệnh kiểm thử 24/24 PASSED:**
   ```powershell
   $env:PYTHONPATH="d:\Mobile App\backend"; pytest backend/tests -v; node --experimental-strip-types --test mobile/tests/voiceAndCart.test.js
   ```
