from fastapi import FastAPI
import pickle

app = FastAPI()

# load model saat start
with open("model.pkl", "rb") as f:
    model, vectorizer = pickle.load(f)

@app.get("/")
def home():
    return {"message": "AI Customer Support API"}

@app.post("/predict")
def predict(text: str):
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]
    return {"category": prediction}