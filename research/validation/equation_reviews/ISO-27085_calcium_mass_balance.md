# Calcium digest mass-balance cross-check

**Review ID:** SV-D02-0001
**Equation:** EQ-D02-0001
**Function:** FN-D02-0001 (`calcium_from_digest`)
**Review date:** 2026-12-19
**Reference:** REF-0011, ISO 27085:2009

## Source and scope

Clause 10.4, printed page 11, Equation 10 was examined in the ISO text extract
and PDF copy supplied by the maintainer. The equation expresses elemental
content in mg/kg as blank-corrected filtrate concentration (mg/L) multiplied
by total extract volume (L), divided by sample mass (kg). It instructs the
analyst to account for dilution where applicable. This directly supports the
mass-balance structure implemented by `calcium_from_digest`, including its
blank correction and dilution multiplier. Pint performs the unit conversion.

The clause defines the sample mass as corrected for water content and says
pre-dried or freeze-dried results need a fresh-weight correction. The function
does not perform that ISO-specific sample preparation or moisture correction.
The caller must supply sample mass and choose the reporting basis consistently.
The function also does not implement digestion, ICP-AES calibration, standard
addition, interference control, or analytical quality control.

## Applicability and limitations

ISO 27085:2009 describes an ICP-AES procedure for minerals including calcium
in animal feeding stuffs. Its scope notes that the procedure can be used for
products with more than 5% mineral content, while other more precise
techniques are available. This is a material caution for limestone and other
high-calcium mineral products. This equation review does not recommend the
method for those matrices or establish any laboratory's method fitness.

The ISO catalogue identifies ISO 27085:2009 as withdrawn. The supplied local
copy's authenticity was not independently established. The source is recorded
as a historical cross-check of equation arithmetic only; it is not represented
as a current method recommendation or evidence of compliance. No analytical
result, independent numerical validation, laboratory validation, experimental
validation, or expert review is claimed.

## Conclusion

The source equation directly corroborates the blank-corrected concentration
× extract volume ÷ sample mass calculation and the need to include applicable
dilution. The AnSciPy function's equation is therefore marked source verified
for this limited arithmetic relationship. Evidence for method implementation
and applicability remains pending.
