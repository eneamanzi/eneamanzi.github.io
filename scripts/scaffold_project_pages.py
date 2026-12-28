#!/usr/bin/env python3
"""Keeps _projects/*.md in step with _data/cv/projects.json (a copy of
data/78-projects.json from the Curriculum-Vitae repo, already validated there).

- New project: creates its page.
- Existing page, matched by `cv_id`: refreshes title, description, importance
  and category, because a page header cannot read the data. The text is never
  touched: the CV parts are read by _includes/cv_project_*.liquid.

Run by the CI of the Curriculum-Vitae repo.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS_DIR = ROOT / "_projects"

NEW_PAGE = """---
layout: page
title:
description:
img:
importance:
category:
permalink: /projects/{id}/
cv_id: {id}
toc:
  sidebar: left
---

{{% include cv_project_course.liquid %}}

## Implementation

{{% include cv_project_highlights.liquid %}}
"""


def header_fields(project):
    # The theme prints the description as plain text: no **bold** or *italic*.
    plain = re.sub(r"\*+(.+?)\*+", r"\1", project["description"])
    return {
        "title": json.dumps(project["name"], ensure_ascii=False),
        "description": json.dumps(plain, ensure_ascii=False),
        "importance": project["importance"],
        "category": project["category"],
    }


def update(page, project):
    _, header, body = page.split("---\n", 2)
    for field, value in header_fields(project).items():
        header = re.sub(rf"^{field}:.*$", lambda _: f"{field}: {value}", header, flags=re.MULTILINE)
    return f"---\n{header}---\n{body}"


def main():
    projects = json.loads((ROOT / "_data" / "cv" / "projects.json").read_text(encoding="utf-8"))
    pages = {}
    for path in PROJECTS_DIR.glob("*.md"):
        match = re.search(r"^cv_id: *(\S+)", path.read_text(encoding="utf-8"), re.MULTILINE)
        if match:
            pages[match.group(1)] = path

    for project in projects:
        path = pages.pop(project["id"], None)
        old = path.read_text(encoding="utf-8") if path else NEW_PAGE.format(id=project["id"])
        new = update(old, project)
        if path is None or new != old:
            path = path or PROJECTS_DIR / f"{project['id']}.md"
            path.write_text(new, encoding="utf-8", newline="\n")
            print(f"Updated {path.name}")

    for path in pages.values():
        print(f"WARNING: {path.name} has no project in the CV data any more, delete it if not needed")


if __name__ == "__main__":
    main()
