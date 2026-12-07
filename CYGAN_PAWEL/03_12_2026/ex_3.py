def normalize_scores(scores):
    result = []                         # poprawa
    for score in scores:
        if score < 0:
            continue                    # poprawa
        elif score > 100:
            score = 100
        result.append(score)            # poprawa
    return result                       # poprawsa
scores = [-1, -2, 105, 80]
print(normalize_scores(scores))   # [100, 80]
