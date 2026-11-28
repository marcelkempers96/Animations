---
title: "MSc thesis: comparing two ways to measure reef rugosity from 3D photogrammetry"
slug: thesis-baauw-rugosity-photogrammetry
date: 2023-05-19
type: Research
area: Coral reef intelligence
country: Kenya, Curaçao
summary: "Marc Baauw's 2022 MSc thesis built a structure-from-motion workflow for reef models and found surface and linear rugosity cannot be used interchangeably."
related:
  - /research/publications
  - /work/coral-reefs
  - /projects/photogrammetry-colombia
  - /about/opportunities
source: thesis-marc-baauw-3d-photogrammetry-for-coral-reef-monitoring.html
---

Rugosity describes how uneven a reef surface is compared with a flat surface of the same size. It is a common measure of reef structure, and a useful way to follow how restored sites develop. There is more than one way to calculate it from a 3D model, and the results do not always agree.

Marc Baauw looked at this question for his MSc thesis in 2022, written with Reef Support. He studied in the GIMA MSc programme, run jointly by TU Delft, Wageningen University, Utrecht University and the University of Twente. He was supervised by Ned Dwyer for Reef Support and Harm Bartholomeus of Wageningen University and Research. The image data came from REEFolution Foundation, from sites in Kenya and Curaçao (Van Zeil, 2021).

The thesis is listed on the publications page as *3D photogrammetry for coral reef monitoring: comparing rugosity calculation approaches* (Marc Baauw, 2022).

![Photo to come: Textured 3D mesh of a reef patch](photo:baauw-mesh)

## Building the 3D model

Baauw used a structure-from-motion workflow in Agisoft Metashape. Low-quality images and too little overlap between photos limited some of the data, but with a good image set the workflow produced a reliable model.

He also tested how far the workflow could be automated, with custom Python scripts using the Metashape API. The basic steps could be scripted: adding photos, aligning them, optimising cameras, building the dense cloud, mesh and texture, and exporting. Quality steps such as gradual selection and confidence-based filtering still needed a person to supervise them. Scaling and orientation were essential for reliable measurements, and manual scaling worked best straight after photo alignment. His recommendation was a semi-automated workflow for any project that needs scaling or quality improvement.

In the worked example, 687 images were aligned into a sparse cloud of 383,442 points. Manual scaling took about an hour, and the scale bar errors were around 2 mm, well within the 5 mm limit set. The dense cloud held about 11.4 million points, and the mesh about 3.2 million faces. The digital elevation model had a resolution of about 1.66 mm per pixel.

## Two ways to calculate rugosity

The analysis was done in ArcGIS Pro, following methods from earlier studies. On a 2 by 2 metre area of the elevation model, Baauw laid a grid of 25 cells of 0.4 by 0.4 metres.

- **Surface rugosity** is the 3D surface area of a cell divided by its flat area.
- **Linear rugosity** is the distance along the surface of a line divided by the straight length of that line.

The two measures were strongly correlated (Pearson's r = 0.803, p < 0.001).

## What the thesis found

Correlated does not mean interchangeable. Applied to the same area, surface rugosity gave higher averages and more spread than linear rugosity, because the two measures are calculated in different dimensions. Compared with similar studies, the linear values were in the expected range, while the surface values were generally higher.

There was no independent validation data, so the thesis could not say which approach better represents structural complexity. The values come from a small, densely measured area and may not represent a wider reef. Baauw presented the work as a first guideline for future students on this topic.

Rugosity measurement from 3D photogrammetry remains one of our thesis topic areas. See [Opportunities](/about/opportunities) if you would like to work on it.

Related: [Publications](/research/publications) · [Coral reef intelligence](/work/coral-reefs) · [3D photogrammetry for reef restoration](/projects/photogrammetry-colombia)

*Adapted from a summary by Marcel Kempers, 19 May 2023.*
