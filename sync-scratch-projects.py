"""Update the gallery's embedded Scratch projects from the source CSV."""

import csv
import json
import re
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "Final-Prpject-Scratch-v2.csv"
HTML_PATH = ROOT / "index.html"
DATA_BLOCK = re.compile(
    r'(<script id="project-data" type="application/json">)(.*?)(</script>)',
    re.DOTALL,
)


def load_scratch_projects():
    projects = []
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            name = row["Nama Siswa"].strip()
            school = row["Asal Sekolah"].strip()
            project_url = row["Link Project"].strip()
            thumbnail = row["Thumbnail"].strip()
            thumbnail_url = urlsplit(thumbnail)
            if (
                not name
                or not school
                or not re.fullmatch(r"https://scratch\.mit\.edu/projects/[0-9]+/?", project_url)
                or thumbnail_url.scheme != "https"
                or not thumbnail_url.hostname
            ):
                raise ValueError(f"Data proyek Scratch tidak valid: {name!r}")
            projects.append({
                "title": name,
                "author": name,
                "school": school,
                "level": "SD",
                "scratchUrl": project_url,
                "thumbnail": thumbnail,
                "description": row["Deskripsi"].strip(),
            })
    if not projects:
        raise ValueError("CSV proyek Scratch kosong")
    return projects


def main():
    html = HTML_PATH.read_bytes().decode("utf-8")
    block = DATA_BLOCK.search(html)
    if block is None:
        raise ValueError("Blok project-data tidak ditemukan di index.html")

    projects = [project for project in json.loads(block[2]) if not project.get("scratchUrl")]
    projects.extend(load_scratch_projects())
    data = json.dumps(projects, ensure_ascii=False, indent=4)
    # Prevent HTML from interpreting a closing script tag inside JSON.
    data = data.replace("<", "\\u003c")
    newline = "\r\n" if "\r\n" in block[2] else "\n"
    content = (f"\n{data}\n    ").replace("\n", newline)
    updated = html[:block.start(2)] + content + html[block.end(2):]
    if updated != html:
        HTML_PATH.write_bytes(updated.encode("utf-8"))


if __name__ == "__main__":
    main()
