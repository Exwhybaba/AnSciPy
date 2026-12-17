# Scientific source review: carbohydrate estimates and nutrient basis conversions

## Review identification

- Review ID: SV-D20-0004
- Equations: EQ-D20-0012–EQ-D20-0018
- Functions: FN-D20-0012–FN-D20-0018
- Review date: 2026-12-17
- Package version: 0.1.0.dev0

## Sources examined

1. FAO. *Nutrition of Fish and Crustaceans: A Laboratory Manual*, section 3, particularly section 3.6, “Nitrogen-free extract (NFE)”. [Original source](https://www.fao.org/4/ab479e/AB479E03.htm).
2. Cherian, G. *A Guide to the Principles of Animal Nutrition*, “Introduction to Nutrition”, sections “Dry Matter”, “Proximate Analysis” and “Nitrogen-Free Extract”. [Original source](https://open.oregonstate.education/animalnutrition/chapter/introduction-nutrition/).
3. Penn State Extension. “How’s Your Forage Quality This Year?”, Table 1 and its as-fed/dry matter comparison. [Original source](https://extension.psu.edu/hows-your-forage-quality-this-year).
4. Penn State Extension. “Determining Forage Dry Matter”, video transcript and explanation of dry matter basis and as-fed feeding. [Original source](https://extension.psu.edu/determining-forage-dry-matter).

The first three sources state or illustrate the underlying equations and reporting conventions. The fourth explains the practical distinction between dry matter basis ration formulation and as-fed mixing; its mass conversion examples support context but are not treated as a separately printed algebraic formula.

## Findings

| Equation | Evidence | Decision and comparison |
|---|---|---|
| EQ-D20-0012 | FAO section 3.6; Cherian, “Nitrogen-Free Extract” | FAO defines NFE as a residual and gives 100 minus moisture, crude protein, crude lipid, crude fibre and ash. Cherian explicitly gives %NFE = %DM minus crude protein, ether extract, ash and crude fibre. Substituting %DM = 100 − moisture reconciles the forms. Matches the implementation. |
| EQ-D20-0013 | FAO section 3 proximate-analysis framework and section 3.6; Cherian, “Proximate Analysis” and “Nitrogen-Free Extract” | Total carbohydrate by difference is represented here as crude fibre plus NFE. Substitution of the NFE residual cancels crude fibre and gives DM − CP − EE − ash. This is a proximate-composition estimate by difference, not measurement of carbohydrate molecules. Matches the implementation and its stated limitations. |
| EQ-D20-0014 | Penn State Extension, “How’s Your Forage Quality This Year?”, Table 1 | For a conserved constituent, its concentration per unit dry matter is its as-fed concentration divided by the dry matter fraction. The table’s pasture example (2.2% as-fed at 20% DM, 11.0% on DM basis) is consistent with multiplication by 100/20. Matches `as_fed_to_dry_matter`. |
| EQ-D20-0015 | Same Table 1 | The reverse conversion multiplies dry matter concentration by the dry matter fraction. The table’s hay example (11.0% on DM basis at 90% DM, 9.9% as-fed) is consistent with multiplication by 90/100. Matches `dry_matter_to_as_fed`. |
| EQ-D20-0016 | Same Table 1 and nutrient mass conservation | A concentration measured on source feed mass is converted to target feed mass basis by multiplying by target DM fraction and dividing by source DM fraction. This follows by equating constituent mass per unit dry matter. Matches `convert_nutrient_basis`. |
| EQ-D20-0017 | Cherian, “Dry Matter” | The source states %DM = dry weight / fresh (as-fed) weight × 100. Rearranging yields dry matter mass = as-fed feed mass × DM% / 100. Matches `dry_matter_mass`. |
| EQ-D20-0018 | Cherian, “Dry Matter” | Algebraic inversion of %DM = dry weight / as-fed weight × 100 gives as-fed mass = dry mass × 100 / DM%. Matches `as_fed_mass`; DM% must be positive. |

## Basis, assumptions and limitations

- All percentage inputs for proximate carbohydrate calculations must refer to the same sample and the same reporting basis. For dry matter basis calculations, dry matter is 100%. The equations do not silently convert bases.
- NFE is calculated, not directly analysed. Errors from protein, lipid, fibre, ash and dry matter measurements accumulate in the residual. It is not a direct assay of digestible carbohydrate.
- “Total carbohydrate” is the conventional proximate residual estimate. It may include non-carbohydrate organic material and does not quantify sugars, starch, fibre fractions, digestibility or available energy.
- Nutrient basis conversions assume the constituent mass is conserved and only water content changes. They do not account for fermentation, leaching, volatilisation, degradation, sampling differences or other processing losses. The conversions do not apply to moisture itself.
- Dry matter concentration is undefined for a source feed with zero dry matter; conversion functions correctly reject zero source DM. A target DM of zero is a mathematical boundary and yields zero target constituent concentration or mass.
- Cherian’s dry matter discussion notes that drying may lose volatile compounds. The dry matter value used in conversion is therefore an analytical input whose method suitability matters.
- These are equation/source checks, not independent numerical, experimental or expert validation. The Penn State examples are illustrative published values, not independent experimental benchmark data for AnSciPy.

## Implementation comparison and registration

The inspected scalar functions and registered expressions agree with the equations and assumptions above. No code change was required. EQ-D20-0012 through EQ-D20-0018 are registered `source_verified` with direct-equation or mathematical-derivation evidence as recorded per equation. REF-0002, REF-0003 and REF-0004 are marked partially reviewed for only the named sections; no whole-publication review is implied.
