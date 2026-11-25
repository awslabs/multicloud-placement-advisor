"""Referential integrity tests across all JSON configuration files.

What is being tested:
    Cross-file referential integrity for questions.json, drivers.json,
    factors.json, requirements.json, synergies.json, and model_config.json.
    Every factor ID, driver ID, and synergy reference must resolve to a real
    entity. Every requirement must have activation criteria and examples. Every
    assessment question must have a corresponding knowledge file.

Why these tests exist:
    Config files are edited independently by different contributors. A factor or
    driver ID that one file uses and another does not define is a dangling
    reference; these tests catch it at test time rather than at API call time.

How the tests work:
    Loads real config data via session-scoped fixtures from conftest.py (no
    mocks).  Each test class checks one direction of a cross-file reference:
    collects the set of valid IDs from the target file, then verifies every
    reference in the source file resolves to that set.

What is NOT covered:
    - Value ranges (whether a factor weight of 99.0 is reasonable)
    - Config persistence to S3 or config versioning/generation logic
      (covered in tests/backend/test_config_validation.py)
    - Runtime config loading or cache behaviour
"""

from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).resolve().parent.parent.parent / "data" / "knowledge" / "questions"


class TestFactorReferences:
    """Every factor ID referenced elsewhere must exist in factors.json."""

    def test_all_question_factors_exist(self, all_questions, factors_data):
        """Every factor ID in questions.json affectedFactors exists in factors.json."""
        valid_factor_ids = {f["id"] for f in factors_data["factors"]}
        missing = []
        for q in all_questions:
            for fid in q.get("affectedFactors", []):
                if fid not in valid_factor_ids:
                    missing.append((q["id"], fid))
        assert not missing, f"Questions reference unknown factors: {missing}"

    def test_all_driver_factors_exist(self, drivers_data, factors_data):
        """Every factor in driver factorWeights exists in factors.json."""
        valid_factor_ids = {f["id"] for f in factors_data["factors"]}
        # A driver's factorWeights map factor IDs to the weights used to aggregate the driver score.
        missing = []
        for d in drivers_data["drivers"]:
            for fid in d.get("factorWeights", {}):
                if fid not in valid_factor_ids:
                    missing.append((d["id"], fid))
        assert not missing, f"Drivers reference unknown factors: {missing}"


class TestDriverReferences:
    """Every driver ID referenced elsewhere must exist in drivers.json."""

    def test_all_requirement_drivers_exist(self, requirements_data, drivers_data):
        """Every driver in requirements.json affectedDrivers exists in drivers.json."""
        valid_driver_ids = {d["id"] for d in drivers_data["drivers"]}
        # An activated requirement adds its difficulty to the drivers it lists.
        missing = []
        for r in requirements_data["requirements"]:
            for did in r.get("affectedDrivers", []):
                if did not in valid_driver_ids:
                    missing.append((r["id"], did))
        assert not missing, f"Requirements reference unknown drivers: {missing}"


class TestSynergyReferences:
    """Every factor and driver in synergies.json must exist."""

    def test_all_synergy_factors_exist(self, synergies_data, factors_data):
        """Every condition factorId in synergies.json exists in factors.json."""
        valid_factor_ids = {f["id"] for f in factors_data["factors"]}
        # Synergy conditions compare factor scores against thresholds.
        missing = []
        for syn in synergies_data["synergies"]:
            for cond in syn.get("conditions", []):
                fid = cond.get("factorId")
                if fid and fid not in valid_factor_ids:
                    missing.append((syn["id"], fid))
        assert not missing, f"Synergies reference unknown factors: {missing}"

    def test_all_synergy_drivers_exist(self, synergies_data, drivers_data):
        """Every affectedDrivers entry in synergies.json exists in drivers.json."""
        valid_driver_ids = {d["id"] for d in drivers_data["drivers"]}
        # A synergy's bonus applies to the drivers it lists.
        missing = []
        for syn in synergies_data["synergies"]:
            for did in syn.get("affectedDrivers", []):
                if did not in valid_driver_ids:
                    missing.append((syn["id"], did))
        assert not missing, f"Synergies reference unknown drivers: {missing}"


class TestRequirementCompleteness:
    """Every requirement must have activation criteria and examples."""

    def test_all_requirements_have_activation_criteria(self, requirements_data):
        """Every requirement has a non-empty activationCriteria string."""
        # Activation criteria tell the AI requirement analysis when a requirement applies.
        missing = []
        for r in requirements_data["requirements"]:
            criteria = r.get("activationCriteria", "")
            if not criteria or not criteria.strip():
                missing.append(r["id"])
        assert not missing, f"Requirements missing activationCriteria: {missing}"

    def test_all_requirements_have_examples(self, requirements_data):
        """Every requirement has at least one example."""
        # Examples are included in the AI requirement analysis prompt.
        missing = []
        for r in requirements_data["requirements"]:
            examples = r.get("examples", [])
            if not examples:
                missing.append(r["id"])
        assert not missing, f"Requirements missing examples: {missing}"


class TestKnowledgeCoverage:
    """Every assessment question must have a corresponding knowledge file."""

    def test_every_question_has_knowledge_file(self, all_questions):
        """Each of the 41 question IDs has a corresponding .md file in data/knowledge/questions/."""
        # The AI prompts read each question's knowledge file for its domain context.
        missing = []
        for q in all_questions:
            qid = q["id"]
            path = KNOWLEDGE_DIR / f"{qid}.md"
            if not path.exists():
                missing.append(qid)
        assert not missing, f"Questions missing knowledge files: {missing}"
        # The question set has 41 questions; adding or removing one means updating this count.
        assert len(all_questions) == 41, f"Expected 41 questions, got {len(all_questions)}"
