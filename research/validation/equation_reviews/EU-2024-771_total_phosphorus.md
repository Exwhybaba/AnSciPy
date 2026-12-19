# Total phosphorus digest mass balance

**Review ID:** SV-D02-0003
**Equation:** EQ-D02-0003
**Function:** FN-D02-0003 (`total_phosphorus_percent_from_digest`)
**Review date:** 2026-12-19
**Reference:** REF-0013, Commission Regulation (EC) No 152/2009 as amended by Implementing Regulation (EU) 2024/771

## Source and evidence

The official Journal text for Implementing Regulation (EU) 2024/771, Annex III, Part N, was reviewed. Sections 1–2 identify the measurand as total phosphorus in feed and describe molybdovanadate photometry at 430 nm. Sections 5.1–5.3 specify a routine 500 mL sample solution, dilution of an aliquot to at most 40 µg P/mL, and a calibration curve using 5, 10, 20, 30 and 40 µg P/mL standards. Section 6 says to obtain the phosphorus amount from the calibration curve and express it as a percentage of the sample. The method provides a separate preparation for cooked/flax/mucilage-rich materials; the function does not model it.

The software equation is a dimensional derivation from those measurement quantities, not a directly printed equation. Let C be the calibration-derived concentration in the diluted aliquot (µg/mL), D the aliquot dilution ratio, V the sample digest volume (mL), and m the original sample mass (g). Then `C * D * V` is the represented P amount in µg. Dividing by `m * 1,000,000` gives a mass fraction, and multiplying by 100 gives `P (%) = C * D * V / (10,000 * m)`. The default V is the routine 500 mL volume. No conversion to P2O5 is applied.

The reviewed method states its duplicate repeatability limits: maximum difference 3% relative to the higher result below 5% P, and 0.15 percentage points at or above 5% P. The software uses pair mean to select the regime for a threshold-straddling pair, an explicit convention that should be checked against laboratory reporting practice.

## Scope and limitations

The source applies broadly to feed and describes different mineralisation for organic feed versus mineral compounds/liquids. It calls the photometric method particularly suitable for low-P products and says a gravimetric method may be used for P-rich products. Exact performance for poultry/fish feeds, individual plant meals, bone meal, phosphate minerals, premixes, or limestone is not established here. Special mucilage-rich preparation is not represented by this function.

The software uses calibration-derived concentration. It does not fit a curve, perform reagent/sample blank correction, digest or mineralise a sample, choose photometric versus gravimetric analysis, or establish method fitness, compliance, or laboratory validation. Negative calculated concentrations are rejected, not set to zero. Test values are synthetic arithmetic benchmarks only.

ISO 6491:1998 catalogue metadata and scope were checked, but its controlled full text and calculation were not reviewed. This evidence therefore supports the EU method's arithmetic only, not an ISO claim.

## Conclusion

The mass-balance derivation and the stated EU repeatability limits are source-supported for the documented inputs and ordinary digest pathway. Source verification is recorded for this narrow arithmetic. Independent laboratory, experimental, and expert validation remain pending.
