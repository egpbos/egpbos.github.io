---
layout: page
title: RSE self-test
slug: rse-selftest
order: 3
drawing: /assets/vibearium/rse-selftest-drawing.webp
coloured: /assets/vibearium/rse-selftest-coloured.webp
alt: "Hand drawing of the line if coder and researcher, return, with a rocket"
description: "Asks whether you are already a research software engineer, and suggests what to work on next."
tool_url: https://egpbos.nl/rseselftest/
repo: egpbos/rseselftest
story: "I wanted to introduce myself to my new colleagues at Kapteyn and explain to them what my job as an RSE actually is and why that matters to them. Astronomers can be considered RSEs themselves in many cases. I built this little self-test tool to show that to them, because Menti didn't allow me to do multiple questions."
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
