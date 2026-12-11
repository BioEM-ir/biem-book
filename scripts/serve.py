"""Serve the built site under the same base path used by the build."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


PUBLIC = Path(__file__).resolve().parents[1] / "_build" / "academy"


class PagesHandler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript"}

    def __init__(self, *args, base="", quiet=False, public=PUBLIC):
        self.base = base
        self.quiet = quiet
        super().__init__(*args, directory=public)

    def send_head(self):
        path = urlsplit(self.path).path
        if self.base and not (path == self.base or path.startswith(f"{self.base}/")):
            self.send_error(404)
            return None
        return super().send_head()

    def translate_path(self, path):
        return super().translate_path(path[len(self.base):] or "/")

    def log_message(self, fmt, *args):
        if not self.quiet:
            super().log_message(fmt, *args)


def create_server(base, port=0, quiet=False, public=PUBLIC):
    return ThreadingHTTPServer(("127.0.0.1", port), partial(PagesHandler, base=base, quiet=quiet, public=public))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--lesson-preview", action="store_true", help="Serve the unpublished Lesson 1.1 export")
    args = parser.parse_args()
    base = args.base_url.rstrip("/")
    directory = PUBLIC.with_name("lesson-1-1-preview") if args.lesson_preview else PUBLIC
    if not (directory / "index.html").is_file():
        parser.error("Build the academy before starting the preview")
    with create_server(base, args.port, public=directory) as server:
        print(f"Preview http://127.0.0.1:{server.server_port}{base}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
