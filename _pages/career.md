---
layout: page
title: Academic Career
permalink: /career/
description: "My education and research experience. Open a degree to see its exams."
nav: true
nav_order: 6
pretty_table: true
_styles: >
  table[data-toggle="table"] tbody tr:nth-child(even):not(:hover) {
    background-color: color-mix(in srgb, var(--global-divider-color) 35%, transparent);
  }
  .table-responsive {
    margin: 1.1rem 0 1.4rem;
  }
  .table-responsive .af-table-shell {
    margin: 0;
  }
  table[data-toggle="table"] {
    table-layout: fixed;
  }
---

{% include cv_entries_style.liquid %}

<!-- Degrees and research come from data/ in the Curriculum-Vitae repo: edit them there. Exams are in _data/uni-career.yml. -->

## Education

{% for edu in site.data.cv.education %}
{% assign record = site.data["uni-career"] | where: "degree", edu.studyType | first %}

<div class="cv-entry">
  <div class="cv-head">
    <h3>{{ edu.studyType }} in {{ edu.area }}</h3>
    <span class="cv-muted">{% include cv_dates.liquid entry=edu %}</span>
  </div>
  <p class="cv-muted">{{ edu.institution }}</p>
  {% if edu.details %}<p>{{ edu.details | markdownify | remove: "<p>" | remove: "</p>" }}</p>{% endif %}
  {% if edu.score %}<p>{{ edu.score }}</p>{% endif %}
  {% if edu.thesis %}
  <p><strong>{% if edu.endDate %}Thesis{% else %}Research topic{% endif %}:</strong> <em>{{ edu.thesis.title }}</em></p>
  <p><strong>Supervisors:</strong> {% include people_links.liquid text=edu.thesis.supervisors %}</p>
  {% endif %}
  {% if record %}
  <details>
    <summary>Show exams (weighted average {{ record.average }}, {{ record.cfu }} CFU)</summary>
    <div class="table-responsive">
      <table data-toggle="table">
        <thead>
          <tr>
            <th data-field="course" data-sortable="true" style="width: 55%;">Course</th>
            <th data-field="grade" data-sortable="true" data-align="center" data-halign="center" style="width: 15%;">Grade</th>
            <th data-field="cfu" data-sortable="true" data-align="center" data-halign="center" style="width: 10%;">CFU</th>
            <th data-field="date" data-sortable="true" data-align="center" data-halign="center" style="width: 20%;">Date</th>
          </tr>
        </thead>
        <tbody>
          {% for exam in record.exams %}
          {% assign d = exam.date | split: "-" %}
          <tr>
            <td>{{ exam.name }}</td>
            <td>{{ exam.grade }}</td>
            <td>{{ exam.cfu }}</td>
            <td>{{ d[2] }}-{{ d[1] }}-{{ d[0] }}</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
  </details>
  {% endif %}
</div>
{% endfor %}

## Research Experience

{% for job in site.data.cv.research %}

<div class="cv-entry">
  <div class="cv-head">
    <h3>{{ job.position }}</h3>
    <span class="cv-muted">{% include cv_dates.liquid entry=job %}</span>
  </div>
  <p class="cv-muted">{{ job.name }}</p>
  <details>
    <summary>Show details</summary>
    <ul>
      {% for highlight in job.highlights %}
      <li>{{ highlight | markdownify | remove: "<p>" | remove: "</p>" }}</li>
      {% endfor %}
    </ul>
  </details>
</div>
{% endfor %}
