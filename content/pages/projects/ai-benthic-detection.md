---
title: AI benthic detection
kicker: Projects
lead: Coral AI is an open segmentation model that labels reef survey photos by coral type, algae, rubble and sand, so cover estimates for transects come straight from the images.
hero: coral_out.webp
hero_alt: Reef photo with coral colonies outlined and coloured by the model, each with a class label and confidence score
---

![Animation of a survey frame over the reef, each coral outlined and labelled alive by the model](uploads/652483fee58f1206070e8956_ezgif.com-resize.gif)
![The model detecting and labelling marine life in a scene: a shark, a jellyfish and fish, each in its own box](uploads/652481a76cefb1681f23dc3b_CV.gif)

## The problem

Reef surveys produce thousands of photos that divers and scientists still classify by hand, usually by labelling a set of points on each image. That slows reporting and limits how many sites can be monitored. Dense masks, which outline every region of coral, algae or sand in a photo, are what precise cover estimates and long-term change analysis need.

## Coral AI

Coral AI is a YOLOv8 segmentation model that segments reef images into coral types, algae, rubble and sand. It is free to download under an MIT licence, with a public browser demo and code on GitHub.

- [Model on Hugging Face](https://huggingface.co/reefsupport/coral-ai)
- [Public browser demo](https://reefsupport-coral-ai-demo.hf.space)
- [Code on GitHub](https://github.com/reefsupport)

It is meant for researchers, restoration organisations and monitoring teams who survey reefs with photos and want a first pass at cover estimates, and for students who want an open model to test and improve.

**What it does not do.** Coral AI supports research and monitoring with human review, and is not validated for regulatory reporting on its own. It does not forecast reef condition or issue alerts; it labels the photos it is given. The only documented accuracy figure, about 86% across six functional groups, belongs to the earlier GoogleNet classifier from the IndabaX South Africa 2023 challenge, not to the current segmentation model.

![Predicted segmentation mask, with each class shown as a flat colour](uploads/predictions_mask (2).png)
![Earlier Reef Support interface showing hard and soft coral labels on a quadrat photo](uploads/648ee58da37d6238ef0d07e2_Screenshot 2023-06-18 at 13.06.08-p-800.png)
![Earlier Reef Support dashboard with live coral cover and hard and soft coral shares per survey](uploads/65450e50e73f6d9ce7b2f83a_Screenshot 2023-10-23 at 17.07.10-p-1080.png)

## How it was built

The model grew from open challenges with FruitPunch AI (2021), Ocean Innovation Africa and Zindi (2021) and IndabaX South Africa (2023); see [Hackathons](/projects/hackathons.html). ML6 contributed a segmentation approach built on the Seaview dataset and wrote it up in [Building a coral segmentation model using sparse data](https://www.ml6.eu/blogpost/building-a-coral-segmentation-model-using-sparse-data).

## Superpixels

In 2022 co-founder Yohan Runhaar, then our CTO, studied coral classification and segmentation methods with support from the University of Amsterdam's Project Artificial Intelligence, using the open Seaview dataset. The paper, *Superpixels to the Rescue* (2022), found superpixels the most promising route from sparse point labels to dense masks. With the SLIC method, 200 superpixels per image worked best, and no superpixel then contained both coral and non-coral labels.

![Paper figure: sparse point labels augmented into a dense ground truth with superpixels, after Alonso et al.](uploads/646b3132df737f5a46f5b491_Screenshot 2023-05-22 at 17.04.23-p-500.png)
![Paper figure: multi-level superpixel augmentation results](uploads/646b31c7c8d8d73c2553fab0_Screenshot 2023-05-22 at 16.38.47-p-500.png)
![Paper figure: SLIC superpixels applied to a Seaview image](uploads/646b36fae353331126746e6b_Screenshot 2023-05-22 at 16.40.41.png)
![Paper figure: qualitative comparison of segmentation methods on reef images](uploads/646b32372819bfa8fd9ee615_Screenshot 2023-05-22 at 16.39.16-p-500.png)

## Mangrove AI

The same approach, open methods checked by people, carries over to mangroves. Mangrove AI records planting, survival and growth through GPS-tagged field observations, collected by community teams in their own language and working offline, and estimates growth and carbon uptake from them. The growth and sequestration models are still being calibrated with partner field data, so outputs are presented as estimates until validation is complete. It is the monitoring layer for Akar Biru Lombok, Indonesia Biru Foundation's community mangrove programme, with Reef Support as technical partner.

![Field team standing among young mangroves](uploads/67eaaa35b7620ac253cda131_DJI_0282 (1)-p-2000.jpg)

## Partners

::logos
![ML6](uploads/646e52f3528e409f14a60fda_ml6-logo.jpeg)
![OceanHub Africa](uploads/61793e5f9e2702009b6cfd95_OceanHub-Africa-logo1-p-800.png)
![Indonesia Biru Foundation](uploads/617965dc7e24c995cc51c264_ibf-logo-2.png)

FruitPunch AI, Zindi, InstaDeep and the University of Amsterdam also contributed to the work behind Coral AI.

## Use it in a programme

To use Coral AI as part of a monitoring programme, with review and reporting, [contact us](/contact.html). Coral reef image segmentation and change detection is one of our current [thesis topic areas](/get-involved.html).

## Field notes

- [Superpixels to the Rescue: a study of segmentation methods for coral photos](/news/superpixels-coral-segmentation.html)
- [AI for Coral Reefs: an open challenge with FruitPunch AI](/news/fruitpunch-ai-for-coral-reefs-challenge.html)
- [Ocean Innovation Africa 2021: challenge owner at the Cape Town Ocean Hackathon](/news/ocean-innovation-africa-cape-town.html)
- [AI for Coral Bleaching hackathon in Sausalito, California](/news/ai-for-coral-bleaching-hackathon-sausalito.html)
