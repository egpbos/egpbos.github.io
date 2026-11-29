---
layout: page
title: Vibearium
permalink: /vibearium/
description: "Small tools and webapps Patrick Bos has vibe-coded, with a hand-drawn icon for each one: Allage, Timezone compare, RSE self-test, Coalitiestatengeneraal and ytsum."
---

Small tools and webapps I ~~built with a lot of AI assistance~~ vibe-coded, most of them to fix one annoyance I had.

Since AI did most of the coding work, I drew the illustrations. The colorized versions are made using FLUX.2-klein-4B. This page itself was also completely vibe-coded.

Some of these repos have no licence yet. If you want to reuse one, open an issue in the repo and I will probably add an open source licence.

<p class="vibearium-hint">Click titles for more.</p>

<section class="vibearium-grid">
  {% assign tools = site.vibearium | sort: 'order' %}
  {% for tool in tools %}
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
  {% endfor %}
</section>
