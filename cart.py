def gini_impurity(groups: list[list], classes: list) -> float:
    total_instances = sum(len(g) for g in groups)
    gini = 0.0
    for group in groups:
        size = len(group)
        if size == 0: continue
        score = sum((group.count(c)/size)**2 for c in classes)
        gini += (1.0 - score) * (size / total_instances)
    return gini
