---
title: "Ocean Innovation Africa 2021: challenge owner at the Cape Town Ocean Hackathon"
slug: ocean-innovation-africa-cape-town
date: 2021-11-23
type: Event
area: Field programmes and open innovation
country: South Africa
summary: "At Ocean Innovation Africa in Cape Town, Reef Support set a 48-hour coral image challenge with OceanHub Africa and Zindi; our team placed second."
related:
  - /research/hackathons
  - /projects/coral-ai
  - /work/field-programmes
source: blog-ocean-innovation-africa.html
---

From 5 to 7 November 2021, Reef Support took part in Ocean Innovation Africa in Cape Town, South Africa, as an exhibitor and challenge owner. The event, hosted by OceanHub Africa, brought together African initiatives and international entrepreneurs, investors, scientists and businesses working on the ocean. Co-founders Marcel Kempers and Yohan Runhaar ran our stand and the challenge. OceanHub Africa invited us and covered our flights.

## The Ocean Hackathon

The Ocean Hackathon was created in 2015 by Campus mondial de la mer and is endorsed as an activity of the UN Decade of Ocean Science for Sustainable Development. In 2021 Cape Town became the first African city to host it. Over 48 hours without a break, developers, engineers and scientists build a prototype using ocean data.

Reef Support was one of three challenge owners in Cape Town. The other two were Savelocal, a hashtag-based donations app for local conservation projects, and Soso Care, a micro health insurance start-up from Nigeria that lets people pay for cover with recyclable waste. The winning team would go to Brest, France, to pitch against the winners from 13 other host cities.

Our challenge asked computer vision specialists and marine biologists to work together, using image data and tabular data to derive metrics from coral reef photos.

![Photo to come: Team Coral AI at Ocean Innovation Africa](photo:team-coral-ai-cape-town)

## The Zindi challenge beforehand

Zindi was the main sponsor of our challenge. Before the hackathon it ran the Coral Classification Challenge, based on our work but using a smaller subset of data: use machine learning to identify the type of coral in an image and whether it is healthy. Johannes Mphaka won it with a multi-model approach.

## Team Coral AI

The hackathon team met for the first time on the Friday evening: Samuel Sendzul, Benjamin Sturgeon, Nomvula Mpungose and Johannes Mphaka. Building on Johannes's Zindi entry, they chose a multi-model classification pipeline.

On Saturday they fine-tuned two pre-trained models, EfficientNet and Google's transformer-based ViT, to classify cropped patches of reef images in two stages. The first model sorts a patch into algae, coral, invertebrate or other. If it is coral, a second model decides whether it is hard or soft coral. The team also built a simple interface with Voila, which turns a Jupyter notebook into an interactive dashboard.

On Sunday they refined the pipeline and presented to the jury. Benjamin gave the presentation and Samuel ran the demo.

## Result and follow-up

Soso Care won the hackathon. Team Coral AI placed second.

We kept in touch with the team afterwards. Yohan and our AI intern Ndivhuwo Nyase, also from South Africa, continued from the models built over those 48 hours. The approaches tested in this and our other open challenges fed into Coral AI, the open segmentation model we now publish on Hugging Face.

We thank OceanHub Africa for organising the event and Zindi for funding the coral challenge.

Related: [Hackathons](/research/hackathons) · [Coral AI](/projects/coral-ai) · [Field programmes and open innovation](/work/field-programmes)

*Adapted from a post by Yohan Runhaar, 23 November 2021.*
