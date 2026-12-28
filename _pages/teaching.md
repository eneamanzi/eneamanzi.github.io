---
layout: page
permalink: /teaching/
title: Teaching
description: Teaching activities at the University of Milan.
nav: true
nav_order: 4
---

{% include cv_entries_style.liquid %}

## Tutoring Activities

The role of tutor includes:

- monitoring the course forum and answering students' questions;
- grading the assignments submitted by students and returning the evaluations;
- supporting the professors during synchronous online lectures on Microsoft Teams.

<!-- Courses from data/67-teaching.json in the Curriculum-Vitae repo: edit it there. The course is the part of `summary` before the first comma. -->

{% for job in site.data.cv.teaching %}
{% assign course = job.summary | split: ", " | first %}
{% assign degree = job.summary | remove_first: course | remove_first: ", " %}

<div class="cv-entry mt-4">
  <div class="cv-head">
    <h3>{{ course }}</h3>
    <span class="cv-muted">{% include cv_dates.liquid entry=job %}</span>
  </div>
  <p class="cv-muted">{{ job.position }}, {{ job.name }}</p>
  {% if degree != "" %}<p>{{ degree }}</p>{% endif %}
  {% for highlight in job.highlights %}
  {% assign line = highlight | markdownify | remove: "<p>" | remove: "</p>" %}
  <p>{% include people_links.liquid text=line %}</p>
  {% endfor %}
  {% for link in job.links %}
  <p><a href="{{ link.url }}">{{ link.label }}</a></p>
  {% endfor %}
</div>
{% endfor %}
