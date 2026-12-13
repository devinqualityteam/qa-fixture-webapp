def count_by_state(reports):
    counts = {"open": 0, "in_progress": 0, "resolved": 0}
    for report in reports:
        counts[report.state] += 1
    return counts
