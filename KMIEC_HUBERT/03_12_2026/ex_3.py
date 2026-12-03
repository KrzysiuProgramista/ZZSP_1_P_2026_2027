def normalize_scores(scores):
    result = []
    for score in scores:
        if score < 0:
            continue
        elif score > 100:
            result.append(100)
        else:
            result.append(score)
    return result

scores = [-1, -2, 105, 80]
print(normalize_scores(scores))
print(normalize_scores([]))
print(normalize_scores([10, 50]))
print(normalize_scores([-1, 101]))
