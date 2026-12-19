# Total phosphorus determination in animal feeding stuffs: source review

**Review date:** 2026-12-19
**Selected method:** Photometric total phosphorus method in Commission Regulation (EC) No 152/2009, Annex III, Part N, as amended by Commission Implementing Regulation (EU) 2024/771.
**Software boundary:** Post-measurement mass-balance calculation only.

## Decision and sources

The official EU feed-control method provides a publicly accessible description of a molybdovanadate photometric method for **total phosphorus**, including sample preparation branches, calibration, calculation outcome and repeatability limits. This supports a calculator from calibration-derived concentration for the ordinary 500 mL digest path. It does not mean AnSciPy performs or validates the analytical procedure; regulatory applicability is jurisdictional.

ISO 6491:1998 is the directly relevant ISO standard. ISO's catalogue identifies edition 2 (December 1998), published and under review, with scope for feed below 50 g/kg P; it advises gravimetry for higher P. The full controlled ISO text was not available, so no ISO clause or equation is claimed verified. ISO 27085:2009 includes phosphorus by ICP-AES in its title and scope, but is a different instrument method and is not the source for this photometric calculator. ISO 6869 concerns other minerals by atomic absorption and is not a phosphorus method. No AOAC primary method text was examined; no AOAC method is claimed or implemented.

The selected official EU method states that it determines total P in feed and is particularly appropriate for low-P products; for P-rich products it advises that a gravimetric method may be used. Organic feed is mineralised by dry combustion; mineral compounds and liquids by acid digestion. The acid solution reacts with molybdovanadate and is read at 430 nm. Calibration is linear from 0 to 40 µg P/mL; dilute the sample aliquot to no more than 40 µg/mL. The routine sample solution is 500 mL. A separate procedure is specified for cooked feed, flax products, and other mucilage or colloidal materials.

The regulation says to determine the amount of phosphorus from the calibration curve and express it as a percentage of the sample; it does not print a single algebraic expression for routine dilution arithmetic. The software equation is an independent dimensional derivation, not a quotation from the source.

## Calculation and units

Let `C` be calibration-derived elemental phosphorus concentration in the diluted sample solution (µg/mL), `D` the subsequent aliquot dilution ratio, `V` the volume representing the complete sample digest (mL), and `m` the original sample mass (g). The represented P mass is `C * D * V` micrograms. Since 1 g = 1,000,000 µg and percent is mass fraction × 100:

```text
P (%) = C (µg/mL) * D * V (mL) / (10,000 * m (g))
```

For the routine method, `V = 500 mL`. Synthetic example: `C = 20 µg/mL`, `D = 10`, `V = 500 mL`, `m = 1 g` gives 100,000 µg = 0.1 g P in 1 g sample, or 10.0% P. `g/kg = 10 * percent`; `mg/kg = 10,000 * percent`. The result is elemental P; no P2O5 conversion is performed.

The method uses a reagent reference for optical-density measurement. The software accepts the concentration determined through the laboratory calibration and does not perform calibration fitting, reagent blank subtraction, sample blank correction, or signal interpretation. Negative concentrations are rejected, never clamped to zero. No detection limit, quantification limit, or acceptance threshold is invented.

## Duplicate repeatability

The regulation allows at most 3% difference relative to the higher result below 5% P, or 0.15 percentage points at or above 5% P. The software selects the regime from the arithmetic mean of the pair; this explicit convention handles pairs straddling 5%, and laboratories should confirm their reporting interpretation. Passing this numerical comparison does not prove method compliance or broader quality-system performance.

## Matrix applicability

The source describes animal feed generally, explicitly distinguishes organic feed from mineral compounds and liquids for digestion, and gives a special preparation path for cooked feed and mucilage/colloidal materials. It does not individually list the candidate ingredients below.

| Matrix | Assessment |
|---|---|
| Poultry, broiler, layer and fish feeds | Within the broad feed class; method performance for the particular matrix/lab remains to be verified. |
| Maize, soybean meal, groundnut cake, wheat offal | Organic-feed path is a plausible fit; these ingredients are not individually enumerated. Verify preparation and recovery. |
| Bone meal, DCP, MCP | Mineral-compound digestion is described. These may be P-rich; gravimetry may be preferable under the source's scope note. |
| Mineral premixes | Mineral-compound path may fit; concentration, matrix effects, and dilution need verification. |
| Limestone | Mineral-compound path exists, but matrix performance is unestablished. Do not infer Ca content or nutritional Ca:P availability. |
| Mucilage-rich/cooked feed | Special preparation exists; this implementation does not represent that branch. |

Potential applicability is not validation for a particular sample, instrument, jurisdiction, or decision. Total P is not inorganic, available, digestible, or phytate P; no nutritional Ca:P ratio is calculated.

## Implementation and evidence limits

The calculator accepts calibration-derived µg P/mL, sample mass in g, sample-solution volume in mL, and an aliquot dilution ratio. The default 500 mL is the routine EU method volume; other values require a separately justified method. The method-specific duplicate limits are implemented, with the mean-based regime convention above. Tests are independently calculated synthetic arithmetic cases.

The software does not digest samples, fit calibration curves, select photometric versus gravimetric methods, assess specifications, or establish accuracy. No laboratory dataset, interlaboratory validation, accreditation, or expert review is claimed.

## References

1. Commission Regulation (EC) No 152/2009, Annex III, Part N, as amended by Commission Implementing Regulation (EU) 2024/771. [Official EUR-Lex text](https://eur-lex.europa.eu/eli/reg_impl/2024/771/oj/eng).
2. ISO 6491:1998, *Animal feeding stuffs — Determination of phosphorus content — Spectrometric method*, edition 2, December 1998. [ISO catalogue](https://www.iso.org/standard/12864.html).
3. ISO 27085:2009, *Animal feeding stuffs — Determination of calcium, sodium, phosphorus, magnesium, potassium, iron, zinc, copper, manganese, cobalt, molybdenum, arsenic, lead and cadmium by ICP-AES*. [ISO catalogue](https://www.iso.org/standard/51114.html).
