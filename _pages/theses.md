---
published: false # hidden: remove this line to show the page
layout: page
permalink: /theses/
title: Theses
description: Theses I supervise at the University of Milan.
nav: true
nav_order: 5
---

{% include cv_entries_style.liquid %}

<!-- Text from data/68-supervision.json in the Curriculum-Vitae repo: edit it there. Each `group` is a section. -->

{% assign group = "" %}
{% for thesis in site.data.cv.supervision %}
{% if thesis.group != group %}
{% assign group = thesis.group %}

<h2 id="{{ group | slugify }}">{{ group }}</h2>
{% endif %}

<div class="cv-entry">
  <div class="cv-head">
    <div>{{ thesis.text | markdownify | remove: "<p>" | remove: "</p>" }}</div>
    <span class="cv-muted">{{ thesis.date | default: "In progress" }}</span>
  </div>
  {% if thesis.details %}<p class="cv-muted">{% include people_links.liquid text=thesis.details %}</p>{% endif %}
</div>
{% endfor %}
