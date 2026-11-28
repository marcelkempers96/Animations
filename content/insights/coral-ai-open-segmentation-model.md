---
title: "Coral AI: an open segmentation model for reef survey photos"
slug: coral-ai-open-segmentation-model
date: 2024
type: Field note
area: Coral reef intelligence
country: Global
summary: "Coral AI grew from open challenges and a 2023 web app into an open YOLOv8 model on Hugging Face that labels reef photos by coral, algae, rubble and sand."
related:
  - /projects/ai-benthic-detection.html
  - /projects/hackathons.html
  - /projects/student-projects.html
  - /projects/index.html
source: site_content.md (Coral AI, Open source, About timeline); old_site.md (opencoralai.html, tools.html)
images: ['coral_out.webp', '6415e7c8628839b05c194557_38006203601-p-500.jpg', '652483fee58f1206070e8956_ezgif.com-resize.gif', 'predictions_mask (2).png', '652485b2feee79c754b445ee_Screenshot 2023-09-12 at 13.53.55-p-500.png', 'Screenshot 2023-09-12 at 13.53.31.png', 'Screenshot 2023-08-14 at 02.29.55.png']
cover: 'coral_out.webp'
---

Reef surveys produce thousands of photos. Divers and scientists still classify most of them by hand, usually by labelling a set of points on each image. That slows reporting and limits how many sites a team can monitor. Coral AI is our answer to that bottleneck: an open model that looks at a survey photo and marks which parts show coral, algae, rubble or sand.

![A reef survey photo taken from above, with many small coral colonies on rock and rubble](photo:quadrat)

## From open challenges to a model

Coral AI did not start as one project. It grew out of a series of open challenges. In 2021 we ran an AI for Coral Reefs challenge with FruitPunch AI, and set a coral image challenge at Ocean Innovation Africa with OceanHub Africa and Zindi. In July 2023 the IndabaX South Africa hackathon on Zindi, with InstaDeep, worked on coral classification and segmentation. An earlier GoogleNet classifier from that challenge reached about 86% accuracy across six functional groups.

Two other strands fed in. ML6 contributed a segmentation approach built on the open Seaview dataset, and wrote it up as *Building a coral segmentation model using sparse data*. In 2022 co-founder Yohan Runhaar studied superpixel methods with support from the University of Amsterdam.

![An illustration of a survey frame held over the reef, with each coral outlined and labelled "Coral: Alive"](photo:frame-illustration)

![A predicted segmentation mask in three flat colours](photo:mask)

## The web app

On our previous website the tool was called Open Coral AI. Its October 2023 web app let a user upload a collection of survey photos and get results on hard and soft coral back in a printable format. Users could ask for feedback by email. The full platform was meant to let teams save their sites, log survey dives and plan work with a shared calendar.

The screens below are from that version and show how the app was laid out.

![The web app's All Sites view: satellite thumbnails of reef sites, each with a live coral cover figure and a last-updated date](photo:all-sites)

![A result view for one survey: a quadrat photo with hard and soft coral shaded, pie charts for hard and soft coral and for coral and non-coral, and live coral cover per image](photo:result)

![A results table listing four surveys with site, date, status and live coral percentage](photo:results-table)

## The model today

In November 2024 we published the Coral AI segmentation model and a public browser demo on Hugging Face. The model is a YOLOv8 segmentation model. It labels reef photos by coral type, algae, rubble and sand, so cover estimates for a transect come straight from the survey images. It is free to download under an MIT licence, and the code is on GitHub.

It is meant for researchers, restoration organisations and monitoring teams who survey reefs with photos and want a first pass at cover estimates. It is also meant for students who want an open model to test and improve.

## What it does not do

We are careful about what the model claims. Coral AI supports research and monitoring with human review. It is not validated for regulatory reporting on its own. It does not forecast reef condition or issue alerts; it labels the photos it is given.

The 86% figure above is the only documented accuracy figure, and it belongs to the earlier GoogleNet classifier, not to the current segmentation model. The model's output should be checked by a person before it is used in monitoring.

Coral reef image segmentation and change detection is one of our current thesis topic areas. Teams that want to use Coral AI inside a monitoring programme, with review and reporting, can contact us.

Related: [AI benthic detection](/projects/ai-benthic-detection.html) · [Hackathons](/projects/hackathons.html) · [Student projects](/projects/student-projects.html)
