import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle


# load data
df = pd.read_csv("data.csv")

# fitur & label
X = df["text"]
y = df["label"]

# ubah teks jadi angka
vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

# buat model
model = LogisticRegression()
model.fit(X_vec, y)

# simpan model
with open("model.pkl", "wb") as f:
    pickle.dump((model, vectorizer), f)

print("Model berhasil di-train dan disimpan!")