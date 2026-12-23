"""Compare two data readiness assumptions for the manufacturing energy case."""
from ai_value_index import score

ratings = {
    "Financial impact": 3,
    "Implementation complexity": 2,
    "Data readiness": 3,
    "Time to value": 2,
    "Regulatory risk": 1,
    "Scalability": 2,
}
baseline = score(ratings)
stressed = score({**ratings, "Data readiness": 2})
print("Original", baseline.score, baseline.contributions)
print("After lowering readiness", stressed.score)
