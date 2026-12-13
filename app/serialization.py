from dataclasses import asdict


def serialize_reports(reports):
    return [asdict(report) for report in reports]
