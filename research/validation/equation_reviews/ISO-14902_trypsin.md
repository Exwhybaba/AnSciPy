# ISO 14902:2001 trypsin assay calculation review

**Review ID:** SV-D02-0004
**Equations:** EQ-D02-0004 and EQ-D02-0005
**Functions:** FN-D02-0004 (`trypsin_inhibition_percent`) and FN-D02-0005 (`trypsin_inhibitor_activity_mg_per_g`)
**Review date:** 2026-12-19
**Reference:** REF-0014, ISO 14902:2001

## Source and scope

The maintainer supplied a text extraction and a PDF copy identifying ISO
14902:2001, *Animal feeding stuffs — Determination of trypsin inhibitor
activity of soya products*. The PDF pages containing clauses 9–11 and Annex A
were inspected directly using layout-preserving text extraction. This resolved
the clause 10.2 equation layout and exponent missing from the text extract.
The publication identity is consistent with the title page, but provenance
and licensing of the supplied copy were not independently authenticated. No
protected standard text is reproduced here.

The method is specified for soya products, uses extraction at pH 9.5, measures
residual trypsin activity with L-BAPA, and reads absorbance at 410 nm. The
standard defines TIA as inhibited trypsin mass divided by sample mass, in
mg/g, and states a detection limit of 0.5 mg/g. The software implements
post-measurement calculations only.

## Working-solution check and inhibition percentage

Clause 9.4 specifies a blank-corrected working-solution absorbance response
of 0.380 ± 0.050. The helper reports the response and whether it falls within
the inclusive interval 0.330–0.430. This control check alone does not establish
assay validity.

Clause 10.1 calculates inhibition from the blank-corrected standard and
sample absorbances:

```text
i (%) = [(Ar - Abr) - (As - Abs)] / (Ar - Abr) * 100
```

The direct calculation is implemented in `trypsin_inhibition_percent`. The
blank-corrected standard response must be positive. Absorbances must be
finite and nonnegative. The calculated percentage is returned without
clipping to 0–100 so measurements outside that range remain visible for
laboratory review.

## TIA result calculation

Clause 10.2 expresses TIA in mg/g using inhibition percentage `i`, trypsin
mass `m1`, extract dilution term `f1`, conversion factor `f2`, and test-sample
mass `m0`:

```text
TIA = i * m1 * f1 * f2 / (100 * m0)
```

Direct inspection of the PDF confirms `f1 = 10000 / V`, where `V` is the
volume in millilitres selected from Annex A, and `f2 = 2.8 × 10^-4`. The
implementation accepts `i`, `m1`, `V`, and `m0`, applies those source-defined
terms, and rounds to the nearest 0.1 mg/g using half-up rounding. It requires
an inhibition percentage from 0 to 100 and positive masses and extract
volume. The caller must choose `V`; the function does not select a dilution
from expected TIA, apply the method detection limit, or decide whether to
report below that limit.

The annex dilution examples provide a consistency check on the formula: at
50% inhibition, 27 mg trypsin, 1 g sample mass, and V=76 mL, the result rounds
to 0.5 mg/g; V=38 mL gives 1.0 mg/g. These are arithmetic checks, not
measurements or analytical validation.

The standard's precision table reports results for particular soya and
toasted-soya test materials. Its table layout and mapping of repeatability
limits to sample categories require separate visual review before encoding a
duplicate acceptance rule; no repeatability rule is implemented here.

## Conclusion and evidence limits

Clauses 9.4, 10.1, and 10.2 support the registered calculations and control
check. The source is only partially reviewed because the supplied copy's
provenance and redistribution permission remain unverified. No independent
numerical validation, laboratory validation, experimental validation, or
expert review is claimed. Synthetic tests establish software behavior only.
The stated soya-product scope is not generalized to other feed materials.
