---
layout: about
title: About Me
permalink: /

selected_papers: false # includes a list of papers marked as "selected={true}"
social: true # includes social icons at the bottom of the page

announcements:
  enabled: false # includes a list of news items
  scrollable: true # adds a vertical scroll bar if there are more than 3 news items
  limit: 5 # leave blank to include all the news in the `_news` folder

latest_posts:
  enabled: false
  scrollable: true # adds a vertical scroll bar if there are more than 3 new posts items
  limit: 3 # leave blank to include all the blog posts
---

<!-- Title, text and interests come from data/ in the Curriculum-Vitae repo: edit them there. -->

<!-- Photo box: written here and not in the header, because the header cannot read the CV data. -->
<div class="profile float-right">
  {% include figure.liquid loading="eager" path="assets/img/cv_pic_resized.png" class="img-fluid z-depth-1 rounded" sizes="(min-width: 930px) 270px, (min-width: 576px) 30vw, 95vw" alt="Enea Manzi" cache_bust=true %}
  <div class="more-info" style="font-family: inherit">
    <div><strong>{{ site.data.cv.personal.label }}</strong></div>
    <div><a href="https://sesar.di.unimi.it/">SESAR Lab</a></div>
    <div><a href="https://di.unimi.it/en">Department of Computer Science</a></div>
    <div><a href="https://www.unimi.it/en">University of Milan</a></div>
  </div>
</div>

{{ site.data.cv.personal.summary }}

## Research Interests

<ul>
  {% for interest in site.data.cv.interests %}
    <li>{{ interest }}</li>
  {% endfor %}
</ul>
