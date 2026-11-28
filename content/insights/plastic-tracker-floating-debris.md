---
title: "Plastic Tracker: looking for floating debris from space"
slug: plastic-tracker-floating-debris
date: 2023
type: Field note
area: Coastal water and earth observation
country: Netherlands, Romania
summary: "From 2022 to 2023 Plastic Tracker trained models on enhanced satellite imagery to find floating debris in rivers and coastal water, with case studies in the Netherlands and Romania."
related:
  - /projects/remote-sensing.html
  - /projects/index.html
source: site_content.md (Plastic Tracker, Coastal water and earth observation, About timeline); old_site.md (plastic-tracker.html, tools.html, algae-tracker.html)
images: ['66d1e8eec33a4f9227413401_Screenshot 2024-08-30 at 16.50.03.png', '66d1ea914427e9c56d35dabb_Screenshot 2024-08-30 at 17.27.10-p-500.png', 'Screenshot 2023-09-12 at 13.55.01.png', 'Screenshot 2023-09-12 at 13.55.19.png']
cover: '66d1e8eec33a4f9227413401_Screenshot 2024-08-30 at 16.50.03.png'
---

Floating plastic in rivers and coastal water tends to collect in hotspots. Clean-up teams struggle to find those hotspots in time. Plastic Tracker was our attempt to point them there using satellite imagery. The project ran from 2022 to 2023 and has now closed. This note looks back at what it tried and where its methods went.

## What we set out to do

Plastic Tracker trained models on enhanced satellite imagery to detect floating debris. It covered both river and ocean settings. The work ran as two case studies, one in the Netherlands and one in Romania. The tool was first built to track where debris accumulates along rivers, at pilot sites in Europe.

Our previous website described the technical approach. The imagery was enhanced with GAN methods before analysis. For detection and classification the team used EfficientNet and Mask R-CNN. To clean the satellite images, it applied atmospheric correction techniques, including Dark Object Subtraction.

![Four satellite image tiles of the same harbour, showing pale trails on the water surface](photo:harbour-tiles)

## How the tool worked

The web tool followed three steps. A user picked an area and a date. They drew a polygon on the map around the stretch of water they cared about. The map then highlighted hotspots of plastic debris and algae in that area, with metrics for density and accuracy.

Sites were shown as cards with a satellite thumbnail, and a shared calendar let a team plan collection work.

![The Plastic Tracker overview screen: six river sites in the Netherlands as satellite thumbnails, a June 2023 calendar and a team list](photo:overview)

![The Plastic Tracker data view for Kurdenpolder, Netherlands: red detections inside a drawn area, a plastic level chart based on WasteShark and a pie chart of the plastic and algae mix](photo:data-view)

## Checking detections in the water

A satellite detection is only useful if it matches what is really there. Plastic Tracker looked for that check in the water. Waste collected by partners was weighed and GPS-tagged. RanMarine Technology's WasteShark, an autonomous vessel that collects waste from the water, offered a way to compare detections with what was actually removed. In 2023 we carried out AI and space data R&D with RanMarine on marine monitoring and waste collection.

## Where the methods went

The project has closed. Its methods fed into Algae Tracker, our ongoing research on detecting bloom indicators from Copernicus Sentinel-2 and Sentinel-3 imagery. On the old website, Algae Tracker was reached through the Plastic Tracker platform, whose maps highlighted both plastic debris and algae.

Our way of working with satellite data has also changed since then. Today we bring satellite water quality products from specialist providers together with sensor, vessel and field data. We do not produce satellite products ourselves. Coastal monitoring in Cartagena, Colombia, with RanMarine Technology, Water Insight and AV Soluciones, is one of the projects in development with partners.

Related: [Remote sensing](/projects/remote-sensing.html) · [All projects](/projects/index.html)
