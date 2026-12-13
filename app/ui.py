from pathlib import Path


def render_board():
    return Path(__file__).with_name("board.html").read_text(encoding="utf-8")
