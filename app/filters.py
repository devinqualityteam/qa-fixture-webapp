def filter_reports(reports, state="", trail=""):
    return [
        report
        for report in reports
        if (not state or report.state == state) and (not trail or report.trail == trail)
    ]
