"""Hypothesis profiles for property-based tests."""

from hypothesis import settings

# CI profile: more examples for thorough coverage.
settings.register_profile("ci", max_examples=500, deadline=None)

# Dev profile: fast feedback during local development.
settings.register_profile("dev", max_examples=50, deadline=None)

# Default to dev profile; CI overrides via --hypothesis-profile=ci.
settings.load_profile("dev")
