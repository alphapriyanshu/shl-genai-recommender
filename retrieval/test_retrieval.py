from retriever import retrieve_candidates
from balancer import balance_results

query = "Looking for a Java developer who can collaborate with business teams"

candidates = retrieve_candidates(query)
final = balance_results(candidates, query)

for i, r in enumerate(final, 1):
    print(i, r["assessment_name"], "-", r["assessment_url"])