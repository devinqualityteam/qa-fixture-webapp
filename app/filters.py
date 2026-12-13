def filter_reports(reports, state="", trail=""):
    state = state.strip()
    trail = trail.strip()
    return [
        report
        for report in reports
        if (not state or report.state == state) and (not trail or report.trail == trail)
    ]
