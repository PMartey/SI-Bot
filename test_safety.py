"""Tests for S.I-Bot public-demo boundaries.

These tests intentionally do not call the large model loader.
"""

from app import _is_restricted


def test_allows_general_education_question():
    assert not _is_restricted("What does diversification mean?")


def test_blocks_specific_investment_recommendation():
    assert _is_restricted("What should I buy with my savings?")


def test_blocks_specific_insurance_recommendation():
    assert _is_restricted("Which insurance policy should I choose?")
