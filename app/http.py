import json


def respond(start_response, status, content_type, body):
    start_response(status, [("Content-Type", content_type), ("Content-Length", str(len(body)))])
    return [body]


def json_response(start_response, status, value):
    return respond(
        start_response, status, "application/json; charset=utf-8", json.dumps(value).encode()
    )
