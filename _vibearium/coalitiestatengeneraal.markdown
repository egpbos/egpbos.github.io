---
layout: page
title: Coalitiestatengeneraal
slug: coalitiestatengeneraal
order: 4
drawing: /assets/vibearium/coalitiestatengeneraal-drawing.webp
coloured: /assets/vibearium/coalitiestatengeneraal-coloured.webp
alt: "Hand drawing of a circle split in two halves, 76 in the top half and 38 in the bottom half"
description: "Works out which coalitions are possible for the Dutch parliament, with both chambers counted."
tool_url: https://egpbos.nl/coalitiestatengeneraal/
repo: egpbos/coalitiestatengeneraal
story: "I wanted to try the WebAssembly build of Voila, which runs a Jupyter notebook in the browser without a server, which is just awesome technology that I hadn't had a good excuse to try out for. Then along came some elections and I was reminded of my usual irk that no journalist in campaign times looking at the polls ever considers that we have two houses and that a majority in one house is pointless without a majority in the other one as well, and since the elections for both houses are never at the same time, this kinda matters. So, 1 + 1 = 2. Epilogue: after creating this, I guess some people saw it and were like \"let's not do any majorities at all anymore, that'll show this guy!\" (we have a minority government now). Oh well!"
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
