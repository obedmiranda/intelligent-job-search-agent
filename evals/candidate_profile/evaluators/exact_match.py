def evaluate_list(expected: list[str], actual: list[str]) -> dict:
    expected_set = set(expected)
    actual_set = set(actual)

    # Correctly extracted items
    true_positives = expected_set & actual_set

    # Extracted items not present in the ground truth
    false_positives = actual_set - expected_set

    # Expected items not extracted by the agent
    false_negatives = expected_set - actual_set

    tp = len(true_positives)
    fp = len(false_positives)
    fn = len(false_negatives)

    precision = tp / (tp + fp) if (tp + fp) > 0 else None
    recall = tp / (tp + fn) if (tp + fn) > 0 else None
    f1 = (2 * tp) / (2 * tp + fp + fn) if (2 * tp + fp + fn) > 0 else None

    result = {
        "true_positives": sorted(true_positives),
        "false_positives": sorted(false_positives),
        "false_negatives": sorted(false_negatives),
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "precision": precision,
        "recall": recall,
        "f1": f1
    }

    return result