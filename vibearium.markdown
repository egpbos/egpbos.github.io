---
layout: page
title: Vibearium
permalink: /vibearium/
description: "Small tools and webapps Patrick Bos has vibe-coded, with a hand-drawn icon for each one: Allage, Timezone compare, RSE self-test, Coalitiestatengeneraal and ytsum."
---

Small tools and webapps I ~~built with a lot of AI assistance~~ vibe-coded, most of them to fix one annoyance I had.

Since AI did most of the coding work, I drew the illustrations. The colorized versions are made using FLUX.2-klein-4B. This page itself was also completely vibe-coded.

Some of these repos have no licence yet. If you want to reuse one, open an issue in the repo and I will probably add an open source licence.

<section class="vibearium-grid">
  {% for tool in site.data.vibearium %}
    {% assign dates = site.data.dates[tool.slug] %}
    <article class="vibearium-card{% if tool.wide %} vibearium-card--wide{% endif %}">
      <div class="vibearium-figure">
        <img src="/assets/vibearium/{{ tool.slug }}-drawing.webp" alt="{{ tool.alt }}">
        <img class="coloured" src="/assets/vibearium/{{ tool.slug }}-coloured.webp" alt="" aria-hidden="true">
      </div>
      <div>
        <h3>{% if tool.url %}<a href="{{ tool.url }}">{{ tool.name }}</a>{% else %}<a href="https://github.com/{{ tool.repo }}">{{ tool.name }}</a>{% endif %}</h3>
        <p>{{ tool.description }}</p>
        <p class="credit">
          {% if tool.url %}<a href="{{ tool.url }}">Open</a> &middot; {% endif %}<a href="https://github.com/{{ tool.repo }}">Source</a>
          {% if dates %}
            {% assign first_month = dates.first | date: "%Y-%m" %}
            {% assign last_month = dates.last | date: "%Y-%m" %}
            &middot;
            {% if first_month == last_month %}
              {{ dates.last | date: "%B %Y" }}
            {% else %}
              since {{ dates.first | date: "%B %Y" }}, updated {{ dates.last | date: "%B %Y" }}
            {% endif %}
          {% endif %}
        </p>
        {% if tool.context and tool.context != "" %}
          <details class="vibearium-context">
            <summary>Why I built it</summary>
            <p>{{ tool.context }}</p>
          </details>
        {% endif %}
      </div>
    </article>
  {% endfor %}
</section>
