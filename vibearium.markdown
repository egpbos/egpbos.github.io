---
layout: page
title: Vibearium
permalink: /vibearium/
description: "Small tools and webapps Patrick Bos has vibe-coded, with a hand-drawn icon for each one: Allage, Timezone compare, RSE self-test, Coalitiestatengeneraal and ytsum."
---

Small tools and webapps I vibe-coded, most of them to fix one annoyance I had.

Since AI did most of the coding work, I drew the illustrations. The colorized versions are made using FLUX.2-klein-4B. This page itself was also completely vibe-coded.

Some of these repos have no licence yet. If you want to reuse one, open an issue in the repo and I will probably add an open source licence.

<p class="vibearium-hint">Click titles for more.</p>

<section class="vibearium-grid">
  {% comment %}
  Newest update first. The dates live in _data/dates.json, so pair every slug
  with its last commit date and sort the pairs.
  {% endcomment %}
  {% assign pairs = "" %}
  {% for tool in site.vibearium %}
    {% assign dates = site.data.dates[tool.slug] %}
    {% if dates %}
      {% assign pairs = pairs | append: dates.last | append: "|" | append: tool.slug | append: "," %}
    {% endif %}
  {% endfor %}
  {% assign ordered = pairs | split: "," | sort | reverse %}
  {% for pair in ordered %}
    {% if pair %}
      {% assign slug = pair | split: "|" | last %}
      {% assign tool = site.vibearium | where: "slug", slug | first %}
      <article class="vibearium-card{% if tool.wide %} vibearium-card--wide{% endif %}">
        <div class="vibearium-figure">
          <img src="{{ tool.drawing }}" alt="{{ tool.alt }}">
          <img class="coloured" src="{{ tool.coloured }}" alt="" aria-hidden="true">
        </div>
        <div>
          <h3><a href="{{ tool.url }}">{{ tool.title }}</a></h3>
          <p>{{ tool.description }}</p>
          <p class="credit">
            {% include vibearium-links.html tool_url=tool.tool_url repo=tool.repo slug=tool.slug %}
          </p>
        </div>
      </article>
    {% endif %}
  {% endfor %}
</section>
