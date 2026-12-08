---
layout: page
title: Data-Driven CV with LaTeX, Lua & GitHub Actions
description: CV and cover letter generated from a single validated JSON source with LaTeX and Lua, published automatically, with ready-made variants such as an anonymous CV.
subtitle: "LaTeX · Lua · Python · GitHub Actions"
img:
importance: 2
category: Personal
permalink: /projects/cv-automation/
pretty_table: true
toc:
  sidebar: left
---

A system that turns one set of JSON files into a Curriculum Vitae, an anonymous variant of it, a cover letter, and the content of this website's `/cv/` and `/publications/` pages. Built on **LaTeX** with the `moderncv` class, but rethought from the inside: content is fully separated from presentation, checked before anything is built, and published by a pipeline with no manual steps.

## The Problem It Solves

A CV lives in several places at once: the PDF, a web page, a publications list, sometimes a LinkedIn profile. Kept by hand, each copy drifts away from the others. And a CV is rarely one document: an office asks for a version without photo and phone number, an application wants only a page, a new paper has to appear in three places. This project keeps every fact in a single place and derives everything else from it.

## How It Works

### Single Source of Truth

Everything lives under `data/`, one JSON file per domain: personal details, education, work, research, projects, publications, presentations, training, languages, skills. Free text uses lightweight Markdown (`**bold**`, `*italic*`) instead of raw LaTeX, and a paper's citation is a plain `.bib` file pasted as-is from the publisher. A presentation refers to its paper by id, so the title is written once.

### An Error System for the Data

Before anything is built, `scripts/validate_data.py` checks every file against rules written with **Pydantic** (the same idea as type checking, applied to data): unknown fields (typos), missing required fields, wrong date formats, impossible dates, end dates before start dates, unpaired Markdown markers, ids that do not match, a presentation pointing to a paper that does not exist. It reports all problems at once, each with file and position. The rules also generate JSON Schemas, so VS Code underlines mistakes and completes field names while typing, and saving a file with Ctrl+S validates first and compiles only if the data is valid.

### The Lua ↔ LaTeX Bridge

`commons/lua_data_loader.tex` contains a **Lua** script that runs inside **LuaLaTeX** during compilation: it reads the JSON, converts the Markdown emphasis to LaTeX and prints each section. It also registers the JSON files as dependencies, so editing a data file is enough to rebuild the PDF. It is not a static template, it is code that runs at compile time.

### Hide Anything, Build Variants

The data is always written in full; only what is printed changes. Any entry can carry `"hidden": true` (never printed) or `"hideIn": ["anonymous"]` (left out of that variant only), and the header details (photo, phone, email, address, website, profiles) can be hidden per variant the same way. A variant is a three-line `cv_<name>.tex` file that selects it: compiling `cv_anonymous.tex` gives a CV without photo and contact details, from exactly the same data.

### The Python ↔ Website Bridge

`scripts/build_website.py` reads the same validated data and produces the three files this website consumes: `resume.json` in [JSON Resume](https://jsonresume.org/) format for the `/cv/` page (extended with Research and Presentations sections), `socials.yml` for the contact links, and `papers.bib` for the `/publications/` page, where each paper also gets a note such as "Oral presentation at ...". The page shows the same sections, titles and order as the PDF.

### CI/CD Pipeline

One **GitHub Actions** workflow runs on every push:

1. validates the data, and stops here if it is invalid;
2. compiles every `cv*.tex` and the cover letter in a pinned `texlive/texlive` Docker image, so the CI uses the same TeX Live as the local machine;
3. generates the website files;
4. publishes all the PDFs to the `pdf-release` branch and pushes the CV, `resume.json`, `socials.yml` and `papers.bib` to this website's repository in a single commit.

On a pull request it only checks, it never publishes.

```
data/*.json ──► validation (Pydantic) ──┬──► lua_data_loader.tex ──► LuaLaTeX ──► cv.pdf, cv_anonymous.pdf, cover_letter.pdf
                                        │                                                  │
                                        └──► build_website.py ──► resume.json, papers.bib  │
                                                                          │                │
                                                       GitHub Actions: pdf-release branch + eneamanzi.github.io
```

## Generated Documents

| Document                 | Description                                        |
| ------------------------ | -------------------------------------------------- |
| `cv.pdf`                 | Full Curriculum Vitae                              |
| `cv_anonymous.pdf`       | Same CV without photo and contact details          |
| `cover_letter.pdf`       | Cover letter, sharing the header data              |
| `/cv/`, `/publications/` | This website's pages, generated from the same data |

## Tech Stack

- **Markup language:** LaTeX (`moderncv`)
- **Compilation engine:** LuaLaTeX
- **Scripting:** Lua (inside LaTeX), Python (validation and website files)
- **Data format:** JSON, BibTeX for citations
- **Validation:** Pydantic, JSON Schema, mypy
- **Automation:** GitHub Actions, Docker (`texlive/texlive`)
- **Build tool:** `latexmk`

[View on GitHub](https://github.com/eneamanzi/Curriculum-Vitae)
