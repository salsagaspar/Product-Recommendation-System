from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import pickle
import pandas as pd
import os

app = FastAPI(title="Product Recommendation API")

# Load model saat server menyala
with open('recsys_model.pkl', 'rb') as file:
    artifacts = pickle.load(file)

preds_df = artifacts['predictions_df']
item_info = artifacts['item_info']
user_item_matrix = artifacts['user_item_matrix']

# Hitung Popularity Baseline sebagai fallback
# (Produk yang paling banyak dibeli secara total)
popular_products = [3493621, 1543292, 1999183, 7425930, 2305378, 2236638, 2562037, 4968669, 6412383, 1494630]

@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/recommend/{customer_id}")
def get_recommendations(customer_id: int, top_n: int = 5):
    # Cek apakah pelanggan ada di database model kita
    if customer_id not in preds_df.index:
        # Fallback ke Popularity Baseline daripada 404
        results = []
        for prod_id in popular_products[:top_n]:
            if prod_id in item_info.index:
                cat = item_info.loc[prod_id, 'category']
                price = item_info.loc[prod_id, 'unit_price']
                results.append({
                    "product_id": int(prod_id),
                    "category": str(cat),
                    "price": float(price),
                    "confidence_score": 1.0,
                    "is_fallback": True
                })
        return {
            "customer_id": customer_id, 
            "message": "Customer not found in training data. Showing popular items instead.",
            "recommendations": results
        }

    user_predictions = preds_df.loc[customer_id]
    user_actual_history = user_item_matrix.loc[customer_id]

    # Filter produk yang sudah dibeli
    already_bought = user_actual_history[user_actual_history > 0].index.tolist()
    recommendations = user_predictions.drop(already_bought, errors='ignore').sort_values(ascending=False).head(top_n)

    # Format output (JSON)
    results = []
    for prod_id, score in recommendations.items():
        if prod_id in item_info.index:
            cat = item_info.loc[prod_id, 'category']
            price = item_info.loc[prod_id, 'unit_price']
            results.append({
                "product_id": int(prod_id),
                "category": str(cat),
                "price": float(price),
                "confidence_score": round(float(score), 4),
                "is_fallback": False
            })

    return {"customer_id": customer_id, "recommendations": results}

# Cara menjalankan server di terminal:
# uvicorn main:app --reload
