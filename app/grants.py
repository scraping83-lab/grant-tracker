"""Grant ledger helpers for Meridian Grants."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Grant:
    grant_id: str
    grantee: str
    amount_cents: int
    awarded_on: date


def total_awarded(grants, since=None):
    """Sum the awarded amounts, optionally only grants awarded on or after `since`."""
    return sum(g.amount_cents for g in grants if since is None or g.awarded_on >= since)


def largest(grants):
    """Return the grant with the highest amount, or None."""
    return max(grants, key=lambda g: g.amount_cents, default=None)
