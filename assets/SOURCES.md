# Scanner photos

Photos are from manufacturer pages and remain their owners' copyrighted material. Used here for an attributed workshop presentation; check permission before redistributing the deck or assets.

- `iconeus-one.webp`: Iconeus One system product image from [Iconeus](https://iconeus.com/wp-content/uploads/2024/12/Iconeus-one-HD-no-background_1000x186px_150ppi_220105.png), placed on a neutral background.
- `verasonics-nxt.webp`: Vantage NXT system photo extracted from [Verasonics Vantage NXT brochure (Aug 2026), page 1](https://verasonics.com/wp-content/uploads/2026/08/Vantage-NXT-Brochure-and-Specs-Aug-2026.pdf).
- `visualsonics-vevo-f2xc.webp`: Vevo F2xc product image from [FUJIFILM VisualSonics](https://www.visualsonics.com/product/imaging-systems/vevo-f2xc).
- `us4us-us4r.webp`: us4R product image from [us4us](https://us4us.eu/product/us4r/).
- `opensonics-openexplorer.webp`: OpenExplorer product image from [OpenSonics](https://opensonics.tech/ultrasound-products/).

Images are resized or top-cropped to equal 4:3 slide tiles; original photographs and trademarks belong to the manufacturers.

## Neuronavigation figures

- `navigation-coronal-ccf.png`: three coronal slices of the mouse vascular template from [Brunner, Grillet et al. (2021)](https://doi.org/10.1038/s41596-021-00548-8) and [Macé & Montaldo (2020), June 2021 metadata update](https://doi.org/10.5281/zenodo.4905862) (template CC BY 4.0), shown above matching, filled [Allen Mouse Brain CCFv3](https://doi.org/10.1016/j.cell.2020.04.007) atlas labels in their original colors, drawn by ConfUSIus from BrainGlobe `allen_mouse_10um`. Generated with `puw_2026_analysis_module.figures.render_navigation_slices`.
- `navigation-rodent-bps.webp`: resized full Figure 1, Nouhoum et al., [Scientific Reports (2021)](https://doi.org/10.1038/s41598-021-94764-7), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- `navigation-human-tracking.webp`: cropped panel B of Figure 1, Soloukey et al., [Science Advances (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12175903/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Standards in history

- `foot-table-1848.jpg`: page 131 of F. Močnik, *Lehrbuch des gesammten Rechnens für die vierte Classe der Hauptschulen in den k.k. Staaten* (Vienna, 1848), scan from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fußmaße1.jpg), public domain. The slide shows the top of the table, with boxes drawn by `puw_2026_analysis_module.figures.render_foot_table`.
- `metre-rue-de-vaugirard.jpg`: the public metre at 36 rue de Vaugirard, Paris, photo by The wub (2025), 1280 px preview from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Standard_metre,_rue_de_Vaugirard,_Paris_2025-09-05.jpg), unchanged, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Standards comic

- `xkcd-standards.png`: "Standards", [xkcd 927](https://xkcd.com/927/) by Randall Munroe, the [double-size picture](https://imgs.xkcd.com/comics/standards_2x.png) unchanged, [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/). Non-commercial use only.

## fUSI-BIDS QR codes

- `qr-fusi-bids-proposal.png`: QR code to the [BEP 040 page](https://bids.neuroimaging.io/extensions/beps/bep_040.html) of the BIDS website.
- `qr-fusi-bids-discord.png`: QR code to the Discord of fUSI-BIDS, through the page `https://scan.page/p/Kpx5nN`.
- `qr-repository.png`: QR code to the [repository of these slides](https://github.com/confusius-tools/puw-2026-analysis-module).
- The three QR codes are made with [segno](https://segno.readthedocs.io) (error correction M, 16 pixels for each module, a border of 2 modules): modules in the red of the deck (`#e94b5f`) on a transparent background.

## Orientation figure

- `orientation-qform-sform.png`: screenshot of Figure 3 of the fUSI-BIDS BIDS Extension Proposal (BEP) document, S. Le Meur-Diebolt, J.-C. Mariani, and T. Deffieux (2026), [v0.0.13](https://zenodo.org/records/22087776), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Workshop introduction

- `jc-introduction/slide-02.webp` through `slide-46.webp`: rendered from the supplied `PUW_JC_slides.pptx` (2026-11-17), using its original PowerPoint slide numbers. `jc-introduction/layout.json` preserves the original metadata, labels, and credits. The notebook groups the illustrations into native topic slides with its own headings; it skips the source dividers and unfinished placeholders. Assets 20, 21, 39, and 41 contain the original embedded animations.
- `jc-introduction/slide-23.webp`: eight-second registration morph of four brain slices from the supplied `PUW_JC_slides_warping.pptx`, in their original left-to-right order.
- `jc-introduction/slide-40.webp`: redraw of the events, hemodynamic response, and predicted BOLD signal illustration from the supplied deck. The illustrative signal uses event times convolved with a double-gamma response.
- `jc-introduction/slide-41.webp`: original brain animation with a dark grey silhouette outline, its white background removed, and its response curve redrawn from the source frames. The original timing and moving cursor are retained.
- `jc-introduction/slide-45.webp`: functional-connectivity animation from the supplied `FC_GIF.zip`. Every third frame is retained at the original frame delay, with the silhouette composited on black and the animation encoded as a looping WebP.
- `jc-introduction/opioids.gif`: supplied fUSI opioids animation used in the opening collage and the mouse experiment reveal.
- `jc-introduction/task-rest-carpet.webp`: carpet plot from the supplied `PUW_JC_slides_1p5.pptx`. The CBV and resting-state traces are illustrative and are generated in `figures.py`.
- `jc-introduction/summary-contrast.webp`, `summary-activation.webp`, and `summary-correlation.webp`: grayscale contrast ramp, single-subject activation map, and cropped population correlation map from the supplied `collection_intro.pptx`. The same PowerPoint contains the coronal slice and carpet plot reused on the summary slide.
- `jc-introduction/slide-08.webp`, `slide-09.webp`, `task-rest-brain.webp`, and `task-rest-seed-map.webp`: animal photos, coronal mouse slice, and seed-based maps from the supplied `PUW_JC_slide1p5.pptx`. The colour-coded cortical and thalamic markers are illustrative.

## Probe fields of view

- `probe-fov-{linear,multiarray,rca}.png`: workshop schematics over a surface derived from the [Allen Mouse Brain CCFv3](https://doi.org/10.1016/j.cell.2020.04.007), via BrainGlobe `allen_mouse_100um`. Linear and MultiArray slabs are 400 µm thick; the four MultiArray slabs are spaced 2.1 mm centre to centre ([Bertolo et al., 2023](https://doi.org/10.1162/imag_a_00030)). The RCA box uses an illustrative 8.8 mm footprint, not a verified field-of-view specification.

## Probe photos

Photos are from the Iconeus [2D and 3D probes](https://iconeus.com/products/probes/) page and remain Iconeus' copyrighted material (same terms as the scanner photos above). Center-cropped to 4:3 tiles.

- `probe-iconeus-linear.webp`: linear probe.
- `probe-iconeus-multiarray.webp`: IcoPrime-4D MultiArray probe.
- `probe-iconeus-rca.webp`: IcoPrime-4D RCA probe (shown as a volumetric example).
- `software-iconeus-icoscan.webp`: IcoScan acquisition software screenshot, one frame of an animation on the Iconeus [Software Suite](https://iconeus.com/products/software-suite/) page, cropped to a 4:3 tile. Iconeus' copyrighted material (same terms as the scanner photos above).
