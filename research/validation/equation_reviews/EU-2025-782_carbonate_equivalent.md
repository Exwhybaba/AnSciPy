# Feed carbonate content as calcium carbonate equivalent

**Review ID:** SV-D02-0002
**Equation:** EQ-D02-0002
**Function:** FN-D02-0002 (`carbonate_equivalent_from_calcimeter`)
**Review date:** 2026-12-19
**Reference:** REF-0012, Commission Implementing Regulation (EU) 2025/782

## Source and equation

The official EUR-Lex text was examined, Annex Part P, sections 1, 2, 5, 6 and
7. Section 6 gives:

`X = V × 100 / (V₁ × 2m)`

where `X` is percent by mass of carbonates expressed as CaCO3, `V` is the CO2
volume released by the sample portion in mL, `V₁` is the CO2 volume released
by 0.5 g pure CaCO3 in mL, and `m` is sample portion mass in g. The function
implements this equation directly. Section 5 requires the sample run to be
compared with the 0.5 g CaCO3 control under the same conditions; section 7
requires matched conditions so temperature and pressure corrections are not
needed.

## Scope and limitations

Part P determines carbonates in feed conventionally expressed as calcium
carbonate and expressly excludes feed where iron carbonate is present. It
uses a Scheibler-Dietrich apparatus or equivalent calcimeter. The returned
value is carbonate equivalent, not elemental calcium concentration and not
proof of chemical purity as CaCO3 when other carbonates are present. This
function only calculates from measured gas volumes; it does not implement
sample preparation, gas collection, instrument control, or matrix validation.
The method's regulatory acceptance is jurisdiction-specific; this review
does not claim local regulatory approval or laboratory accreditation.

## Independent arithmetic check

The equation was evaluated separately from the implementation. For
`V=100 mL`, `V₁=100 mL`, and `m=0.5 g`, `X=100%`. For `V=80 mL`,
`V₁=100 mL`, and `m=1 g`, `X=40%`. These are hand-calculated synthetic
checks of software arithmetic, not analytical measurements or independent
validation of the calcimeter method.

## Conclusion

The official source directly supports the registered calculation and units.
The equation is marked source verified for this calculation only. Independent
laboratory validation, experimental validation, and expert review remain
pending.
