
from collections import defaultdict

def score_assessment(responses, questions):
    domain_totals = defaultdict(float)
    domain_counts = defaultdict(int)

    for q in questions:
        qid = q["id"]
        domain = q["domain"]
        weight = q.get("weight", 1)

        value = responses.get(qid, 0)
        domain_totals[domain] += value * weight
        domain_counts[domain] += weight

    domain_scores = {
        d: domain_totals[d] / domain_counts[d]
        for d in domain_totals
    }

    overall_score = sum(domain_scores.values()) / len(domain_scores)

    recommendations = []
    for d, s in domain_scores.items():
        if s < 2:
            recommendations.append(f"Immediate governance controls required in {d}")
        elif s < 3.5:
            recommendations.append(f"Strengthen governance processes in {d}")
        else:
            recommendations.append(f"{d} governance is maturing")

    return {
        "overall_score": overall_score,
        "domain_scores": domain_scores,
        "recommendations": recommendations
    }
def score_from_auto_evaluation(auto_scores):
    domain_scores = auto_scores
    overall_score = sum(domain_scores.values()) / len(domain_scores)

    recommendations = []
    for domain, score in domain_scores.items():
        if score < 2:
            recommendations.append(f"Immediate remediation required in {domain}")
        elif score < 3.5:
            recommendations.append(f"Strengthen controls and operating processes in {domain}")
        else:
            recommendations.append(f"{domain} demonstrates relatively mature governance signals")

    return {
        "overall_score": overall_score,
        "domain_scores": domain_scores,
        "recommendations": recommendations,
    }