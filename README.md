# FastAPI Delivery API

FastAPI asosidagi delivery (buyurtma yetkazish) tizimi uchun backend loyihasi. Loyihada foydalanuvchilarni ro'yxatdan o'tkazish va tizimga kirish, JWT orqali autentifikatsiya, mahsulotlarni boshqarish hamda buyurtmalar bilan ishlash funksiyalari mavjud.

## Texnologiyalar

- Python 3
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic / Pydantic Settings
- async-fastapi-jwt-auth
- Uvicorn
- python-dotenv
- psycopg2-binary
- Werkzeug password hashing

## Loyiha tuzilmasi

```text
.
├── main.py              # FastAPI ilova va routerlarni sozlash
├── database.py          # PostgreSQL ulanishi va SQLAlchemy sessiyasi
├── models.py            # User, Product va Order modellari
├── schemas.py           # Pydantic so'rov modellari
├── auth_routers.py      # Ro'yxatdan o'tish, login va token yangilash
├── product_routers.py   # Mahsulotlar uchun CRUD endpointlar
├── orders_routers.py    # Buyurtmalar endpointlari
├── init_db.py           # Ma'lumotlar bazasi jadvallarini yaratish
└── requirements.txt     # Python kutubxonalari
```

## Talablar

- Python 3.10 yoki undan yangi versiya
- PostgreSQL
- `pip` va virtual muhit vositalari

## O'rnatish

1. Loyihani klonlash:

```bash
git clone https://github.com/oydinov012/fastAPI-delevery.git
cd fastAPI-delevery
```

2. Virtual muhit yaratish va faollashtirish:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Kerakli kutubxonalarni o'rnatish:

```bash
pip install -r requirements.txt
```

## Muhit o'zgaruvchilari

Loyiha ildizida `.env` fayli yaratib, quyidagi qiymatlar bilan to'ldiring:

```env
OWNER=postgres
PASSWORD=parolingiz
DB_NAME=fastapi

AUTH_JWT_token=tasodifiy_xavfsiz_secret_key

HOST=127.0.0.1
PORT=8000
RELOAD=True
```

### PostgreSQL sozlamasi

Avval PostgreSQL-da quyidagi nomdagi ma'lumotlar bazasini yarating:

```sql
CREATE DATABASE fastapi;
```

Keyin `.env` ichidagi `OWNER`, `PASSWORD` va `DB_NAME` qiymatlarini PostgreSQL sozlamalaringizga moslang.

## Ma'lumotlar bazasi jadvallarini yaratish

PostgreSQL ma'lumotlar bazasiga ulanishdan so'ng:

```bash
python init_db.py
```

`init_db.py` SQLAlchemy modellari asosida `users`, `products` va `orders` jadvallarini yaratadi.

## Loyihani ishga tushirish

```bash
uvicorn main:app --reload
```

Yoki to'g'ridan-to'g'ri Python orqali:

```bash
python main.py
```

Ilova ishga tushgandan so'ng:

- API: http://127.0.0.1:8000
- Swagger dokumentatsiyasi: http://127.0.0.1:8000/docs
- ReDoc dokumentatsiyasi: http://127.0.0.1:8000/redoc

## API endpointlari

### Autentifikatsiya

| Method | Endpoint | Tavsif |
|---|---|---|
| `POST` | `/auth/signup` | Yangi foydalanuvchi ro'yxatdan o'tkazish |
| `POST` | `/auth/login` | Kirish va access/refresh token olish |
| `GET` | `/auth/login/refresh` | Refresh token orqali access tokenni yangilash |
| `GET` | `/auth/` | Autentifikatsiya tekshiruvi |

### Mahsulotlar

Quyidagi endpointlar JWT access token talab qiladi. Mahsulotlarni yaratish, ko'rish, o'zgartirish va o'chirish faqat `is_staff=True` bo'lgan foydalanuvchilarga ruxsat beriladi.

| Method | Endpoint | Tavsif |
|---|---|---|
| `POST` | `/product/create` | Yangi mahsulot yaratish |
| `GET` | `/product/list` | Barcha mahsulotlarni ko'rish |
| `PUT` | `/product/{id}/update` | Mahsulotni yangilash |
| `DELETE` | `/product/{id}/delete` | Mahsulotni o'chirish |

### Buyurtmalar

| Method | Endpoint | Tavsif |
|---|---|---|
| `POST` | `/order/make` | Yangi buyurtma yaratish |
| `GET` | `/order/user-orders` | Joriy foydalanuvchining buyurtmalari |
| `GET` | `/order/list` | Barcha buyurtmalarni ko'rish (admin) |
| `GET` | `/order/detail/{id}` | Buyurtma tafsilotlari (admin) |
| `DELETE` | `/order/user-order-delete/{id}` | Foydalanuvchi buyurtmasini o'chirish |

## Autentifikatsiya

`/auth/login`dan olingan access tokenni himoyalangan endpointlarga Authorization header orqali yuboring:

```http
Authorization: Bearer <access_token>
```

Refresh token orqali yangi access token olish uchun `/auth/login/refresh` endpointiga refresh token bilan murojaat qiling.

## Buyurtma holatlari

Buyurtmalar quyidagi holatlardan biriga ega:

- `PENDING` - kutilmoqda
- `IN_TRANZIT` - yo'lda
- `DELEVIRED` - yetkazib berilgan

## Xavfsizlik bo'yicha tavsiyalar

- `.env` faylini Gitga qo'shmang.
- Production muhitida kuchli va tasodifiy `AUTH_JWT_token` qiymatidan foydalaning.
- PostgreSQL parolini ochiq matnda repogitaga yuklamang.
- Developer va production sozlamalari uchun turli `.env` qiymatlaridan foydalaning.