---
title: "AI for Coral Reefs: an open challenge with FruitPunch AI"
slug: fruitpunch-ai-for-coral-reefs-challenge
date: 2021-09-22
type: Event
area: Field programmes and open innovation
country: Global
summary: "From October to December 2021, an open FruitPunch AI challenge set data scientists to automate colour correction and segmentation of reef survey photos."
related:
  - /research/hackathons
  - /projects/coral-ai
  - /research/open-source
source: ai-for-coral-reefs-monitoring.html
images: ['60e5ee8c61fd5df514b53bfa_Layer 3-p-500.png']
---

In September 2021 Reef Support and FruitPunch AI, also based in the Netherlands, announced AI for Coral Reefs, an open challenge for data scientists, developers and AI students. It ran from October to December 2021. This note describes the challenge as it was set up.

## The problem

Organisations that survey their reefs regularly take around 100 photos per survey. Back on land, they analyse those images to work out the health and growth of the reef and to count and identify fish, substrates and other features. The analysis takes far longer than the dive. The challenge brief put it this way: a four-hour dive can mean five days of analysis.

A typical reef image analysis then followed four steps:

1. Colour correction
2. Image segmentation of corals (finding their boundaries)
3. Measuring coral cover and the length of corals, using ruler detection
4. Colour and bleaching detection

The challenge aimed to automate the first two.

![Photo to come: Reef survey photo before and after colour correction](photo:colour-correction)

## What participants worked on

Participants worked on one or more of three topics:

- colour correction of each uploaded image
- an image segmentation and classification model
- a pipeline that automates the whole process

The plan was for more than 30 international data specialists and domain experts to work in sub-teams, each tackling the problem from a different angle. People could join as contributors (about 12 hours a week for two months), as coaches (2 to 4 hours a week, for experienced machine learning professionals) or as teachers giving one masterclass. FruitPunch AI arranged masterclasses during the challenge, and cloud computing resources were made available from Microsoft, IBM and the HPC Lab.

Experience with image segmentation was an advantage but not required. FruitPunch AI offered an AI bootcamp for those just starting out, and the teams were meant to mix newcomers with experienced professionals.

## The schedule

- Information session: 14 September 2021
- Application deadline: 30 September 2021
- Kick-off: 4 October 2021
- Midterm: 3 November 2021
- Final presentations: 1 December 2021

## Where it led

The FruitPunch AI challenge is one of six open AI challenges we have run since 2021. Together with the Ocean Hackathon in Cape Town and the Zindi Coral Classification Challenge later that year, and the IndabaX South Africa challenge in 2023, it is one of the challenges from which Coral AI grew. Coral AI is now an open YOLOv8 segmentation model on Hugging Face that labels reef photos by coral type, algae, rubble and sand.

Related: [Hackathons](/research/hackathons) · [Coral AI](/projects/coral-ai) · [Open source](/research/open-source)

*Adapted from the challenge announcement by Marcel Kempers and FruitPunch AI, 22 September 2021.*
