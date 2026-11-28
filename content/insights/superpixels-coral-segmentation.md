---
title: "Superpixels to the Rescue: a study of segmentation methods for coral photos"
slug: superpixels-coral-segmentation
date: 2023-05-22
type: Research
area: Coral reef intelligence
country: Global
summary: "Yohan Runhaar's 2022 study compared coral classification and segmentation methods and found superpixels the most promising route from sparse labels to dense masks."
related:
  - /research/publications
  - /research/open-source
  - /projects/coral-ai
  - /work/coral-reefs
source: thesis-yohan-runhaar-segmentation-methods-for-corals.html
---

Reef monitoring teams still classify most survey photos by hand, usually by labelling a set of points on each image. Tools such as CoralNet, introduced in 2013, made this semi-automatic with a patch-based classifier. But point labels do not give dense segmentation masks, which outline every region of coral, algae or sand in a photo. Dense masks are what precise cover estimates and long-term change analysis need.

In 2022 Reef Support co-founder Yohan Runhaar, then our CTO, studied the state of the art in coral classification and segmentation, and partly replicated the main methods. The work was supported by the University of Amsterdam's Project Artificial Intelligence and supervised by Peter Heemskerk and PhD candidate Rick Groenendijk. It used the open Seaview survey photo-quadrat and image classification dataset, published by the University of Queensland (González-Rivero et al., 2019).

The paper is listed on the publications page as *Superpixels to the Rescue* (Reef Support, 2022).

![Photo to come: Superpixel overlay on a benthic photo](photo:superpixels-overlay)

## What the literature suggested

The study reviewed several approaches. One adapted a colour-texture segmentation algorithm (JSEG) to underwater images, where water conditions change how colours appear. Another line of work, by Alonso and colleagues, showed that sparse point labels can be spread into dense masks using superpixels: small groups of neighbouring pixels with similar colour and texture. Masks made this way were comparable to those trained on full hand-drawn labels, which greatly reduces labelling effort. Their follow-up work used such masks to train a DeepLabv3+ segmentation model.

## Patch-based classification

Runhaar fine-tuned a pre-trained ResNet network on the Seaview data to classify image patches as coral or not coral, following the CoralNet approach. Each point label became the centre of a cropped patch, at two sizes: 224 by 224 and 112 by 112 pixels. The classes were rebalanced and the data split 80:20 into training and test sets. Both crop sizes reached similar validation accuracy. Combined with a sliding window, patch classification gave a usable approximate segmentation of where coral is in an image.

The study also looked at combining Gabor filters and Sobel edge detection with other methods for segmentation.

## Superpixels

The most promising results came from superpixels. Using the SLIC method on two Atlantic images from Seaview, Runhaar tested 100, 200 and 300 superpixels per image. With 100, coral pixels were grouped together with non-coral pixels. With 300, well-formed groups were split for no gain. Two hundred worked best for both images.

With 200 superpixels, no superpixel contained both coral and non-coral labels. SLIC worked on benthic images without any adaptation. The limitation was that some superpixels contained no labels at all, and did not border any labelled ones.

## What came next

The study suggested combining the two methods: using a well-trained classifier to label the superpixels that carry no point label. Each result needed further research. Superpixel methods were one of the strands, alongside open challenges and ML6's work on the Seaview dataset, that fed into Coral AI, the open segmentation model we now publish on Hugging Face.

Related: [Publications](/research/publications) · [Coral AI](/projects/coral-ai) · [Open source](/research/open-source)

*Adapted from a summary by Marcel Kempers, 22 May 2023.*
