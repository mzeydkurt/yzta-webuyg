# Todo App with Gemini AI

FastAPI ile geliştirilmiş, JWT kimlik doğrulama ve Google Gemini AI entegrasyonu içeren bir Todo uygulaması.

## Özellikler

- Kullanıcı kaydı ve JWT tabanlı kimlik doğrulama
- Kullanıcıya özel todo oluşturma, listeleme, güncelleme ve silme (CRUD)
- Her todo'da başlık, açıklama, öncelik (1-5) ve tamamlanma durumu
- Google Gemini AI / LangChain entegrasyonu
- SQLite veritabanı (SQLAlchemy ORM)

## Teknolojiler

- **Backend:** FastAPI, Uvicorn
- **Veritabanı:** SQLAlchemy, Alembic, SQLite
- **Kimlik Doğrulama:** JWT (python-jose), bcrypt, OAuth2
- **AI:** Google Gemini API, LangChain

## Kurulum

```bash
pip install -r requirements.txt
cd todoapp-gemini
uvicorn main:app --reload
```

API dokümantasyonuna `http://localhost:8000/docs` adresinden ulaşabilirsiniz.

## API Endpointleri

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| POST | `/auth/` | Kullanıcı kaydı |
| POST | `/auth/token` | Giriş / token alma |
| GET | `/todo/` | Tüm todo'ları listele |
| GET | `/todo/todo/{id}` | Belirli todo'yu getir |
| POST | `/todo/todo` | Yeni todo oluştur |
| PUT | `/todo/todo/{id}` | Todo güncelle |
| DELETE | `/todo/todo/{id}` | Todo sil |
