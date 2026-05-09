# ⚡ AI Product Recommendation System

A production-ready AI-powered product recommendation engine built with **Collaborative Filtering (SVD)** and served through a high-performance **FastAPI** backend with a fully interactive premium web dashboard.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 🎯 **Personalized Recommendations** | Matrix Factorization (SVD) predicts product affinity from customer purchase history |
| 🛡️ **Cold-Start Fallback** | New/unknown customers receive popular product recommendations instead of errors |
| 📊 **Interactive Analytics** | Category distribution chart + confidence score bar chart rendered client-side |
| 🔍 **Smart Filtering** | Filter results by category and price range in real-time |
| 🕒 **Search History** | Recent customer IDs saved to browser localStorage for quick access |
| 🎛️ **Adjustable Results** | Slider to control number of recommendations (3–10) |
| ↕️ **Flexible Sorting** | Sort by confidence score, price ascending, or price descending |
| ⚡ **High-Performance API** | FastAPI + Uvicorn for low-latency async responses |

---

## 🛠️ Tech Stack

### Backend
- **Python 3.12**
- **FastAPI** — REST API framework
- **Uvicorn** — ASGI server

### Data Science
- **Pandas** — Data manipulation
- **NumPy** — Numerical computing
- **Scikit-learn** — SVD / matrix factorization model

### Frontend
- **HTML5 / CSS3 / Vanilla JavaScript** — Zero-dependency interactive dashboard
- **Chart.js** (CDN) — Client-side analytics charts

---

## 📂 Project Structure

```
Product Recommendation System/
├── main.py                              # FastAPI app (API + serves UI)
├── index.html                           # Premium interactive dashboard
├── recsys_model.pkl                     # Trained model artifacts
├── customers.csv                        # Customer dataset
├── orders.csv                           # Orders / transaction dataset
├── Product_Recommendation_System.ipynb  # Full data science notebook (EDA, training, evaluation)
└── requirements.txt                     # Python dependencies
```

---

## ⚙️ Installation & Setup

### 1. Install Dependencies

```bash
py -3.12 -m pip install -r requirements.txt
```

### 2. Run the Server

```bash
py -3.12 -m uvicorn main:app --reload
```

### 3. Open the Dashboard

Navigate to **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser.

---

## 📡 API Endpoints

### `GET /`
Serves the interactive web dashboard (`index.html`).

### `GET /recommend/{customer_id}`
Returns personalized product recommendations for a given customer.

**Parameters:**

| Param | Type | Default | Description |
|---|---|---|---|
| `customer_id` | `int` | *(required)* | The customer ID to get recommendations for |
| `top_n` | `int` | `5` | Number of recommendations to return (query param) |

**Example Request:**
```
GET /recommend/10076758?top_n=5
```

**Example Response (Known Customer):**
```json
{
  "customer_id": 10076758,
  "recommendations": [
    {
      "product_id": 3493621,
      "category": "Electronics",
      "price": 149.99,
      "confidence_score": 0.8724,
      "is_fallback": false
    }
  ]
}
```

**Example Response (Unknown Customer — Fallback):**
```json
{
  "customer_id": 99999999,
  "message": "Customer not found in training data. Showing popular items instead.",
  "recommendations": [...]
}
```

### `GET /docs`
Interactive Swagger UI for API exploration.

### `GET /redoc`
ReDoc API documentation.

---

## 🧪 Test Customer IDs

| Customer ID | Type | Expected Behavior |
|---|---|---|
| `10076758` | Existing | Personalized SVD recommendations |
| `11250299` | Existing | Personalized SVD recommendations |
| `46913810` | Existing | Personalized SVD recommendations |
| `99999999` | Unknown | Popularity-based fallback |

---

## 🗺️ How It Works

```
Customer ID
    │
    ▼
┌─────────────────────────────┐
│  Is customer in training    │
│  data?                      │
└─────────────────────────────┘
    │                │
   YES               NO
    │                │
    ▼                ▼
SVD Predictions   Popular Products
(personalized)    (fallback)
    │                │
    └────────┬───────┘
             ▼
   Filter already-bought items
             │
             ▼
   Return top-N recommendations
```

---

*Developed as a high-performance recommendation solution for modern e-commerce platforms.*
