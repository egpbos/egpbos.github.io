---
layout: page
title: Timezone compare
slug: timezone-compare
order: 2
drawing: /assets/vibearium/timezone-compare-drawing.webp
coloured: /assets/vibearium/timezone-compare-coloured.webp
alt: "Hand drawing of two clock faces, one labelled Paris and one labelled Acapulco, with a step line of the year below"
description: "Shows what a time is in several time zones at once, so a meeting across countries does not land at 3 a.m. for someone."
tool_url: https://egpbos.nl/timezone-compare/
repo: egpbos/timezone-compare
story: "When I started my current job, my agenda quickly filled up with cross-continental meetings from both the ALMA and PROTEUS collaborations. Shifting meeting times turned out to be a big conversation starter. I found my puny human working memory did not suffice to keep track of such conversations, so I made this tool to visualize the situation."
---

<figure class="vibearium-drawing">
  <img src="{{ page.drawing }}" alt="{{ page.alt }}" width="180">
  <figcaption>The drawing, my prompt for the model</figcaption>
</figure>

{{ page.description }}

## Why I built it

{{ page.story }}

<figure class="vibearium-result">
  <img src="{{ page.coloured }}" alt="The drawing redrawn in flat colour" width="180">
  <figcaption>The result, coloured by FLUX.2-klein-4B</figcaption>
</figure>

<p class="vibearium-links">{% include vibearium-links.html tool_url=page.tool_url repo=page.repo slug=page.slug %}</p>
