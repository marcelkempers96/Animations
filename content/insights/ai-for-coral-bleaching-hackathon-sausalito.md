---
title: "AI for Coral Bleaching hackathon in Sausalito, California"
slug: ai-for-coral-bleaching-hackathon-sausalito
date: 2023-03-17
type: Event
area: Field programmes and open innovation
country: United States
summary: "As challenge owner at Sustainable Ocean Alliance's 2022 hackathon, our team used k-means segmentation to estimate live coral cover and bleaching extent."
related:
  - /research/hackathons
  - /work/field-programmes
  - /projects/coral-ai
source: soa-hackathon-2022.html
---

In 2022 Reef Support was challenge owner of the AI for Coral Bleaching hackathon in Sausalito, California, run with Sustainable Ocean Alliance and The Nature Conservancy. The challenge asked how AI could speed up the detection of coral bleaching in reef photos.

Each organisation brought something different. The Nature Conservancy brought its experience in coral reef conservation and management. Sustainable Ocean Alliance, a youth-led organisation working on ocean sustainability, provided the platform for young innovators. Reef Support set the challenge.

![Photo to come: Hackathon team at work, Sausalito](photo:sausalito-team)

## The team

The Reef Support team brought together six people with different skills:

- Hannah Lochan, marine biologist, based in Trinidad and Tobago
- Violet Sinnarkar, data scientist
- Tosha Grantham, creative consultant and citizen scientist
- Alex Merkle-Raymond, business analyst and research administrator
- Xander Peterson, technologist and data visualiser
- Erika Woolsey, PhD, marine biologist and designer

Team members from small islands brought first-hand knowledge of local conditions. The marine biologists could judge quickly which available datasets were good enough to use.

## What the team built

The team first looked at the state of reefs, the datasets available and the use case for bleaching detection, drawing on online databases, field studies and citizen science sources.

Violet, Hannah and Xander then built a baseline model. It used k-means segmentation, an unsupervised method that groups pixels by colour and texture. By identifying the clusters that represent live coral and those that represent bleached coral, the model estimated live coral cover and the extent of bleaching in each image. It was trained on a small set of images of healthy and bleached corals.

To check it, the team labelled about 100 images by hand, recording the actual share of live and bleached coral, and compared these with the model's estimates. The hand labels were used to refine the results.

The team also built a simple front end for uploading a coral photo and getting a result, and prepared a pitch on how such a tool could support reef monitoring through partnerships with local NGOs and government agencies.

## Result

The team did not win the final prize, but left a baseline model for bleaching detection that we planned to keep refining.

We thank Tamaki Bieri of The Nature Conservancy for her guidance during the event.

## Where it led

The 2022 hackathon is one of six open AI challenges we have run since 2021. The approaches tested in these challenges fed into Coral AI, the open segmentation model we now publish on Hugging Face. Coral AI labels coral, algae, rubble and sand; it does not forecast bleaching or issue alerts.

Related: [Hackathons](/research/hackathons) · [Field programmes and open innovation](/work/field-programmes) · [Coral AI](/projects/coral-ai)

*Adapted from a post by Marcel Kempers, 17 March 2023.*
