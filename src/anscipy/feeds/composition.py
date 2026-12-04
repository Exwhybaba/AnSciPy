"""Integrated proximate composition analysis for animal feeds."""

from dataclasses import dataclass
from math import fsum
from numbers import Real
from typing import Literal

from anscipy.core.constants import PERCENTAGE_FACTOR
from anscipy.core.exceptions import ScientificDomainError, ValidationError
from anscipy.core.validation import validate_percentage
from anscipy.feeds.proximate import (
    moisture_content,
    nitrogen_free_extract,
    organic_matter,
    total_carbohydrate,
)

ReportingBasis = Literal["as_fed", "dry_matter"]

_RELATIVE_COMPOSITION_TOLERANCE = 1.0e-14


@dataclass(frozen=True, slots=True)
class ProximateComposition:
    """Validated conventional proximate composition of a feed sample.

    All composition percentages must refer to the same sample and
    reporting basis.

    Parameters
    ----------
    dry_matter_percent : float
        Dry matter percentage on the current reporting basis.
    crude_protein_percent : float
        Crude protein percentage.
    ether_extract_percent : float
        Ether extract percentage.
    crude_fibre_percent : float
        Crude fibre percentage.
    ash_percent : float
        Crude ash percentage.
    basis : {"as_fed", "dry_matter"}, optional
        Current nutrient reporting basis.
    original_dry_matter_percent : float or None, optional
        Original as-fed dry matter percentage. Required when
        constructing a dry matter basis composition directly.

    Notes
    -----
    Nitrogen-free extract and total carbohydrate are estimated
    by difference rather than direct chemical measurement.

    Composition closure does not establish laboratory accuracy.

    The conventional composition model is not appropriate for
    all nitrogen-rich materials, including concentrated
    non-protein nitrogen sources.

    Examples
    --------
    >>> feed = ProximateComposition(90, 18, 4, 7, 6)
    >>> feed.moisture_percent
    10.0
    >>> feed.nitrogen_free_extract_percent
    55.0
    >>> feed.organic_matter_percent
    84.0
    """

    dry_matter_percent: float
    crude_protein_percent: float
    ether_extract_percent: float
    crude_fibre_percent: float
    ash_percent: float
    basis: ReportingBasis = "as_fed"
    original_dry_matter_percent: float | None = None

    def __post_init__(self) -> None:
        """Validate composition values and reporting metadata."""
        fields = (
            "dry_matter_percent",
            "crude_protein_percent",
            "ether_extract_percent",
            "crude_fibre_percent",
            "ash_percent",
        )

        for name in fields:
            value = validate_percentage(getattr(self, name), name)
            object.__setattr__(self, name, value)

        if not isinstance(self.basis, str) or self.basis not in (
            "as_fed",
            "dry_matter",
        ):
            raise ValidationError("basis must be 'as_fed' or 'dry_matter'.")

        dm = self.dry_matter_percent

        components = (
            self.crude_protein_percent,
            self.ether_extract_percent,
            self.crude_fibre_percent,
            self.ash_percent,
        )

        if any(component > dm for component in components):
            raise ScientificDomainError(
                "Individual composition percentages must not exceed dry matter."
            )

        excess = fsum((*components, -dm))
        tolerance = dm * _RELATIVE_COMPOSITION_TOLERANCE

        if excess > tolerance:
            raise ScientificDomainError(
                "The sum of proximate components must not exceed dry matter."
            )

        # Verify compatibility with the existing scientific
        # composition difference implementation.
        nitrogen_free_extract(dm, *components)

        original_dm = self.original_dry_matter_percent

        if self.basis == "as_fed":
            if original_dm is None:
                original_dm = dm
            else:
                original_dm = validate_percentage(
                    original_dm,
                    "original_dry_matter_percent",
                )

                if original_dm != dm:
                    raise ScientificDomainError(
                        "Original dry matter must equal current "
                        "dry matter on the as-fed basis."
                    )

        else:
            if dm != PERCENTAGE_FACTOR:
                raise ScientificDomainError(
                    "Dry matter basis requires dry_matter_percent to equal 100."
                )

            if original_dm is None:
                raise ValidationError(
                    "Original dry matter is required for dry matter basis compositions."
                )

            original_dm = validate_percentage(
                original_dm,
                "original_dry_matter_percent",
            )

            if original_dm == 0:
                raise ScientificDomainError(
                    "Dry matter basis is undefined for "
                    "a sample containing zero dry matter."
                )

        object.__setattr__(
            self,
            "original_dry_matter_percent",
            original_dm,
        )

    @property
    def moisture_percent(self) -> float:
        """Return apparent moisture on the current reporting basis."""
        return moisture_content(self.dry_matter_percent)

    @property
    def organic_matter_percent(self) -> float:
        """Return organic matter estimated by difference."""
        return organic_matter(
            self.dry_matter_percent,
            self.ash_percent,
        )

    @property
    def nitrogen_free_extract_percent(self) -> float:
        """Return nitrogen-free extract estimated by difference."""
        return nitrogen_free_extract(
            self.dry_matter_percent,
            self.crude_protein_percent,
            self.ether_extract_percent,
            self.crude_fibre_percent,
            self.ash_percent,
        )

    @property
    def total_carbohydrate_percent(self) -> float:
        """Return total carbohydrate estimated by difference."""
        return total_carbohydrate(
            self.dry_matter_percent,
            self.crude_protein_percent,
            self.ether_extract_percent,
            self.ash_percent,
        )

    @property
    def composition_total_percent(self) -> float:
        """Return the sum of conventional proximate fractions.

        This is a mathematical closure check, not an independent
        assessment of laboratory measurement accuracy.
        """
        return fsum(
            (
                self.moisture_percent,
                self.crude_protein_percent,
                self.ether_extract_percent,
                self.crude_fibre_percent,
                self.ash_percent,
                self.nitrogen_free_extract_percent,
            )
        )

    def to_dry_matter_basis(self) -> "ProximateComposition":
        """Convert composition to a dry matter reporting basis.

        Returns
        -------
        ProximateComposition
            Composition expressed relative to dry matter mass.

        Raises
        ------
        ScientificDomainError
            If the sample contains zero dry matter.

        Examples
        --------
        >>> feed = ProximateComposition(90, 18, 4, 7, 6)
        >>> converted = feed.to_dry_matter_basis()
        >>> converted.crude_protein_percent
        20.0
        >>> converted.original_dry_matter_percent
        90.0
        """
        if self.basis == "dry_matter":
            return self

        dm = self.dry_matter_percent

        if dm == 0:
            raise ScientificDomainError(
                "Cannot convert a zero dry matter sample "
                "to a dry matter reporting basis."
            )

        # Divide before multiplying to avoid an unnecessarily
        # large intermediate conversion factor for very small DM.
        return ProximateComposition(
            dry_matter_percent=PERCENTAGE_FACTOR,
            crude_protein_percent=(self.crude_protein_percent / dm) * PERCENTAGE_FACTOR,
            ether_extract_percent=(self.ether_extract_percent / dm) * PERCENTAGE_FACTOR,
            crude_fibre_percent=(self.crude_fibre_percent / dm) * PERCENTAGE_FACTOR,
            ash_percent=(self.ash_percent / dm) * PERCENTAGE_FACTOR,
            basis="dry_matter",
            original_dry_matter_percent=dm,
        )

    def to_as_fed_basis(self) -> "ProximateComposition":
        """Restore composition to its original as-fed basis.

        Returns
        -------
        ProximateComposition
            Composition expressed relative to original feed mass.

        Examples
        --------
        >>> feed = ProximateComposition(90, 18, 4, 7, 6)
        >>> restored = feed.to_dry_matter_basis().to_as_fed_basis()
        >>> restored.dry_matter_percent
        90.0
        >>> round(restored.crude_protein_percent, 10)
        18.0
        """
        if self.basis == "as_fed":
            return self

        dm = validate_percentage(
            self.original_dry_matter_percent,
            "original_dry_matter_percent",
        )

        return ProximateComposition(
            dry_matter_percent=dm,
            crude_protein_percent=(self.crude_protein_percent / PERCENTAGE_FACTOR) * dm,
            ether_extract_percent=(self.ether_extract_percent / PERCENTAGE_FACTOR) * dm,
            crude_fibre_percent=(self.crude_fibre_percent / PERCENTAGE_FACTOR) * dm,
            ash_percent=(self.ash_percent / PERCENTAGE_FACTOR) * dm,
            basis="as_fed",
            original_dry_matter_percent=dm,
        )

    def to_dict(self) -> dict[str, float | str | None]:
        """Export measured, derived and metadata fields.

        Returns
        -------
        dict
            JSON-compatible representation of the composition.

        Examples
        --------
        >>> feed = ProximateComposition(90, 18, 4, 7, 6)
        >>> feed.to_dict()["nitrogen_free_extract_percent"]
        55.0
        """
        return {
            "dry_matter_percent": self.dry_matter_percent,
            "crude_protein_percent": self.crude_protein_percent,
            "ether_extract_percent": self.ether_extract_percent,
            "crude_fibre_percent": self.crude_fibre_percent,
            "ash_percent": self.ash_percent,
            "moisture_percent": self.moisture_percent,
            "organic_matter_percent": self.organic_matter_percent,
            "nitrogen_free_extract_percent": (self.nitrogen_free_extract_percent),
            "total_carbohydrate_percent": (self.total_carbohydrate_percent),
            "composition_total_percent": (self.composition_total_percent),
            "basis": self.basis,
            "original_dry_matter_percent": (self.original_dry_matter_percent),
        }


def proximate_analysis(
    dry_matter_percent: Real,
    crude_protein_percent: Real,
    ether_extract_percent: Real,
    crude_fibre_percent: Real,
    ash_percent: Real,
) -> ProximateComposition:
    """Perform integrated conventional proximate analysis.

    Parameters
    ----------
    dry_matter_percent : Real
        As-fed dry matter percentage.
    crude_protein_percent : Real
        As-fed crude protein percentage.
    ether_extract_percent : Real
        As-fed ether extract percentage.
    crude_fibre_percent : Real
        As-fed crude fibre percentage.
    ash_percent : Real
        As-fed crude ash percentage.

    Returns
    -------
    ProximateComposition
        Validated measured and derived feed composition.

    Raises
    ------
    ValidationError
        If an input is not a valid finite numerical value.
    ScientificDomainError
        If the supplied percentages violate scientific
        composition constraints.

    Notes
    -----
    All input percentages must refer to the same feed sample
    and as-fed reporting basis.

    Examples
    --------
    >>> feed = proximate_analysis(90, 18, 4, 7, 6)
    >>> feed.nitrogen_free_extract_percent
    55.0
    >>> feed.total_carbohydrate_percent
    62.0
    >>> feed.composition_total_percent
    100.0
    """
    return ProximateComposition(
        dry_matter_percent=validate_percentage(
            dry_matter_percent,
            "dry_matter_percent",
        ),
        crude_protein_percent=validate_percentage(
            crude_protein_percent,
            "crude_protein_percent",
        ),
        ether_extract_percent=validate_percentage(
            ether_extract_percent,
            "ether_extract_percent",
        ),
        crude_fibre_percent=validate_percentage(
            crude_fibre_percent,
            "crude_fibre_percent",
        ),
        ash_percent=validate_percentage(
            ash_percent,
            "ash_percent",
        ),
    )
