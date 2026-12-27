# Roman Space Telescope observations of SN 2026anng and SN 2026anne

Figure 5 and the IlliniSky gallery use public observations from the Wide Field Instrument (WFI), Program 01084, PFAC Deep Field (PI Thomas Barclay, NASA, STScI/MAST). The December 16 reports are separate from the December 11 PR ledger.

| Target | Center in degrees (J2000) | Discovery | Classification | Prism data |
|---|---|---|---|---|
| [SN 2026anng](https://www.wis-tns.org/object/2026anng) | 263.947281001, +73.043462711 | [337210](https://www.wis-tns.org/object/2026anng/discovery-cert) | [R. Tata, 25671](https://www.wis-tns.org/object/2026anng/classification-cert) | [25680](https://www.wis-tns.org/system/files/uploaded/None/tns_2026anng_2026-12-06_22-09-28_Roman_WFI_None.ascii) |
| [SN 2026anne](https://www.wis-tns.org/object/2026anne) | 264.490200492, +73.152998114 | [337208](https://www.wis-tns.org/object/2026anne/discovery-cert) | [A. Mitra, 25688](https://www.wis-tns.org/object/2026anne/classification-cert) | [25697](https://www.wis-tns.org/system/files/uploaded/None/tns_2026anne_2026-12-06_23-23-16_Roman_WFI_None.txt) |

## Images

The file `exposures.csv` identifies all 76 Level 2 F129 detector products. Append the product name to `https://stpubdata.s3.amazonaws.com/roman/public/1084/L2/` to retrieve the calibrated ASDF file. All dates are UTC in 2026. Exposure times in the manifest are start times. The November 6 discovery times and magnitudes come from three-exposure measurements in the certificates. The November display uses all twelve exposures per object.

Each object's NPZ contains a `flux` array of 38 detector cutouts (97 by 97 pixels), in the order of its rows in the manifest. Each array is centered on the nearest pixel to the position above. The decimal detector coordinates are zero-based. Values are nJy per detector pixel. The conversion factor is the product of the header's conversion_megajanskys, pixel_area and 10^15. Samples with a data quality value other than 0 or 4 (jump only) are NaN. The four derivative columns give the local east and north offsets in arcseconds per detector pixel, estimated from the calibrated WCS.

The figure script subtracts the median sky outside a 36-pixel radius in each cutout. It projects by bilinear interpolation onto a north-up, east-left grid of 0.05 arcsec per sample and keeps at least 50% valid interpolation weight. It takes the median of 24 exposures on October 3 and 7, 12 on November 6 and two on December 1, then smooths each stack with a 0.07 arcsec Gaussian sigma. The 6 arcsec close-ups share one asinh display scale. The final image subtracts October from December before stretching. Changes in the point spread function can leave residuals near galaxy centers. Use the certificates for photometry.

The `-ctx.npy` files contain the wider October medians on a 400 by 400 grid at the same sampling. They use a 291-pixel detector cutout, mask the DO_NOT_USE bit, and retain the full 20 arcsec field for orientation. The gallery uses a separate asinh stretch and a Gaussian sigma of 1.05 samples for these fields. The poster crops the height to 15 arcsec. The website uses gold and Figure 5 uses cyan to display brightness in the same F129 infrared band.

## Spectra

The two text files contain WIS-TNS spectra downloaded December 27, 2026. Columns are observed wavelength in angstroms, flux density in erg per second per square centimeter per angstrom, and its one-sigma uncertainty. Figure 5 shows 780 to 1,300 nm with vertical markers at the reported Si II features. The redshifts and feature positions are those of the classifiers.

## Reproduction

From the project root, install the packages in `scripts/requirements.txt` and run `python scripts/make_fig5_pfac.py`. The script writes Figure 5 to `build/figures/` and the poster and gallery frames to `build/figures/pfac/`.
