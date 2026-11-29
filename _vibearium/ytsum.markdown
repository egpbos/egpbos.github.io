---
layout: page
title: ytsum
slug: ytsum
order: 5
drawing: /assets/vibearium/ytsum-drawing.webp
coloured: /assets/vibearium/ytsum-coloured.webp
alt: "Hand drawing of a funnel with clickbait, filler and bla flowing in, and tl;dw below it"
description: "Summarizes a YouTube video from its transcript: the short version, the main points, the topics, and how much of the video is filler. It runs on the command line, with a local model or Gemini."
repo: egpbos/ytsum
story: "I like to watch tech and science news on YouTube. YouTube's recommendation engine apparently thinks this means I want to watch the exact same news 20 times from different creators. I felt like I needed a little bit more curation. What started to annoy me especially was the fact that so many videos follow the same pattern to fill up their recommended 10 minutes. They bait you with some false \"breaking\" headline, the video starts with bullshit filler, then goes on for 80% of the video to first explain the context (GET TO THE GOOD PART ALREADY) and then (if I didn't already lose attention) completely underwhelms with some diluted version of the clickbait title. So, I started out ambitiously building my own YouTube feed portal that filters everything that my own YouTube feed tries to force-feed me and only leaves the actually informative videos that don't waste my time. However, it turned out that the most useful part of that whole setup was this: the summarizer that leaves out the filler and the blabla and just tells me the information. To be clear, this is not meant to rob creators of their viewers/income (heck, to support all you makers, I'll even consider leaving in the sponsored content; shoot me an issue on GitHub if you want that). I'll happily watch good content. But for the rest: this tool saves me a bunch of time."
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

<p class="vibearium-links">{% include vibearium-links.html repo=page.repo slug=page.slug %}</p>
