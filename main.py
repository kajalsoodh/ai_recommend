import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="NeoVogue AI Recommendation Engine")

# CORS Setup for frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# AI Recommendation Matrix (Knowledge Base)
RECOMMENDATION_DATABASE = {
    "black_shirt": [
        {"name": "Beige Chinos", "price": "₹1,499", "img": "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=300"},
        {"name": "Silver Metallic Watch", "price": "₹2,999", "img": "https://images.unsplash.com/photo-1522312346375-d1a52e2b99b3?w=300"},
        {"name": "White Minimalist Sneakers", "price": "₹1,999", "img": "https://images.unsplash.com/photo-1549298916-b41d501d3772?w=300"}
    ],
    "floral_dress": [
        {"name": "Denim Jacket", "price": "₹2,499", "img": "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=300"},
        {"name": "Strappy Sandals", "price": "₹1,299", "img": "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=300"},
        {"name": "Boho Sling Bag", "price": "₹999", "img": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=300"}
    ],
    "formal_suit": [
        {"name": "Silk Silk Tie", "price": "₹799", "img": "https://images.unsplash.com/photo-1589756823695-278bc923f962?w=300"},
        {"name": "Oxford Leather Shoes", "price": "₹3,499", "img": "https://images.unsplash.com/photo-1533867617858-e7b97e060509?w=300"},
        {"name": "Premium Leather Belt", "price": "₹1,199", "img": "https://images.unsplash.com/photo-1624222247344-550fb8ef558d?w=300"}
    ]
}

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

# 🧠 AI RECOMMENDATION ENDPOINT
@app.get("/api/recommend/{item_id}")
async def get_recommendation(item_id: str):
    # AI checks for matching items in database
    recommendations = RECOMMENDATION_DATABASE.get(item_id.lower())
    if not recommendations:
        # Default safety fallback if item not found
        return {"status": "success", "data": RECOMMENDATION_DATABASE["black_shirt"]}
    
    return {"status": "success", "data": recommendations}