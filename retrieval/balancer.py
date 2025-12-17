def is_job_solution(name):
    return "solution" in name.lower()


def is_behavioral(name):
    keywords = [
        "personality",
        "behavior",
        "professional",
        "collaboration",
        "communication"
    ]
    return any(k in name.lower() for k in keywords)


def balance_results(candidates, query, max_results=10):
    query_lower = query.lower()

    technical = []
    behavioral = []

    for c in candidates:
        name = c["assessment_name"]

        
        if is_job_solution(name):
            continue


        if is_behavioral(name):
            behavioral.append(c)
        else:
            technical.append(c)

    final = []

    if "collaborate" in query_lower or "stakeholder" in query_lower:
        tech_quota = max_results // 2
        beh_quota = max_results // 2

        final.extend(technical[:tech_quota])
        final.extend(behavioral[:beh_quota])

       
        if len(final) < max_results:
            remaining = max_results - len(final)
            final.extend(technical[tech_quota:tech_quota + remaining])
    else:
        final = technical[:max_results]

    return final[:max_results]