import asyncio
from sqlalchemy import select, delete
from app.core.database import AsyncSessionLocal, init_db, engine
from app.infrastructure.db.models import Dish, Combo, NearbyPOI, User

SAMPLE_DISHES = [
    # --- PHỞ (PHO NOODLES - 11 món) ---
    {
        "id": "pho_01",
        "name": "Phở Bò Tái Lăn Hà Nội",
        "category": "Pho",
        "price": 65000,
        "prep_time_minutes": 8,
        "flavor_tags": ["dam_da", "thom_toi", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.85, 0.1, 0.9, 0.65],
        "image_url": "/static/images/pho_01.jpg"
    },
    {
        "id": "pho_02",
        "name": "Phở Bò Sốt Vang Ngũ Vị",
        "category": "Pho",
        "price": 75000,
        "prep_time_minutes": 10,
        "flavor_tags": ["dam_da", "beo_ngay", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.9, 0.2, 0.9, 0.75],
        "image_url": "/static/images/pho_02.jpg"
    },
    {
        "id": "pho_03",
        "name": "Phở Gà Ta Thảo Mộc",
        "category": "Pho",
        "price": 60000,
        "prep_time_minutes": 8,
        "flavor_tags": ["thanh", "nong", "thom"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.6, 0.0, 0.9, 0.60],
        "image_url": "/static/images/pho_03.jpg"
    },
    {
        "id": "pho_04",
        "name": "Phở Chay Nấm Hương Hạt Sen",
        "category": "Pho",
        "price": 50000,
        "prep_time_minutes": 7,
        "flavor_tags": ["thanh", "nong", "ngot_diu"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.4, 0.0, 0.8, 0.50],
        "image_url": "/static/images/pho_04.jpg"
    },
    {
        "id": "pho_05",
        "name": "Phở Bò Tái Nạm Truyền Thống",
        "category": "Pho",
        "price": 65000,
        "prep_time_minutes": 8,
        "flavor_tags": ["dam_da", "thom_thao_qua", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.85, 0.1, 0.9, 0.65],
        "image_url": "/static/images/pho_05.jpg"
    },
    {
        "id": "pho_06",
        "name": "Phở Bò Chín Nạm Gầu Giòn",
        "category": "Pho",
        "price": 65000,
        "prep_time_minutes": 8,
        "flavor_tags": ["dam_da", "beo_ngay", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.8, 0.1, 0.9, 0.65],
        "image_url": "/static/images/pho_06.jpg"
    },
    {
        "id": "pho_07",
        "name": "Phở Bò Tái Chín",
        "category": "Pho",
        "price": 65000,
        "prep_time_minutes": 8,
        "flavor_tags": ["dam_da", "ngot_xuong", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.82, 0.1, 0.9, 0.65],
        "image_url": "/static/images/pho_07.jpg"
    },
    {
        "id": "pho_08",
        "name": "Phở Bò Bắp Gầu",
        "category": "Pho",
        "price": 70000,
        "prep_time_minutes": 9,
        "flavor_tags": ["gion_bap", "beo_ngay", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.88, 0.1, 0.9, 0.70],
        "image_url": "/static/images/pho_08.jpg"
    },
    {
        "id": "pho_09",
        "name": "Phở Bò Gân Chín",
        "category": "Pho",
        "price": 68000,
        "prep_time_minutes": 9,
        "flavor_tags": ["gion_gan", "dam_da", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [1.0, 0.0, 0.0, 0.0, 0.84, 0.15, 0.9, 0.68],
        "image_url": "/static/images/pho_09.jpg"
    },
    {
        "id": "pho_10",
        "name": "Phở Bò Trộn Chua Ngọt",
        "category": "Pho",
        "price": 65000,
        "prep_time_minutes": 8,
        "flavor_tags": ["chua_ngot", "thom_lac", "dam_da"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.9, 0.0, 0.3, 0.0, 0.78, 0.25, 0.5, 0.65],
        "image_url": "/static/images/pho_10.jpg"
    },
    {
        "id": "pho_11",
        "name": "Phở Cuốn Bò Xào Hà Nội",
        "category": "Pho",
        "price": 55000,
        "prep_time_minutes": 7,
        "flavor_tags": ["thanh_mat", "chua_ngot", "thom_rau"],
        "meal_types": ["lunch", "afternoon_snack", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.8, 0.0, 0.2, 0.0, 0.65, 0.15, 0.4, 0.55],
        "image_url": "/static/images/pho_11.jpg"
    },

    # --- CƠM (RICE DISHES - 9 món) ---
    {
        "id": "com_01",
        "name": "Cơm Tấm Sườn Bì Chả Đặc Biệt",
        "category": "Com",
        "price": 68000,
        "prep_time_minutes": 10,
        "flavor_tags": ["dam_da", "beo_ngay", "chua_ngot"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.85, 0.3, 0.7, 0.68],
        "image_url": "/static/images/com_01.jpg"
    },
    {
        "id": "com_02",
        "name": "Cơm Gà Xối Mỡ Giòn Da",
        "category": "Com",
        "price": 65000,
        "prep_time_minutes": 12,
        "flavor_tags": ["gion", "beo_ngay", "dam_da"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.8, 0.4, 0.7, 0.65],
        "image_url": "/static/images/com_02.jpg"
    },
    {
        "id": "com_03",
        "name": "Cơm Gà Hải Nam Luộc Da Vàng",
        "category": "Com",
        "price": 60000,
        "prep_time_minutes": 10,
        "flavor_tags": ["thanh", "thom_gung", "dam_da"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.7, 0.1, 0.7, 0.60],
        "image_url": "/static/images/com_03.jpg"
    },
    {
        "id": "com_04",
        "name": "Cơm Rang Dưa Bò Phố Cổ",
        "category": "Com",
        "price": 55000,
        "prep_time_minutes": 9,
        "flavor_tags": ["chua_nhe", "dam_da", "nong"],
        "meal_types": ["lunch", "dinner", "late_night"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.75, 0.2, 0.8, 0.55],
        "image_url": "/static/images/com_04.jpg"
    },
    {
        "id": "com_05",
        "name": "Cơm Niêu Chay Đậu Hũ Sốt Nấm",
        "category": "Com",
        "price": 48000,
        "prep_time_minutes": 10,
        "flavor_tags": ["thanh", "chua_ngot", "nong"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.5, 0.1, 0.7, 0.48],
        "image_url": "/static/images/com_05.jpg"
    },
    {
        "id": "com_06",
        "name": "Cơm Sườn Nướng Mật Ong",
        "category": "Com",
        "price": 60000,
        "prep_time_minutes": 10,
        "flavor_tags": ["thom_khoi", "ngot_man", "dam_da"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.82, 0.2, 0.7, 0.60],
        "image_url": "/static/images/com_06.jpg"
    },
    {
        "id": "com_07",
        "name": "Cơm Cá Kho Tộ Miền Tây",
        "category": "Com",
        "price": 65000,
        "prep_time_minutes": 11,
        "flavor_tags": ["dam_da", "thom_tieu", "nong"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.88, 0.35, 0.8, 0.65],
        "image_url": "/static/images/com_07.jpg"
    },
    {
        "id": "com_08",
        "name": "Cơm Bò Lúc Lắc Khoai Tây",
        "category": "Com",
        "price": 72000,
        "prep_time_minutes": 11,
        "flavor_tags": ["mem_ngot", "dam_da", "nong"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.85, 0.25, 0.75, 0.72],
        "image_url": "/static/images/com_08.jpg"
    },
    {
        "id": "com_09",
        "name": "Cơm Rang Hải Sản Trứng Vàng",
        "category": "Com",
        "price": 62000,
        "prep_time_minutes": 10,
        "flavor_tags": ["thom_trung", "hai_san", "nong"],
        "meal_types": ["lunch", "dinner", "late_night"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.0, 1.0, 0.0, 0.0, 0.78, 0.15, 0.8, 0.62],
        "image_url": "/static/images/com_09.jpg"
    },

    # --- BÚN / MÌ / HỦ TIẾU (BUN & NOODLES - 10 món) ---
    {
        "id": "bun_01",
        "name": "Bún Bò Huế Cốt Đậm Sa Tế",
        "category": "Bun",
        "price": 68000,
        "prep_time_minutes": 8,
        "flavor_tags": ["cay", "dam_da", "thom_xa", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.8, 0.0, 0.8, 0.0, 0.95, 0.8, 0.9, 0.68],
        "image_url": "/static/images/bun_01.jpg"
    },
    {
        "id": "bun_02",
        "name": "Bún Chả Hà Nội Nướng Than Hoa",
        "category": "Bun",
        "price": 62000,
        "prep_time_minutes": 10,
        "flavor_tags": ["chua_ngot", "thom_khoi", "dam_da"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.6, 0.0, 0.9, 0.0, 0.7, 0.2, 0.6, 0.62],
        "image_url": "/static/images/bun_02.jpg"
    },
    {
        "id": "bun_03",
        "name": "Bún Đậu Mắm Tôm Mẹt Đầy Đủ",
        "category": "Bun",
        "price": 75000,
        "prep_time_minutes": 10,
        "flavor_tags": ["dam_da", "chua_cay", "gion"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.5, 0.0, 0.9, 0.0, 0.9, 0.5, 0.5, 0.75],
        "image_url": "/static/images/bun_03.jpg"
    },
    {
        "id": "bun_04",
        "name": "Bún Thịt Nướng Chả Giò Giòn",
        "category": "Bun",
        "price": 58000,
        "prep_time_minutes": 9,
        "flavor_tags": ["chua_ngot", "gion", "thom"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.6, 0.0, 0.8, 0.0, 0.7, 0.3, 0.6, 0.58],
        "image_url": "/static/images/bun_04.jpg"
    },
    {
        "id": "bun_05",
        "name": "Mì Quảng Tôm Thịt Trứng Cút",
        "category": "Bun",
        "price": 55000,
        "prep_time_minutes": 8,
        "flavor_tags": ["dam_da", "thom_dau_phung", "nhe_nuoc"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.7, 0.0, 0.8, 0.0, 0.75, 0.3, 0.6, 0.55],
        "image_url": "/static/images/bun_05.jpg"
    },
    {
        "id": "bun_06",
        "name": "Bún Riêu Cua Bò Giò",
        "category": "Bun",
        "price": 58000,
        "prep_time_minutes": 8,
        "flavor_tags": ["chua_thanh", "dam_da", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.8, 0.0, 0.85, 0.0, 0.8, 0.3, 0.85, 0.58],
        "image_url": "/static/images/bun_06.jpg"
    },
    {
        "id": "bun_07",
        "name": "Bún Thang Hà Nội",
        "category": "Bun",
        "price": 62000,
        "prep_time_minutes": 9,
        "flavor_tags": ["thanh_tao", "thom_ram", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.8, 0.0, 0.85, 0.0, 0.68, 0.1, 0.85, 0.62],
        "image_url": "/static/images/bun_07.jpg"
    },
    {
        "id": "bun_08",
        "name": "Bún Cá Rô Đồng Hải Phòng",
        "category": "Bun",
        "price": 55000,
        "prep_time_minutes": 8,
        "flavor_tags": ["gion_ca", "chua_nhe", "thom_thi_la"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.75, 0.0, 0.85, 0.0, 0.72, 0.2, 0.85, 0.55],
        "image_url": "/static/images/bun_08.jpg"
    },
    {
        "id": "bun_09",
        "name": "Hủ Tiếu Nam Vang Tôm Thịt",
        "category": "Bun",
        "price": 60000,
        "prep_time_minutes": 8,
        "flavor_tags": ["ngot_xuong", "thanh", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.8, 0.0, 0.8, 0.0, 0.75, 0.1, 0.85, 0.60],
        "image_url": "/static/images/bun_09.jpg"
    },
    {
        "id": "bun_10",
        "name": "Miến Lươn Trộn Nghệ An",
        "category": "Bun",
        "price": 65000,
        "prep_time_minutes": 9,
        "flavor_tags": ["gion_luon", "cay_nhe", "dam_da"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.65, 0.0, 0.85, 0.0, 0.82, 0.4, 0.55, 0.65],
        "image_url": "/static/images/bun_10.jpg"
    },

    # --- BÁNH MÌ (VIETNAMESE BAGUETTES - 5 món) ---
    {
        "id": "bm_01",
        "name": "Bánh Mì Chảo Xíu Mại Pate Trứng",
        "category": "BanhMi",
        "price": 52000,
        "prep_time_minutes": 7,
        "flavor_tags": ["beo_ngay", "dam_da", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.3, 0.0, 0.0, 0.0, 0.85, 0.2, 0.8, 0.52],
        "image_url": "/static/images/bm_01.jpg"
    },
    {
        "id": "bm_02",
        "name": "Bánh Mì Thịt Nướng Pate Giòn",
        "category": "BanhMi",
        "price": 35000,
        "prep_time_minutes": 5,
        "flavor_tags": ["gion", "dam_da", "chua_ngot"],
        "meal_types": ["breakfast", "lunch", "afternoon_snack"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.2, 0.0, 0.0, 0.0, 0.75, 0.3, 0.6, 0.35],
        "image_url": "/static/images/bm_02.jpg"
    },
    {
        "id": "bm_03",
        "name": "Bánh Mì Thập Cẩm Sài Gòn",
        "category": "BanhMi",
        "price": 35000,
        "prep_time_minutes": 5,
        "flavor_tags": ["gion", "beo_pate", "dam_da"],
        "meal_types": ["breakfast", "lunch", "afternoon_snack"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.2, 0.0, 0.0, 0.0, 0.78, 0.25, 0.55, 0.35],
        "image_url": "/static/images/bm_03.jpg"
    },
    {
        "id": "bm_04",
        "name": "Bánh Mì Ốp La Pate Bơ",
        "category": "BanhMi",
        "price": 30000,
        "prep_time_minutes": 5,
        "flavor_tags": ["beo_bo", "nong_gion", "nhanh_gon"],
        "meal_types": ["breakfast", "afternoon_snack"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.2, 0.0, 0.0, 0.0, 0.7, 0.1, 0.65, 0.30],
        "image_url": "/static/images/bm_04.jpg"
    },
    {
        "id": "bm_05",
        "name": "Bánh Mì Bò Kho Chấm Sốt",
        "category": "BanhMi",
        "price": 55000,
        "prep_time_minutes": 8,
        "flavor_tags": ["dam_da", "thom_sa", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.4, 0.0, 0.0, 0.0, 0.9, 0.3, 0.85, 0.55],
        "image_url": "/static/images/bm_05.jpg"
    },

    # --- ĐỒ ĂN KÈM (COMPLEMENTARY / SIDES - 8 món, hiển thị riêng đầy đủ giá trên menu) ---
    {
        "id": "side_01",
        "name": "Nem Rán Hà Nội Giòn Rụm",
        "category": "DoAnKem",
        "price": 30000,
        "prep_time_minutes": 5,
        "flavor_tags": ["gion", "dam_da", "thom"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.2, 0.2, 0.6, 0.0, 0.7, 0.1, 0.5, 0.30],
        "image_url": "/static/images/side_01.jpg"
    },
    {
        "id": "side_02",
        "name": "Quẩy Giòn Phở Vàng Ươm",
        "category": "DoAnKem",
        "price": 10000,
        "prep_time_minutes": 1,
        "flavor_tags": ["gion", "xop"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.3, 0.0, 0.0, 0.0, 0.2, 0.0, 0.1, 0.10],
        "image_url": "/static/images/side_02.jpg"
    },
    {
        "id": "side_03",
        "name": "Trứng Chần Nước Béo",
        "category": "DoAnKem",
        "price": 12000,
        "prep_time_minutes": 3,
        "flavor_tags": ["beo_ngay", "ngot_thom", "nong"],
        "meal_types": ["breakfast", "lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.4, 0.0, 0.0, 0.0, 0.6, 0.0, 0.5, 0.12],
        "image_url": "/static/images/side_03.jpg"
    },
    {
        "id": "side_04",
        "name": "Canh Khổ Qua Nhồi Thịt",
        "category": "DoAnKem",
        "price": 25000,
        "prep_time_minutes": 5,
        "flavor_tags": ["thanh_nhiet", "dang_nhe", "nong"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.2, 0.4, 0.0, 0.0, 0.4, 0.0, 0.7, 0.25],
        "image_url": "/static/images/side_04.jpg"
    },
    {
        "id": "side_05",
        "name": "Chả Cốm Chiên Giòn Mùa Thu",
        "category": "DoAnKem",
        "price": 25000,
        "prep_time_minutes": 5,
        "flavor_tags": ["gion", "thom_com", "dam_da"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.1, 0.1, 0.5, 0.0, 0.6, 0.1, 0.4, 0.25],
        "image_url": "/static/images/side_05.jpg"
    },
    {
        "id": "side_06",
        "name": "Gỏi Cuốn Tôm Thịt Chấm Tương",
        "category": "DoAnKem",
        "price": 35000,
        "prep_time_minutes": 5,
        "flavor_tags": ["thanh_mat", "beo_tuong", "tuoi_ngon"],
        "meal_types": ["lunch", "afternoon_snack", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.2, 0.2, 0.4, 0.0, 0.55, 0.1, 0.2, 0.35],
        "image_url": "/static/images/side_06.jpg"
    },
    {
        "id": "side_07",
        "name": "Nem Nướng Nha Trang Cuốn Rau",
        "category": "DoAnKem",
        "price": 42000,
        "prep_time_minutes": 6,
        "flavor_tags": ["thom_nuong", "chua_ngot", "gion"],
        "meal_types": ["lunch", "afternoon_snack", "dinner"],
        "is_vegetarian": False,
        "is_available": True,
        "feature_vector": [0.2, 0.1, 0.5, 0.0, 0.72, 0.25, 0.45, 0.42],
        "image_url": "/static/images/side_07.jpg"
    },
    {
        "id": "side_08",
        "name": "Đậu Phụ Tẩm Hành Giòn Rụm",
        "category": "DoAnKem",
        "price": 25000,
        "prep_time_minutes": 5,
        "flavor_tags": ["gion", "thom_hanh", "dam_da"],
        "meal_types": ["lunch", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.1, 0.4, 0.3, 0.0, 0.5, 0.05, 0.5, 0.25],
        "image_url": "/static/images/side_08.jpg"
    },

    # --- ĐỒ UỐNG (BEVERAGES - 13 món) ---
    {
        "id": "drink_01",
        "name": "Trà Đào Cam Sả Tươi",
        "category": "DoUong",
        "price": 28000,
        "prep_time_minutes": 3,
        "flavor_tags": ["chua_ngot", "thom_dao", "mat_lanh"],
        "meal_types": ["lunch", "dinner", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.45, 0.0, 0.0, 0.28],
        "image_url": "/static/images/drink_01.jpg"
    },
    {
        "id": "drink_02",
        "name": "Cà Phê Muối Xứ Huế",
        "category": "DoUong",
        "price": 32000,
        "prep_time_minutes": 3,
        "flavor_tags": ["beo_ngay", "dam_da", "tinh_tao"],
        "meal_types": ["breakfast", "lunch", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.85, 0.0, 0.1, 0.32],
        "image_url": "/static/images/drink_02.jpg"
    },
    {
        "id": "drink_03",
        "name": "Cà Phê Sữa Đá Sài Gòn",
        "category": "DoUong",
        "price": 30000,
        "prep_time_minutes": 3,
        "flavor_tags": ["dam_da", "dang_ngot", "beo"],
        "meal_types": ["breakfast", "lunch", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.8, 0.0, 0.1, 0.30],
        "image_url": "/static/images/drink_03.jpg"
    },
    {
        "id": "drink_04",
        "name": "Trà Chanh Mật Ong Giã Tay",
        "category": "DoUong",
        "price": 22000,
        "prep_time_minutes": 3,
        "flavor_tags": ["chua_ngot", "mat_lanh", "thom_chanh"],
        "meal_types": ["lunch", "dinner", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.4, 0.0, 0.0, 0.22],
        "image_url": "/static/images/drink_04.jpg"
    },
    {
        "id": "drink_05",
        "name": "Trà Đá Thảo Mộc",
        "category": "DoUong",
        "price": 5000,
        "prep_time_minutes": 1,
        "flavor_tags": ["mat_lanh", "thanh", "giai_nhiet"],
        "meal_types": ["breakfast", "lunch", "dinner", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.1, 0.0, 0.0, 0.05],
        "image_url": "/static/images/drink_05.jpg"
    },
    {
        "id": "drink_06",
        "name": "Nước Mơ Chùa Hương Ướp Lạnh",
        "category": "DoUong",
        "price": 20000,
        "prep_time_minutes": 2,
        "flavor_tags": ["chua_ngot", "mat_lanh"],
        "meal_types": ["lunch", "dinner", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.35, 0.0, 0.0, 0.20],
        "image_url": "/static/images/drink_06.jpg"
    },
    {
        "id": "drink_07",
        "name": "Coca-Cola Lon Ướp Lạnh",
        "category": "DoUong",
        "price": 15000,
        "prep_time_minutes": 1,
        "flavor_tags": ["ngot", "co_ga", "mat_lanh"],
        "meal_types": ["breakfast", "lunch", "dinner", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.5, 0.0, 0.0, 0.15],
        "image_url": "/static/images/drink_07.jpg"
    },
    {
        "id": "drink_08",
        "name": "Pepsi Đóng Lon Ướp Lạnh",
        "category": "DoUong",
        "price": 15000,
        "prep_time_minutes": 1,
        "flavor_tags": ["ngot", "co_ga", "mat_lanh"],
        "meal_types": ["breakfast", "lunch", "dinner", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.5, 0.0, 0.0, 0.15],
        "image_url": "/static/images/drink_08.jpg"
    },
    {
        "id": "drink_09",
        "name": "Nước Tăng Lực Bò Húc (Red Bull)",
        "category": "DoUong",
        "price": 20000,
        "prep_time_minutes": 1,
        "flavor_tags": ["ngot", "tinh_tao", "mat_lanh"],
        "meal_types": ["breakfast", "lunch", "dinner", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.7, 0.0, 0.0, 0.20],
        "image_url": "/static/images/drink_09.jpg"
    },
    {
        "id": "drink_10",
        "name": "7Up Vị Chanh Ướp Lạnh",
        "category": "DoUong",
        "price": 15000,
        "prep_time_minutes": 1,
        "flavor_tags": ["chua_ngot", "co_ga", "mat_lanh"],
        "meal_types": ["breakfast", "lunch", "dinner", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.45, 0.0, 0.0, 0.15],
        "image_url": "/static/images/drink_10.jpg"
    },
    {
        "id": "drink_11",
        "name": "Cà Phê Trứng Hà Nội",
        "category": "DoUong",
        "price": 38000,
        "prep_time_minutes": 4,
        "flavor_tags": ["beo_kem_trung", "thom_ca_phe", "am_nong"],
        "meal_types": ["breakfast", "afternoon_snack", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.88, 0.0, 0.5, 0.38],
        "image_url": "/static/images/drink_11.jpg"
    },
    {
        "id": "drink_12",
        "name": "Nước Mía Tắc Tươi Ép",
        "category": "DoUong",
        "price": 18000,
        "prep_time_minutes": 2,
        "flavor_tags": ["ngot_tu_nhien", "thom_tac", "mat_lanh"],
        "meal_types": ["breakfast", "lunch", "afternoon_snack"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.38, 0.0, 0.0, 0.18],
        "image_url": "/static/images/drink_12.jpg"
    },
    {
        "id": "drink_13",
        "name": "Sinh Tố Bơ Sáp Đắk Lắk",
        "category": "DoUong",
        "price": 38000,
        "prep_time_minutes": 4,
        "flavor_tags": ["beo_min", "ngot_thanh", "mat_lanh"],
        "meal_types": ["lunch", "afternoon_snack", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 1.0, 0.72, 0.0, 0.0, 0.38],
        "image_url": "/static/images/drink_13.jpg"
    },

    # --- TRÁNG MIỆNG (DESSERT - 4 món) ---
    {
        "id": "dessert_01",
        "name": "Chè Bưởi An Giang Nước Cốt Dừa",
        "category": "TrangMieng",
        "price": 25000,
        "prep_time_minutes": 2,
        "flavor_tags": ["ngot_thanh", "beo_nuoc_cot_dua", "gion"],
        "meal_types": ["afternoon_snack", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 0.5, 0.5, 0.0, 0.1, 0.25],
        "image_url": "/static/images/dessert_01.jpg"
    },
    {
        "id": "dessert_02",
        "name": "Sữa Chua Nếp Cẩm Phố Cổ",
        "category": "TrangMieng",
        "price": 25000,
        "prep_time_minutes": 2,
        "flavor_tags": ["chua_ngot", "beo_ngay", "mat_lanh"],
        "meal_types": ["lunch", "afternoon_snack", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 0.5, 0.45, 0.0, 0.0, 0.25],
        "image_url": "/static/images/dessert_02.jpg"
    },
    {
        "id": "dessert_03",
        "name": "Bánh Flan Caramen Trứng Sữa",
        "category": "TrangMieng",
        "price": 22000,
        "prep_time_minutes": 2,
        "flavor_tags": ["mem_min", "beo_trung", "ngot_caramen"],
        "meal_types": ["lunch", "afternoon_snack", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 0.5, 0.55, 0.0, 0.0, 0.22],
        "image_url": "/static/images/dessert_03.jpg"
    },
    {
        "id": "dessert_04",
        "name": "Chè Khúc Bạch Hạnh Nhân",
        "category": "TrangMieng",
        "price": 32000,
        "prep_time_minutes": 3,
        "flavor_tags": ["thanh_mat", "beo_hanh_nhan", "ngot_diu"],
        "meal_types": ["afternoon_snack", "dinner"],
        "is_vegetarian": True,
        "is_available": True,
        "feature_vector": [0.0, 0.0, 0.0, 0.5, 0.48, 0.0, 0.0, 0.32],
        "image_url": "/static/images/dessert_04.jpg"
    }
]

SAMPLE_COMBOS = [
    {
        "id": "combo_01",
        "primary_dish_id": "pho_01",
        "complementary_dish_id": "side_02",
        "discount_rate": 0.10,
        "combo_name": "Combo Phở Bò Tái Lăn & Quẩy Giòn"
    },
    {
        "id": "combo_02",
        "primary_dish_id": "pho_01",
        "complementary_dish_id": "side_03",
        "discount_rate": 0.10,
        "combo_name": "Combo Phở Bò Tái Lăn & Trứng Chần"
    },
    {
        "id": "combo_03",
        "primary_dish_id": "com_02",
        "complementary_dish_id": "drink_01",
        "discount_rate": 0.15,
        "combo_name": "Combo Cơm Gà Xối Mỡ & Trà Đào Cam Sả"
    },
    {
        "id": "combo_04",
        "primary_dish_id": "com_01",
        "complementary_dish_id": "side_04",
        "discount_rate": 0.15,
        "combo_name": "Combo Cơm Tấm & Canh Khổ Qua Nhồi Thịt"
    },
    {
        "id": "combo_05",
        "primary_dish_id": "bun_01",
        "complementary_dish_id": "drink_05",
        "discount_rate": 0.10,
        "combo_name": "Combo Bún Bò Huế & Trà Đá Giải Nhiệt"
    },
    {
        "id": "combo_06",
        "primary_dish_id": "bun_03",
        "complementary_dish_id": "side_01",
        "discount_rate": 0.12,
        "combo_name": "Combo Bún Đậu & Nem Rán Hà Nội"
    },
    {
        "id": "combo_07",
        "primary_dish_id": "bm_01",
        "complementary_dish_id": "drink_02",
        "discount_rate": 0.15,
        "combo_name": "Combo Bánh Mì Chảo & Cà Phê Muối Huế"
    },
    {
        "id": "combo_08",
        "primary_dish_id": "pho_05",
        "complementary_dish_id": "side_02",
        "discount_rate": 0.10,
        "combo_name": "Combo Phở Bò Tái Nạm & Quẩy Giòn"
    },
    {
        "id": "combo_09",
        "primary_dish_id": "pho_06",
        "complementary_dish_id": "drink_07",
        "discount_rate": 0.10,
        "combo_name": "Combo Phở Bò Chín & Coca-Cola Mát Lạnh"
    },
    {
        "id": "combo_10",
        "primary_dish_id": "com_04",
        "complementary_dish_id": "drink_08",
        "discount_rate": 0.12,
        "combo_name": "Combo Cơm Rang Dưa Bò & Pepsi Lon"
    },
    {
        "id": "combo_11",
        "primary_dish_id": "pho_08",
        "complementary_dish_id": "side_03",
        "discount_rate": 0.10,
        "combo_name": "Combo Phở Bò Bắp Gầu & Trứng Chần"
    },
    {
        "id": "combo_12",
        "primary_dish_id": "pho_07",
        "complementary_dish_id": "side_02",
        "discount_rate": 0.10,
        "combo_name": "Combo Phở Bò Tái Chín & Quẩy Giòn"
    },
    {
        "id": "combo_13",
        "primary_dish_id": "com_07",
        "complementary_dish_id": "side_04",
        "discount_rate": 0.15,
        "combo_name": "Combo Cơm Cá Kho Tộ & Canh Khổ Qua"
    },
    {
        "id": "combo_14",
        "primary_dish_id": "bun_06",
        "complementary_dish_id": "drink_04",
        "discount_rate": 0.12,
        "combo_name": "Combo Bún Riêu Cua & Trà Chanh Mật Ong"
    },
    {
        "id": "combo_15",
        "primary_dish_id": "bm_05",
        "complementary_dish_id": "drink_11",
        "discount_rate": 0.15,
        "combo_name": "Combo Bánh Mì Bò Kho & Cà Phê Trứng"
    },
    {
        "id": "combo_16",
        "primary_dish_id": "com_08",
        "complementary_dish_id": "drink_13",
        "discount_rate": 0.12,
        "combo_name": "Combo Cơm Bò Lúc Lắc & Sinh Tố Bơ"
    },
    {
        "id": "combo_17",
        "primary_dish_id": "pho_09",
        "complementary_dish_id": "side_03",
        "discount_rate": 0.10,
        "combo_name": "Combo Phở Bò Gân Chín & Trứng Chần"
    },
    {
        "id": "combo_18",
        "primary_dish_id": "bun_07",
        "complementary_dish_id": "drink_12",
        "discount_rate": 0.10,
        "combo_name": "Combo Bún Thang & Nước Mía Tắc Tươi"
    }
]

SAMPLE_POIS = [
    {
        "id": "poi_01",
        "name": "Vườn Hoa Lý Thái Tổ",
        "category": "Công viên",
        "latitude": 21.0278,
        "longitude": 105.8548,
        "suggested_visit_minutes": 10,
        "walking_duration_minutes": 2,
        "thumbnail_url": "https://images.unsplash.com/photo-1519331379826-f10be5486c6f?w=500",
        "google_maps_url": "https://maps.google.com/?q=21.0278,105.8548",
        "description": "Không gian xanh thoáng mát chỉ cách 100m, lý tưởng dạo bộ thư giãn trong lúc chờ món."
    },
    {
        "id": "poi_02",
        "name": "Hồ Hoàn Kiếm & Cầu Thê Húc",
        "category": "Danh thắng",
        "latitude": 21.0287,
        "longitude": 105.8524,
        "suggested_visit_minutes": 15,
        "walking_duration_minutes": 3,
        "thumbnail_url": "https://images.unsplash.com/photo-1559592413-7cec4d0cae2b?w=500",
        "google_maps_url": "https://maps.google.com/?q=21.0287,105.8524",
        "description": "Biểu tượng thủ đô, đi bộ 3 phút ngắm tháp Rùa và cầu Thê Húc rực rỡ."
    },
    {
        "id": "poi_03",
        "name": "Phố Sách & Cafe Đinh Lễ",
        "category": "Nhà sách",
        "latitude": 21.0267,
        "longitude": 105.8532,
        "suggested_visit_minutes": 15,
        "walking_duration_minutes": 3,
        "thumbnail_url": "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=500",
        "google_maps_url": "https://maps.google.com/?q=21.0267,105.8532",
        "description": "Góc phố sách cổ kính, nhiều đầu sách hay và không gian yên tĩnh."
    },
    {
        "id": "poi_04",
        "name": "Quán Trà Ô Long Yên Tĩnh",
        "category": "Quán Trà",
        "latitude": 21.0295,
        "longitude": 105.8515,
        "suggested_visit_minutes": 15,
        "walking_duration_minutes": 4,
        "thumbnail_url": "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=500",
        "google_maps_url": "https://maps.google.com/?q=21.0295,105.8515",
        "description": "Thưởng thức trà thảo mộc mát lạnh hoặc mang về trong thời gian bếp chuẩn bị."
    }
]


async def seed_database():
    print("Initializing database schema...")
    await init_db()
    async with AsyncSessionLocal() as session:
        # Check whether existing dishes and combos match the current catalog definition
        existing_dishes = (await session.execute(select(Dish))).scalars().all()
        existing_combos = (await session.execute(select(Combo))).scalars().all()

        existing_dish_sig = {
            (d.id, d.name, d.category, d.price, d.image_url)
            for d in existing_dishes
        }
        target_dish_sig = {
            (d["id"], d["name"], d["category"], d["price"], d["image_url"])
            for d in SAMPLE_DISHES
        }
        existing_combo_sig = {
            (c.id, c.primary_dish_id, c.complementary_dish_id, c.combo_name)
            for c in existing_combos
        }
        target_combo_sig = {
            (c["id"], c["primary_dish_id"], c["complementary_dish_id"], c["combo_name"])
            for c in SAMPLE_COMBOS
        }

        if existing_dish_sig == target_dish_sig and existing_combo_sig == target_combo_sig:
            print(
                f"Database already up to date with {len(existing_dishes)} dishes "
                f"and {len(existing_combos)} combos. Skipping seed."
            )
            return

        # Non-destructive UPSERT (an toàn khóa ngoại với bảng order_items trên PostgreSQL)
        print("Syncing database with updated dishes, images, combos, and POIs (UPSERT)...")

        print(f"Upserting {len(SAMPLE_DISHES)} distinctive dishes...")
        for dish_data in SAMPLE_DISHES:
            await session.merge(Dish(**dish_data))
        await session.flush()

        # Refresh combos (không bị bảng orders tham chiếu)
        await session.execute(delete(Combo))
        print(f"Seeding {len(SAMPLE_COMBOS)} combos...")
        for combo_data in SAMPLE_COMBOS:
            session.add(Combo(**combo_data))

        print(f"Upserting {len(SAMPLE_POIS)} POIs...")
        for poi_data in SAMPLE_POIS:
            await session.merge(NearbyPOI(**poi_data))

        await session.commit()
        print("Database seeding completed successfully!")


if __name__ == "__main__":
    async def main():
        await seed_database()
        await engine.dispose()
    asyncio.run(main())
