"""Run the existing History IAL browser reader on Linux."""
import argparse
import html
import importlib.util
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path, PureWindowsPath
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
READER = ROOT / "99 Project Records/Working files/start-here-browser-20261107/serve_study.py"
WINDOWS_ROOT = PureWindowsPath("C:/Users/chinu/Documents/Codex/History IAL")
ARCHIVE = "90 Previous Versions"
RECORDS = "99 Project Records"
HANDOVER = RECORDS + "/Shared Handover"
WORK = RECORDS + "/Working files"
MOVE_PLAN = WORK + "/folder-organisation-2026-11-07/move-plan.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int)
    parser.add_argument("--preview-origin", help="Exact HTTPS origin of an owner-authenticated Codex HTTP preview.")
    args = parser.parse_args()
    origin = urlsplit(args.preview_origin or "")
    if args.preview_origin and not (
        origin.scheme == "https" and origin.hostname and origin.hostname.endswith("--preview.chatgpt.site")
        and origin.netloc == origin.hostname and origin.path in ("", "/") and not origin.query and not origin.fragment
    ):
        parser.error("Use the HTTPS origin from this cloud environment's authenticated HTTP preview settings.")
    if not READER.is_file():
        parser.exit(1, f"The original course reader is missing: {READER}\n")
    spec = importlib.util.spec_from_file_location("history_course_reader", READER)
    reader = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(reader)

    original_url = reader.browser_url
    old_britain = WINDOWS_ROOT.parents[1] / "Codex Archives/History IAL - old Britain - 2026-11-05"
    original_mounts = {WINDOWS_ROOT: ROOT, old_britain: reader.MOUNTS["old-britain"]}

    def portable_url(path):
        windows_path = PureWindowsPath(path)
        for original, destination in original_mounts.items():
            if windows_path.is_relative_to(original):
                path = destination.joinpath(*windows_path.relative_to(original).parts)
                break
        return original_url(path)

    reader.browser_url = portable_url
    reader.PORT = args.port or (3000 if args.preview_origin else reader.PORT)
    local_host = f"127.0.0.1:{reader.PORT}"
    reader.ORIGIN = f"http://{local_host}"
    if not args.preview_origin:
        print(f"Local course reader listening on {local_host}. Use the dashboard address in README.md.", flush=True)
        ThreadingHTTPServer(("127.0.0.1", reader.PORT), reader.Handler).serve_forever()
        return

    reader.BASE = "/course/"
    allowed_hosts = {local_host, f"localhost:{reader.PORT}", origin.netloc}
    allowed_origins = {f"http://{local_host}", f"http://localhost:{reader.PORT}", f"https://{origin.netloc}"}
    study_dirs = {p.name for p in ROOT.iterdir() if p.is_dir() and p.name[:3] in {f"{i:02} " for i in range(9)}}
    published_files = {
        *reader.NAVIGATION_PAGES, ARCHIVE + "/00 Archive index.html", RECORDS + "/00 Project records.html",
        HANDOVER + "/HANDOVER.md", HANDOVER + "/CURRENT-STATUS.md", MOVE_PLAN,
    }
    archive_dirs = [ROOT / ARCHIVE / name for name in ("Earlier start pages", "Older recall notes", "Russia - earlier booklets (before the 13-chapter course)")]
    # The course index links to these directories. List just their reviewed public entries.
    index_dirs = {
        HANDOVER: [HANDOVER + "/HANDOVER.md", HANDOVER + "/CURRENT-STATUS.md"],
        WORK: [MOVE_PLAN],
    }

    class Preview(reader.Handler):
        def serve(self, body):
            if self.headers.get("Host") not in allowed_hosts or self.headers.get("Origin") not in (None, *allowed_origins):
                return self.reply(403, b"Use the authenticated course preview.", "text/plain", body)
            path = unquote(urlsplit(self.path).path)
            if path == "/":
                return self.reply(302, b"", body=body, extra={"Location": reader.BASE})
            if not path.startswith(reader.BASE):
                return self.reply(404, b"Not found.", "text/plain", body)
            rest = path[len(reader.BASE):]
            mount, _, tail = rest.partition("/")
            if "\\" in rest or ":" in rest or any(part.startswith(".") for part in rest.split("/")):
                return self.reply(404, b"Not found.", "text/plain", body)
            if mount == "files":
                parts = Path(tail).parts
                rel = "/".join(parts)
                target = (ROOT / rel).resolve()
                if target != ROOT / rel:
                    return self.reply(404, b"Not found.", "text/plain", body)
                if rel in index_dirs:
                    rows = "".join(
                        f'<li><a href="{html.escape(portable_url(ROOT / f))}">{html.escape(Path(f).name)}</a></li>'
                        for f in index_dirs[rel] if (ROOT / f).is_file()
                    )
                    return self.reply(200, reader.page(Path(rel).name, f"<ul>{rows}</ul>"), body=body)
                allowed = rel in published_files or (parts and parts[0] in study_dirs) or any(
                    target.is_relative_to(directory) for directory in archive_dirs
                )
                if not allowed:
                    return self.reply(404, b"Outside the study preview.", "text/plain", body)
            elif mount in ("reader-assets", "pdfjs"):
                asset = reader.MOUNTS[mount] / tail
                if not asset.is_file() or asset.resolve() != asset:
                    return self.reply(404, b"Not found.", "text/plain", body)
            elif rest not in ("", "health"):
                return self.reply(404, b"Outside the study preview.", "text/plain", body)
            # The original reader validates its local Host and Origin. Only normalize
            # these after checking the actual request against the configured preview.
            self.headers.replace_header("Host", local_host)
            if self.headers.get("Origin"):
                self.headers.replace_header("Origin", reader.ORIGIN)
            super().serve(body)

    print(f"Serving History IAL on authenticated preview port {reader.PORT}.", flush=True)
    ThreadingHTTPServer(("0.0.0.0", reader.PORT), Preview).serve_forever()


if __name__ == "__main__":
    main()
