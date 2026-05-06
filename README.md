# 🤖 AI Customer Support Classifier

Simple AI project untuk mengklasifikasikan teks keluhan customer menjadi beberapa kategori:

* akun
* billing
* teknis

---

# 🚀 Setup Project (Windows - PowerShell)

## 1. Masuk ke folder project

```powershell
cd ai-customer-support
```

## 2. Aktifkan virtual environment

```powershell
venv\Scripts\activate
```

## 3. Install dependencies (jika belum)

```powershell
pip install -r requirements.txt
```

---

# ▶️ Menjalankan API

```powershell
uvicorn app.app:app --reload
```

Buka di browser:

```
http://127.0.0.1:8000/docs
```

---

# 🧠 Training Model

Jika ada perubahan pada dataset (`data.csv`), jalankan ulang:

```powershell
python train.py
```

Model akan disimpan ke:

```
model.pkl
```

---

# 🧪 Testing API

### Endpoint:

```
POST /predict
```

### Request Body (JSON):

```json
{
  "text": "Saya tidak bisa login"
}
```

### Response:

```json
{
  "category": "akun",
  "confidence": 0.87
}
```

---

# 📦 Install Library Baru

```powershell
pip install nama-library
pip freeze > requirements.txt
```

---

# 🔁 Daily Workflow

Setiap mulai kerja:

```powershell
cd ai-customer-support
venv\Scripts\activate
uvicorn app:app --reload
```

---

# 🧹 Keluar dari Virtual Environment

```powershell
deactivate
```

---

# ⚠️ Troubleshooting

## Module not found

```powershell
pip install -r requirements.txt
```

## Model tidak ditemukan

Pastikan file `model.pkl` sudah dibuat:

```powershell
python train.py
```

## API tidak jalan

* Pastikan `(venv)` aktif
* Pastikan port `8000` tidak digunakan

---


# 🔥 Notes

* Project ini menggunakan:

  * FastAPI (API)
  * Scikit-learn (ML model)
  * TF-IDF (text vectorization)

* Model sederhana, bisa dikembangkan ke:

  * NLP advanced (BERT, LLM)
  * Integrasi backend
  * Deployment cloud

---

# 🎯 Goal

Belajar pipeline AI end-to-end:

```
Data → Training → Model → API → (Deploy)
```
