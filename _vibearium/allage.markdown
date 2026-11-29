---
layout: page
title: Allage
slug: allage
order: 1
drawing: /assets/vibearium/allage-drawing.webp
coloured: /assets/vibearium/allage-coloured.webp
alt: "Pencil drawing of a layered cake with one lit candle and two planets"
description: "Adds up the ages of everyone in a group and finds the group age anniversaries. Handy for a shared birthday cake."
tool_url: https://egpbos.nl/allage/
repo: egpbos/allage
story: "My wife figured out that our and the kids' ages added up to exactly 100 years on a holiday. I generalized the concept until all meaning was lost and then generalized it some more so that any group of people can find an anniversary on any day they like (provided they aren't tied to Earth)."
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
