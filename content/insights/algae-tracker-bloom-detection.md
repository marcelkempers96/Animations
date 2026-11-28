---
title: "Algae Tracker: testing bloom detection from Copernicus imagery"
slug: algae-tracker-bloom-detection
date:
type: Research
area: Coastal water and earth observation
country: Europe
summary: "Since 2022 Algae Tracker has tested detecting cyanobacteria, turbidity, temperature and salinity in European waters from Sentinel-2 and Sentinel-3 imagery, checked against in-water collections."
related:
  - /projects/remote-sensing.html
  - /projects/student-projects.html
  - /projects/index.html
source: site_content.md (Algae Tracker, Coastal water and earth observation, About); old_site.md (algae-tracker.html, index.html)
images: ['62d2078891ae5bc06e656aaf_philip-myrtorp-6PEmlLYol3I-unsplash.jpg', '68d0513e3eb502d9b0f229cb_Testing ALgae Netherlands In-Situ-p-500.png', 'Screenshot 2023-09-12 at 13.55.19.png', '00a52fd2-cf46-417f-b23b-ee9fb3a534bc.jpeg', '66d1e8eec33a4f9227413401_Screenshot 2024-08-30 at 16.50.03.png']
cover: '62d2078891ae5bc06e656aaf_philip-myrtorp-6PEmlLYol3I-unsplash.jpg'
---

Harmful algal blooms spread quickly in rivers, harbours and coastal water. Point sampling from a boat or a jetty often misses where and when a bloom starts. Algae Tracker is our research into whether satellite imagery can help close that gap. It started in 2022 and is still ongoing R&D.

## What we are trying to detect

Algae Tracker focuses on European waters, using imagery from the Copernicus Sentinel-2 and Sentinel-3 missions. It has tested detection of four indicators:

- cyanobacteria, also called blue-green algae, through the pigment phycocyanin
- turbidity, or how cloudy the water is
- surface temperature
- salinity

The old project page also listed green algae, detected through chlorophyll-a. Like Plastic Tracker, the work used enhanced satellite imagery; the old page described it as GAN-enhanced.

![A test grid of the same Dutch waterway scenes, comparing an original image with three vegetation indices (ExG, GLI and NGBDI) and a proposed method, each outlining floating green patches](photo:test-grid)

## Testing methods side by side

Part of the work has been comparing methods. The test grid above shows one such comparison for the Netherlands. Each row is a scene of floating algae on a waterway. Each column outlines the patches with a different approach: three common vegetation indices and a proposed method. Tests like this show where a method picks up the patches and where it misses them.

## Checking against the water

A satellite detection needs a check on the ground, or in this case in the water. RanMarine Technology's WasteShark collections offered one. Biomass collected by partners is weighed and GPS-tagged, so detections can be compared with the biomass actually removed from the water.

Algae Tracker also took on the methods of Plastic Tracker, which closed after its 2022 to 2023 case studies. On our previous website, Algae Tracker was reached through the Plastic Tracker platform, which showed plastic and algae on the same maps.

![The Plastic Tracker data view for a Dutch site, with detections on a map, a plastic level chart and a pie chart splitting the pollution mix into plastic and algae](photo:pollution-mix)

![A web map of Europe with sea surface temperature switched on, and layers for chlorophyll, salinity and water velocity credited to the Copernicus Marine Service](photo:sst-map)

## Where it fits now

So far Algae Tracker has produced detection prototypes for bloom indicators, and an approach for comparing them with in-water collection data. These are research outputs, not an operational alert service. Satellite products used in the work are credited to their source.

The research now sits inside a wider way of working. Coastal authorities report ecosystem condition under the EU Nature Restoration Regulation and the Water Framework Directive. For that reporting we combine satellite water quality products from specialist providers, such as Water Insight, with sensor, vessel and field data. We harmonise them by site and reporting period, and flag outliers and gaps before analysis. Reef Support does not produce satellite products itself.

Coastal water data quality and fusion research with TU Delft and North Sea and Baltic partners is in development. Combining satellite water quality products with in-situ data is also one of our current thesis topic areas.

Related: [Remote sensing](/projects/remote-sensing.html) · [Student projects](/projects/student-projects.html) · [All projects](/projects/index.html)
