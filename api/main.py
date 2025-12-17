from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

from retrieval.retriever import retrieve_candidates
from retrieval.balancer import balance_results

app = FastAPI(title="SHL GenAI Assessment Recommender")


# ---------- Request / Response Schemas ----------

class RecommendRequest(BaseModel):
    query: str


class Assessment(BaseModel):
    assessment_name: str
    assessment_url: str


class RecommendResponse(BaseModel):
    recommendations: List[Assessment]


# ---------- Health Endpoint ----------

@app.get("/health")
def health_check():
    return {"status": "ok"}


# ---------- Recommendation Endpoint ----------

@app.post("/recommend", response_model=RecommendResponse)
def recommend_assessments(req: RecommendRequest):
    if not req.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    # Step 1: Retrieve candidates
    candidates = retrieve_candidates(req.query, top_k=30)

    if not candidates:
        return {"recommendations": []}

    # Step 2: Balance & filter
    final_results = balance_results(candidates, req.query, max_results=10)

    # Step 3: Format response
    recommendations = [
        {
            "assessment_name": r["assessment_name"],
            "assessment_url": r["assessment_url"]
        }
        for r in final_results
    ]

    return {"recommendations": recommendations}