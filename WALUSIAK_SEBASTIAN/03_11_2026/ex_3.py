def normalize_scores(scores):
    result = []
    for score in scores:
        if score < 0:
            continue
        elif score > 100:
            score = 100
        result.append(score)
    return result


scores = [-1, -2, 105, 80]
print(normalize_scores(scores))
# expected: [100, 80]
