# Scientific source review: non-fibre carbohydrate composition estimate

## Review identification

- Review ID: SV-D20-0006
- Equation: EQ-D20-0024
- Function: FN-D20-0024
- Review date: 2026-12-17
- Package version: 0.1.0.dev0

## Source examined

National Research Council. 2001. *Nutrient Requirements of Dairy Cattle: Seventh Revised Edition, 2001*. Chapter 2, "Energy," printed page 14, Equation 2-4a. The page was examined in the National Academies' official online reader at [NRC Chapter 2, page 14](https://www.nationalacademies.org/read/9825/chapter/4#14). The maintainer supplied screenshots showing the printed equation and its surrounding definitions.

## Source finding

Equation 2-4a defines truly digestible non-fibre carbohydrate (tdNFC) as 0.98 multiplied by the residual `100 - [(NDF - NDICP) + CP + EE + Ash]`, then multiplied by a feed-specific processing adjustment factor (PAF). The paragraph introducing the equations says feed concentrations are percentages of dry matter. The text defines NDICP and states that the equation values are on a dry matter basis.

The equation therefore supports the corrected composition residual used by EQ-D20-0024 on a dry matter basis: subtract crude protein, ether extract, ash and NDF corrected for NDICP from 100% dry matter. The residual is the composition estimate; the 0.98 factor and PAF are additional adjustments that produce the source's *truly digestible* estimate.

## Implementation comparison

The implementation calculates:

`dry_matter_percent - (crude_protein_percent + ether_extract_percent + ash_percent + ndf_percent - ndicp_percent)`

On a dry matter basis, `dry_matter_percent` is 100, so this matches the residual inside NRC Equation 2-4a. The implementation does not apply the digestibility factor or PAF. This is intentional: the public function estimates NFC composition and does not claim to estimate digestible NFC. No code change was required.

The source presents the equation on a dry matter basis. The function's same-basis input convention and as-fed calculation are general composition arithmetic; this review does not treat the NRC equation as direct evidence for a separate as-fed reporting convention.

## Assumptions and limitations

- Inputs must describe the same feed sample and reporting basis. The NRC equation is expressed as percent of dry matter.
- NDICP correction applies only to protein still included in the supplied NDF value; do not apply the correction twice.
- The residual is an indirect composition estimate. It does not measure starch, sugars, digestibility or available energy.
- NRC Equation 2-4a estimates truly digestible NFC by also applying a factor of 0.98 and a processing adjustment factor. This AnSciPy function does not perform those adjustments and must not be interpreted as tdNFC.
- The source equation's scope and feed-specific PAF cannot establish universal species or method applicability for all inputs accepted by the general function.
- This is source examination and mathematical comparison, not independent numerical, laboratory, experimental or expert validation.

## Registration decision

EQ-D20-0024 is registered `source_verified` with mathematical-derivation evidence for the composition residual within NRC Equation 2-4a. REF-0009 is marked partially reviewed for this chapter section only. The equation status does not claim that AnSciPy implements the full truly digestible NFC equation.
