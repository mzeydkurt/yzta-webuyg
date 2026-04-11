# Todo App with Gemini AI

FastAPI ile geliştirilmiş, JWT kimlik doğrulama ve Google Gemini AI entegrasyonu içeren bir Todo uygulaması.

## Özellikler

- Kullanıcı kaydı ve JWT tabanlı kimlik doğrulama
- Kullanıcıya özel todo oluşturma, listeleme, güncelleme ve silme (CRUD)
- Her todo'da başlık, açıklama, öncelik (1-5) ve tamamlanma durumu
- Todo oluşturulurken açıklama Google Gemini AI ile otomatik olarak genişletilir
- Gemini çıktısındaki Markdown formatı düz metne dönüştürülür
- SQLite veritabanı (SQLAlchemy ORM)
- Jinja2 şablon motoru ile web arayüzü (login, register, todo sayfaları)
- Statik dosya sunumu

## Teknolojiler

- **Backend:** FastAPI, Uvicorn
- **Veritabanı:** SQLAlchemy, Alembic, SQLite
- **Kimlik Doğrulama:** JWT (python-jose), bcrypt, OAuth2
- **AI:** Google Gemini 2.5 Flash API, LangChain (`langchain-google-genai`)
- **Diğer:** `markdown`, `beautifulsoup4`, `python-dotenv`

## Kurulum

```bash
pip install -r requirements.txt
```

`.env` dosyası oluşturun (`todoapp-gemini/` klasörü içinde):

```
GOOGLE_API_KEY=your_api_key_here
```

Uygulamayı başlatın:

```bash
cd todoapp-gemini
uvicorn main:app --reload
```

API dokümantasyonuna `http://localhost:8000/docs` adresinden ulaşabilirsiniz.

## Kullanıcı Modeli

| Alan | Tip | Açıklama |
|------|-----|----------|
| username | String | Benzersiz kullanıcı adı |
| email | String | Benzersiz e-posta |
| first_name | String | Ad |
| last_name | String | Soyad |
| password | String | Şifre (bcrypt ile hashlenir) |
| role | String | Kullanıcı rolü |
| phone_number | String | Telefon (10-15 karakter) |

## API Endpointleri

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| POST | `/auth/` | Kullanıcı kaydı |
| POST | `/auth/token` | Giriş / token alma |
| GET | `/todo/` | Tüm todo'ları listele |
| GET | `/todo/todo/{id}` | Belirli todo'yu getir |
| POST | `/todo/todo` | Yeni todo oluştur (Gemini ile açıklama genişletilir) |
| PUT | `/todo/todo/{id}` | Todo güncelle |
| DELETE | `/todo/todo/{id}` | Todo sil |

## Web Sayfaları

| URL | Açıklama |
|-----|----------|
| `/` | Todo sayfasına yönlendirir |
| `/auth/login-page` | Giriş sayfası |
| `/auth/register-page` | Kayıt sayfası |
| `/todo/todo-page` | Todo listesi |
| `/todo/add-todo-page` | Yeni todo ekleme |
| `/todo/edit-todo-page/{id}` | Todo düzenleme |
