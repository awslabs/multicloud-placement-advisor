# The Report File

**Download Full Report** on the Results page saves one analysis as a JSON file, `report-<name>-<date>.json`. It holds everything the Results page shows: the inputs, the results and the configuration that produced them.

This page describes the file's schema: every field, the type of value it holds, and what that value is. Use it when you, or an AI you work with, read report files as a data source for another tool or mine them for analysis. How each result is worked out is in [Calculation Methods](./calculation-methods.md) and the concept pages this page links to.

---

## Words used in this guide

- **Report file** — the JSON file **Download Full Report** saves. The PDF audit report carries a copy of the same file inside it (see [The PDF Audit Report](./audit-report.md)).
- **Field** — one named value in the file, such as `exported_at`. A field inside another is written with a dot: `workload_context.name`.
- **Object** — a set of named fields in curly brackets `{ }`. **Map** — an object whose field names are ids, such as `{"DRV001": 3, "DRV002": 5}`. **List** — values in square brackets `[ ]`.
- **Id** — the short code that names an item: a question (`WCQ001`, `DPQ_G001`), a factor (`F001`), a driver (`DRV001`), a requirement (`REQ001`) or a provider (`aws`, `oracle-cloud`).
- **Tier** — `Small`, `Medium` or `Large`: how strongly something applies.
- **AI value** — a value the analysis AI proposed. **User value** — a value changed in Review and Adjust.
- **Unvalidated answer** — a Yes answer kept without a check result. Its values come from the Rank-Order Centroid (ROC) method (see [Calculation Methods](./calculation-methods.md)).

---

## In short

- A report file is one JSON object with ten top-level fields: the file's version and date, the five input fields a scenario file also holds, the results (`analysis_results`), the analysis metadata, and a copy of the configuration (`model_configuration`).
- `analysis_results` holds the final numbers, with every Review and Adjust change already applied. `review_edits` holds the changes made in Review and Adjust, each next to the AI's original.
- [The file at a glance](#the-file-at-a-glance) shows the whole structure, with a link to each part's description.
- Every part of the file names items by id. The names and texts behind the ids are in `model_configuration`, and provider names are in `workload_context.provider_labels`.
- A report is never recalculated. Uploading it with **Upload Analysis Report** shows the same results, so the file is a fixed record of one analysis.

---

## The file at a glance

The outline below shows the whole file in JSON form. Each name that links goes to its description. A value shows the type a field holds: `"text"`, a number (`0`) or `true` for true or false. `<…>` stands for an id used as a field name. Where a map or list holds many entries, the first is shown in full and an entry marked `…` stands for the rest.

<pre>
{
  "<a href="#the-top-level">report_version</a>": "text",
  "<a href="#the-top-level">exported_at</a>": "text",
  "<a href="#workload_context">workload_context</a>": {
    "name": "text",
    "description": "text",
    "current_provider": "text",
    "target_platforms": [ "text", "… one per target" ],
    "operating_model": "text",
    "provider_labels": {
      "&lt;provider id&gt;": "text",
      "…": "one per target and the current provider"
    }
  },
  "<a href="#question_responses">question_responses</a>": [
    {
      "question_id": "text",
      "answer": true,
      "confidence": "text",
      "workload_answer": "text",
      "provider_answers": {
        "&lt;provider id&gt;": "text",
        "…": "one per provider answered for"
      },
      "severity_tier": "text",
      "supporting_finding_id": "text",
      "supporting_evidence": "text",
      "<a href="#provider_tiers">provider_tiers</a>": [
        {
          "provider": "text",
          "severity_tier": "text",
          "is_sufficient": true,
          "rationale": "text"
        },
        "… one per provider answered for"
      ]
    },
    "… one per answered question"
  ],
  "<a href="#driver_priorities">driver_priorities</a>": {
    "&lt;driver id&gt;": 0,
    "…": "one per driver"
  },
  "<a href="#review_edits">review_edits</a>": {
    "<a href="#factor_edits">factor_edits</a>": [
      {
        "question_id": "text",
        "factor_id": "text",
        "tier": "text",
        "value": 0,
        "ai_tier": "text",
        "ai_value": 0,
        "sign": 0,
        "source": "text",
        "rationale": "text",
        "ai_rationale": "text",
        "unvalidated": true,
        "unvalidated_resolution": "text"
      },
      "… one per change"
    ],
    "<a href="#requirement_edits">requirement_edits</a>": [
      {
        "question_id": "text",
        "requirement_id": "text",
        "linked": true,
        "ai_linked": true,
        "tier": "text",
        "score": 0,
        "ai_tier": "text",
        "ai_score": 0,
        "rationale": "text",
        "ai_rationale": "text",
        "ai_quote": "text",
        "ai_condition": "text",
        "unvalidated": true,
        "unvalidated_resolution": "text"
      },
      "… one per change"
    ],
    "<a href="#gravity_edits">gravity_edits</a>": [
      {
        "question_id": "text",
        "provider": "text",
        "tier": "text",
        "score": 0,
        "ai_tier": "text",
        "ai_score": 0,
        "rationale": "text",
        "ai_rationale": "text",
        "unvalidated": true,
        "unvalidated_resolution": "text"
      },
      "… one per change"
    ]
  },
  "<a href="#question_completion">question_completion</a>": {
    "&lt;question id&gt;": "text",
    "…": "one per question recorded"
  },
  "<a href="#analysis_results">analysis_results</a>": {
    "stage": "text",
    "overall_score": 0,
    "interpretation": "text",
    "category": "text",
    "<a href="#readiness">readiness</a>": {
      "band": {
        "min": 0,
        "category": "text",
        "status": "text"
      },
      "bands": [
        {
          "min": 0,
          "category": "text",
          "status": "text"
        },
        "… one per band"
      ]
    },
    "<a href="#driver_assessments-and-driver_details">driver_assessments</a>": {
      "&lt;driver id&gt;": {
        "score": 0,
        "priority": 0,
        "difficulty": 0,
        "difficulty_impact": 0,
        "difficulty_divisor": 0,
        "difficulty_provenance": {
          "source": "text",
          "requirement_ids": [ "text", "… one per requirement" ]
        },
        "factor_adjustment": 0,
        "synergy_bonus": 0,
        "base_score": 0,
        "driver_min": 0,
        "driver_max": 0
      },
      "…": "one per driver"
    },
    "<a href="#driver_assessments-and-driver_details">driver_details</a>": {
      "&lt;driver id&gt;": {
        "name": "text",
        "final_score": 0,
        "priority": 0,
        "formula": "text",
        "overall_weight": 0,
        "overall_weighted_contribution": 0,
        "factor_adjustment_bounds": {
          "min": 0,
          "max": 0
        },
        "base_score_bound": { "…": "the working behind driver_min and driver_max" },
        "contributing_factors": {
          "&lt;factor id&gt;": {
            "name": "text",
            "factor_score": 0,
            "weight": 0,
            "contribution": 0,
            "effect": "text",
            "rationale": "text"
          },
          "…": "one per factor the driver weights"
        },
        "…": "and the same numbers as driver_assessments"
      },
      "…": "one per driver"
    },
    "driver_priorities": {
      "&lt;driver id&gt;": 0,
      "…": "one per driver"
    },
    "<a href="#factor_assessments">factor_assessments</a>": {
      "&lt;factor id&gt;": {
        "score": 0,
        "interpretation": "text",
        "contributing_questions": [
          {
            "question_id": "text",
            "impact": 0,
            "tier": "text",
            "source": "text",
            "sign": 0,
            "rationale": "text",
            "link_rationale": "text",
            "magnitude_breakdown": { "…": "the working behind the value" }
          },
          "… one per answer that moves the factor"
        ]
      },
      "…": "one per factor"
    },
    "<a href="#factor_driver_weights">factor_driver_weights</a>": {
      "&lt;factor id&gt;": {
        "name": "text",
        "drivers": {
          "&lt;driver id&gt;": {
            "weight": 0,
            "driver_name": "text"
          },
          "…": "one per driver the factor feeds"
        }
      },
      "…": "one per factor"
    },
    "<a href="#question_impacts">question_impacts</a>": {
      "&lt;question id&gt;": {
        "text": "text",
        "short_label": "text",
        "context": "text",
        "answer": true,
        "workload_answer": "text",
        "provider_answers": {
          "&lt;provider id&gt;": "text",
          "…": "one per provider answered for"
        },
        "category": "text",
        "decision_type": "text",
        "linked_factors": [ "text", "… one per factor" ],
        "neutral_factors": [ "text", "… one per factor" ],
        "impact_rationales": {
          "&lt;factor id&gt;": "text",
          "…": "one per linked factor"
        }
      },
      "…": "one per answered question"
    },
    "<a href="#requirement_assessments">requirement_assessments</a>": [
      {
        "requirement_id": "text",
        "requirement_text": "text",
        "applicable": true,
        "difficulty_level": 0,
        "difficulty_max": 0,
        "difficulty_tier": "text",
        "affected_drivers": [ "text", "… one per driver" ],
        "activated_drivers": {
          "&lt;driver id&gt;": "text",
          "…": "one per driver affected"
        },
        "informing_questions": [ "text", "… one per linked answer" ],
        "informing_question_tiers": {
          "&lt;question id&gt;": "text",
          "…": "one per linked answer"
        },
        "informing_question_scores": {
          "&lt;question id&gt;": 0,
          "…": "one per linked answer"
        },
        "informing_question_rationales": {
          "&lt;question id&gt;": "text",
          "…": "one per linked answer"
        },
        "informing_question_quotes": {
          "&lt;question id&gt;": "text",
          "…": "one per linked answer"
        },
        "informing_question_conditions": {
          "&lt;question id&gt;": "text",
          "…": "one per linked answer"
        },
        "informing_question_unvalidated": [ "text", "… one per unvalidated answer" ],
        "link_assessments": {
          "&lt;question id&gt;": {
            "linked": true,
            "reason": "text",
            "decided_by": "text"
          },
          "…": "one per Yes answer judged"
        },
        "notes": "text",
        "source": "text",
        "field_provenance": {
          "&lt;field name&gt;": "text",
          "…": "one per field"
        }
      },
      "… one per requirement"
    ],
    "<a href="#provider_gravity">provider_gravity</a>": {
      "highest_gravity_provider": "text",
      "equivalent_candidates": [ "text", "… one per provider tied on top" ],
      "current_provider": "text",
      "gravity_max_possible": 0,
      "<a href="#provider_rankings">provider_rankings</a>": [
        {
          "provider": "text",
          "total_score": 0,
          "gravity_bonus": 0,
          "gravity_score": 0,
          "gravity_details": {
            "&lt;driver id&gt;": {
              "score": 0,
              "driver_name": "text",
              "<a href="#provider_rankings">sources</a>": [
                {
                  "question_id": "text",
                  "short_label": "text",
                  "question_text": "text",
                  "score": 0,
                  "tier": "text",
                  "score_source": "text",
                  "score_rationale": "text",
                  "weighted_gravity": 0,
                  "priority": 0,
                  "formula": "text",
                  "rationale": "text",
                  "scored_provider": "text",
                  "inverted": true,
                  "weighting_source": "text",
                  "rationale_source": "text",
                  "requirement_ids": [ "text", "… …" ]
                },
                "… one per answer that gives the provider gravity on the driver"
              ]
            },
            "…": "one per driver the provider has gravity on"
          },
          "strengths": [ "text", "… one per tie in the provider&#x27;s favour" ],
          "considerations": [ "text", "… one per risk" ],
          "<a href="#risk_sources">risk_sources</a>": [
            {
              "driver_id": "text",
              "driver_name": "text",
              "kind": "text",
              "question_id": "text",
              "short_label": "text",
              "provider": "text",
              "gravity": 0,
              "rationale": "text",
              "config_rationale": "text",
              "credited_to": [ "text", "… one per provider credited" ]
            },
            "… one per risk"
          ]
        },
        "… one per target provider"
      ],
      "<a href="#lead_robustness">lead_robustness</a>": {
        "leaders": [ "text", "… one per leader" ],
        "totals": {
          "&lt;provider id&gt;": 0,
          "…": "one per target"
        },
        "draws": 0,
        "seed": 0,
        "acceptability": [
          {
            "provider": "text",
            "first_draws": 0,
            "share": 0
          },
          "… one per target"
        ],
        "leader_share": 0,
        "threshold": 0,
        "firm": true,
        "runner_up": "text",
        "links": [
          { "…": "one scored link: the answer, the provider, the score and its range" },
          "… one per scored link"
        ],
        "leave_one_out": [
          {
            "question_id": "text",
            "short_label": "text",
            "totals": { "…": "as totals above" },
            "leaders": [ "text", "… …" ],
            "changes_lead": true
          },
          "… one per gravity answer"
        ],
        "deciding": [ "text", "… one per deciding answer" ],
        "tie": {
          "reason": "text",
          "lean": "text",
          "margin": 0,
          "equal_share": 0,
          "expected_shift": {
            "&lt;provider id&gt;": 0,
            "…": "one per tied provider"
          }
        }
      },
      "<a href="#gravity_spread">gravity_spread</a>": {
        "total": 0,
        "equal_share": 0,
        "shares": [
          {
            "provider": "text",
            "gravity": 0,
            "share": 0,
            "difference": 0
          },
          "… one per target"
        ]
      },
      "migration_complexity": "text",
      "<a href="#migration_complexity_details">migration_complexity_details</a>": {
        "score": 0,
        "bands": {
          "low": "text",
          "medium": "text",
          "high": "text"
        },
        "alignment_score": 0,
        "alignment_contribution": 0,
        "portability_weight": 0,
        "current_gravity": 0,
        "normalized_gravity": 0,
        "gravity_contribution": 0,
        "gravity_weight": 0,
        "max_leaving_cost": 0,
        "leaving_cost_sources": [
          { "…": "one tie to the current provider: question, driver, gravity, score and source" },
          "… one per leaving-cost question and driver"
        ],
        "leaving_cost_maximum": [
          { "…": "one leaving-cost question&#x27;s largest contribution" },
          "… one per leaving-cost question"
        ],
        "total_priority": 0,
        "gravity_scale": 0,
        "formula": "text"
      }
    },
    "<a href="#run_record">run_record</a>": {
      "analysis_at": "text",
      "bedrock_model_id": "text",
      "app_version": "text"
    },
    "<a href="#analysis_metadata">ai_metadata</a>": { "…": "as analysis_metadata.ai_metadata" },
    "<a href="#config_provenance">config_provenance</a>": { "…": "as analysis_metadata.config_provenance" },
    "review_gravity": {}
  },
  "<a href="#analysis_metadata">analysis_metadata</a>": {
    "ai_metadata": {
      "component": "text",
      "outcome": "text",
      "degraded": true,
      "result_count": 0
    },
    "<a href="#config_provenance">config_provenance</a>": {
      "hash": "text",
      "algorithm": "text",
      "source": "text",
      "overrides": 0,
      "generation": "text",
      "schema_version": 0,
      "files": [ "text", "… one per file" ]
    }
  },
  "<a href="#model_configuration">model_configuration</a>": {
    "questions": { "…": "data/questions.json" },
    "drivers": { "…": "data/drivers.json" },
    "factors": { "…": "data/factors.json" },
    "requirements": { "…": "data/requirements.json" },
    "model_config": { "…": "data/model_config.json" },
    "synergies": { "…": "data/synergies.json" }
  }
}
</pre>

---

## The top level

| Field | Type | Always there | What it holds |
|---|---|---|---|
| `report_version` | text | Yes | The version of the file's layout, `1.0`. The app opens any `1.x` report |
| `exported_at` | text | Yes | When the file was saved: a date and time in UTC, ISO 8601 |
| `workload_context` | object | Yes | The workload and the providers chosen on Workload Context ([details](#workload_context)) |
| `question_responses` | list | Yes | One entry per answered question, with any check result ([details](#question_responses)) |
| `driver_priorities` | map | Yes | The priority set for each driver ([details](#driver_priorities)) |
| `review_edits` | object | When the analysis went through Review and Adjust | The changes made in Review and Adjust, each with the AI's original ([details](#review_edits)) |
| `question_completion` | map | When answers were recorded | Whether each question was validated, skipped or not answered ([details](#question_completion)) |
| `analysis_results` | object | Yes | The results ([details](#analysis_results)) |
| `analysis_metadata` | object | When there is any | The record of the last analysis step and of the configuration in use ([details](#analysis_metadata)) |
| `model_configuration` | object | Yes | A copy of the configuration that produced the results ([details](#model_configuration)) |

---

## How the parts connect

Every section names items by id. To read a value with its name, look the id up:

| Id | Where its name and text are |
|---|---|
| Question id | `model_configuration.questions` |
| Factor id | `model_configuration.factors`, and `analysis_results.factor_driver_weights` |
| Driver id | `model_configuration.drivers`, and `analysis_results.driver_details` |
| Requirement id | `model_configuration.requirements`, and `analysis_results.requirement_assessments` |
| Provider id | `workload_context.provider_labels` |

The file holds a question's answer twice: as given in `question_responses`, and with its text and the factors it moves in `analysis_results.question_impacts`.

A value changed in Review and Adjust appears twice as well: the value used, in `analysis_results`, and the change next to the AI's original, in `review_edits`. In `analysis_results`, each factor contribution carries a `source` field and each gravity source a `score_source` field, which say where the value came from. A requirement changed in Review and Adjust carries `source` set to `user`.

---

## Where to find the data for common questions

Each row names the fields to read, in order. The sections below describe each field.

| You want | Where to look |
|---|---|
| The overall readiness score and its band | `analysis_results.overall_score`, then `analysis_results.readiness.band` |
| A driver's score | `analysis_results.driver_assessments.<driver id>.score` |
| What makes a driver's difficulty | `analysis_results.driver_assessments.<driver id>.difficulty`, then its `difficulty_provenance.requirement_ids`. Find each of those ids in `analysis_results.requirement_assessments` for its `difficulty_level` and the answers linked to it (`informing_questions`) |
| The answers behind a factor's score | `analysis_results.factor_assessments.<factor id>.contributing_questions`: each entry's `question_id`, `impact` and `source` |
| Each provider's gravity | `analysis_results.provider_gravity.provider_rankings`: each entry's `provider` and `total_score` |
| A provider's gravity on each driver | That provider's entry in `provider_rankings`, then `gravity_details.<driver id>.score`. A driver the provider has no gravity on is not listed |
| The answers behind a provider's gravity | That provider's `gravity_details.<driver id>.sources`: each source's `question_id`, `score`, `score_source` and `weighted_gravity`. For the answer's own words, find the `question_id` in `question_responses` and read `provider_answers.<scored_provider>` |
| Which provider leads, and how solid the lead is | `analysis_results.provider_gravity.highest_gravity_provider`, then `lead_robustness.firm` and `lead_robustness.leader_share` |
| How hard leaving the current provider would be | `analysis_results.provider_gravity.migration_complexity`, then `migration_complexity_details.leaving_cost_sources` for the answers that make up the leaving cost |
| Which values were changed in Review and Adjust | `review_edits`: each entry is one change, with the value used next to its `ai_` original |
| Which answers were unvalidated, and what was decided for them | `question_completion`: a question marked `skipped`. Then `review_edits`: an entry with `unvalidated` is a value of that answer, and its `unvalidated_resolution` says whether the ROC value was accepted (`unvalidated`) or replaced (`override`). In `analysis_results`, an accepted ROC value keeps `source` or `score_source` `roc_unvalidated` |

---

## workload_context

The workload and its providers, as set on Workload Context. See [Your Workload Details](../explanation/workload-details.md).

| Field | Type | What it holds |
|---|---|---|
| `name` | text | The workload name |
| `description` | text | The workload description |
| `current_provider` | text | The provider id of where the workload runs today. `none` means it is not deployed yet |
| `target_platforms` | list of text | The provider ids of the providers compared: the listed ones first, then any typed under **Other** |
| `operating_model` | text | `primary_secondary`, `distributed` or `single` |
| `provider_labels` | map | The name of every target and of the current provider, by provider id: the listed name, or the name typed under **Other** |

---

## question_responses

One entry for each answered question.

| Field | Type | What it holds |
|---|---|---|
| `question_id` | text | The question id |
| `answer` | true or false | The answer: `true` is Yes, `false` is No |
| `confidence` | text | `high`, `medium` or `low`. The app saves `high` |
| `workload_answer` | text | The details given for a Yes to a question about the workload. Absent for a No |
| `provider_answers` | map | The details given for a Yes to a question asked per provider, by provider id. Absent for a No |
| `severity_tier` | text | The tier the answer check gave the answer. See [Pass 1](../explanation/ai/validating-answers.md#pass-1-does-the-answer-have-enough-detail) |
| `supporting_finding_id` | text | The id of the knowledge finding the answer check matched the answer to. Absent when none applies |
| `supporting_evidence` | text | The answer check's evidence: the words of the answer it relied on and why they meet the tier |
| `provider_tiers` | list | The answer check's judgement of each provider's details ([details](#provider_tiers)) |

An answer has `workload_answer` or `provider_answers`, never both. The three check fields and `provider_tiers` are present only for an answer that was checked. [Validating Answers](../explanation/ai/validating-answers.md) explains the check.

### provider_tiers

| Field | Type | What it holds |
|---|---|---|
| `provider` | text | The provider id |
| `severity_tier` | text | The tier for this provider's details, or `None` |
| `is_sufficient` | true or false | Whether this provider's details were detailed enough |
| `rationale` | text | The answer check's reason |

---

## driver_priorities

A map from driver id to the priority set on Workload Context: a whole number in the scale `model_configuration.drivers` gives (`priorityRange`).

---

## question_completion

A map from question id to the question's state when the file was saved:

| Value | What it means |
|---|---|
| `validated` | The answer passed its check, or had no details to check |
| `skipped` | The answer was kept without a check result |
| `not_answered` | The question was not answered. A No filled in for an unanswered question also counts as `not_answered` |

A question with no entry counts as `not_answered`.

---

## review_edits

The changes made in Review and Adjust. Each list holds one entry for each item changed: a value or its reason changed, a requirement link added or removed, or a decision taken on an unvalidated value. Each entry has the value used and the AI's original next to it. A list is empty when nothing of that kind was changed. See [Stage 3: Review and Adjust](../guides/user-guide.md#stage-3-review-and-adjust).

| Field | Type | What it holds |
|---|---|---|
| `factor_edits` | list | How strongly each answer moves each factor ([details](#factor_edits)) |
| `requirement_edits` | list | The links between answers and requirements ([details](#requirement_edits)) |
| `gravity_edits` | list | The gravity score for each provider an answer names ([details](#gravity_edits)) |

### factor_edits

| Field | Type | What it holds |
|---|---|---|
| `question_id`, `factor_id` | text | The answer and the factor |
| `tier`, `value` | text, number | The tier and the impact used |
| `ai_tier`, `ai_value` | text, number | The AI's tier and impact |
| `sign` | number | The direction the answer moves the factor: `1` raises it, `-1` lowers it |
| `source` | text | Where the value used came from |
| `rationale` | text | The reason given for the change. Absent when none was given |
| `ai_rationale` | text | The reason shown before the change |
| `unvalidated` | true | Present, and `true`, only when the answer is unvalidated |
| `unvalidated_resolution` | text | For an unvalidated answer, when a decision was taken: `unvalidated` (its ROC value was kept) or `override` (a value was set) |

### requirement_edits

| Field | Type | What it holds |
|---|---|---|
| `question_id`, `requirement_id` | text | The answer and the requirement |
| `linked`, `ai_linked` | true or false | Whether the answer is linked to the requirement, and whether the AI linked it |
| `tier`, `score` | text, number | The tier and the score used for the link |
| `ai_tier`, `ai_score` | text, number | The AI's tier and score |
| `rationale` | text | The reason for the link |
| `ai_rationale`, `ai_quote`, `ai_condition` | text | The AI's reason, the words of the answer it quoted, and the requirement's condition it judged met. Absent for a link added in Review and Adjust |
| `unvalidated`, `unvalidated_resolution` | | As in `factor_edits` |

### gravity_edits

| Field | Type | What it holds |
|---|---|---|
| `question_id`, `provider` | text | The answer and the provider it names |
| `tier`, `score` | text, number | The tier and the gravity score used |
| `ai_tier`, `ai_score` | text, number | The AI's tier and score |
| `rationale`, `ai_rationale` | text | The reason given, and the reason shown before the change |
| `unvalidated`, `unvalidated_resolution` | | As in `factor_edits` |

---

## analysis_results

The results of the analysis. The sections below group its fields by the part of the Results page they belong to.

| Field | Type | What it holds |
|---|---|---|
| `stage` | text | `accepted`: the full results, after Review and Adjust |
| `overall_score` | number | The overall readiness score, 0 to 100. See [Priority-weighted mean](./calculation-methods.md#priority-weighted-mean) |
| `interpretation` | text | The description of the readiness band the score is in |
| `category` | text | `multicloud` |
| `readiness` | object | The readiness band the score is in, and every band ([details](#readiness)). See [Readiness bands](./calculation-methods.md#readiness-bands) |
| `driver_assessments` | map | Each driver's score ([details](#driver_assessments-and-driver_details)) |
| `driver_details` | map | Each driver's score with its working ([details](#driver_assessments-and-driver_details)) |
| `driver_priorities` | map | The driver priorities the results used |
| `factor_assessments` | map | Each factor's score and the answers that make it up ([details](#factor_assessments)) |
| `factor_driver_weights` | map | Which drivers each factor feeds, and with what weight ([details](#factor_driver_weights)) |
| `question_impacts` | map | Each answered question with the factors it moves ([details](#question_impacts)) |
| `requirement_assessments` | list | Every requirement, whether it applies, and its difficulty ([details](#requirement_assessments)) |
| `provider_gravity` | object | Provider gravity and migration complexity ([details](#provider_gravity)) |
| `run_record` | object | When the analysis ran, the AI model and the app version ([details](#run_record)) |
| `ai_metadata`, `config_provenance` | object | The record of the last analysis step and of the configuration in use. The same values are in `analysis_metadata` ([details](#analysis_metadata)) |
| `review_gravity` | object | Empty in a report. It is used only before Review and Adjust is accepted |

[Multicloud Readiness](../explanation/readiness.md) explains readiness, drivers, factors and requirements. [Gravity](../explanation/gravity.md) explains provider gravity.

### readiness

| Field | Type | What it holds |
|---|---|---|
| `band` | object | The band `overall_score` is in |
| `bands` | list | Every readiness band, highest first |

Each band has `min` (the lowest score in the band), `category` (its name) and `status` (the colour the app shows: `success`, `warning` or `error`).

### driver_assessments and driver_details

Both are maps keyed by driver id. `driver_assessments` holds each driver's score and the numbers behind it. `driver_details` holds the same numbers with the working the Results page shows.

| Field | In | What it holds |
|---|---|---|
| `score` | assessments | The driver's score, 0 to 100. See [Difficulty penalty](./calculation-methods.md#difficulty-penalty) |
| `final_score` | details | The same score |
| `name` | details | The driver's name |
| `priority` | both | The driver's priority |
| `factor_adjustment` | both | The weighted sum of the driver's factor scores, plus its synergy bonus. See [Factor adjustment](./calculation-methods.md#factor-adjustment) |
| `synergy_bonus` | both | The bonus from combinations of factors. See [Synergy bonuses](./calculation-methods.md#synergy-bonuses) |
| `base_score` | both | The score before difficulty. See [Linear value function](./calculation-methods.md#linear-value-function-factor-adjustment--base-score-0100) |
| `difficulty` | both | The difficulty of the requirements that apply to the driver. See [Driver difficulty](./calculation-methods.md#driver-difficulty-compounding) |
| `difficulty_impact` | both | The share of `base_score` left after difficulty, 0 to 1. See [Difficulty penalty](./calculation-methods.md#difficulty-penalty) |
| `difficulty_divisor` | both | The configured divisor in the difficulty formula |
| `difficulty_provenance` | both | Where the difficulty comes from: `source` (`ai_requirement_analysis`, or `no_requirements` when none applies) and `requirement_ids` |
| `driver_min`, `driver_max` | both | The lowest and highest `factor_adjustment` the driver can reach |
| `factor_adjustment_bounds` | details | The same two values as `min` and `max` |
| `base_score_bound` | details | The working behind `driver_min` and `driver_max`, factor by factor |
| `contributing_factors` | details | A map from factor id to the factor's `name`, `factor_score`, `weight` for this driver, `contribution` and `effect` on the driver, with a `rationale` |
| `overall_weight` | details | The driver's weight in the overall readiness score. See [Priority-weighted mean](./calculation-methods.md#priority-weighted-mean) |
| `overall_weighted_contribution` | details | The points the driver adds to the overall readiness score |
| `formula` | details | The calculation written out with this driver's numbers |

### factor_assessments

A map keyed by factor id.

| Field | Type | What it holds |
|---|---|---|
| `score` | number | The factor's score: the sum of its `contributing_questions` impacts. See [Answers → factor scores](./calculation-methods.md#1-answers--factor-scores) |
| `interpretation` | text | What the score means for the workload |
| `contributing_questions` | list | One entry for each answer that moves the factor |

Each entry in `contributing_questions` has:

| Field | Type | What it holds |
|---|---|---|
| `question_id` | text | The answer |
| `impact` | number | How much the answer adds to, or takes from, the factor's score. See [Direction and size of each contribution](./calculation-methods.md#direction-and-size-of-each-contribution) |
| `tier` | text | The tier of the impact, or `None`. See [Severity tiers and bands](./calculation-methods.md#severity-tiers-and-bands) |
| `source` | text | Where the impact comes from: `ai` (the AI), `user` (changed in Review and Adjust), `tier_max_no` (a No that rules out what the question probes), `roc_unvalidated` (an unvalidated answer; see [Rank-Order Centroid](./calculation-methods.md#rank-order-centroid-roc)) or `not_linked` (no link, impact 0) |
| `sign` | number | For `not_linked` only: the direction the answer would move the factor |
| `rationale` | text | The reason for the impact |
| `link_rationale` | text | For `ai` only: why the AI linked the answer to the factor |
| `magnitude_breakdown` | object | For `tier_max_no` and `roc_unvalidated`, and for a `user` value that replaced one: the working behind that value |

### factor_driver_weights

A map keyed by factor id. Each entry has the factor's `name` and `drivers`: a map from driver id to `weight` (the factor's weight in that driver) and `driver_name`. Only non-zero weights are listed.

### question_impacts

A map keyed by question id, one entry for each answered question.

| Field | Type | What it holds |
|---|---|---|
| `text`, `short_label`, `context` | text | The question's text, its short label and its context, from the configuration |
| `answer` | true or false | The answer |
| `workload_answer`, `provider_answers` | text, map | The details given, as in `question_responses` |
| `category` | text | `workload_context` or `decision_point` |
| `decision_type` | text | The question group a decision question is in |
| `linked_factors` | list | The factor ids the answer moves |
| `neutral_factors` | list | The factor ids the question is set up for that this answer leaves unchanged |
| `impact_rationales` | map | A sentence for each linked factor saying which way the answer moves it |

The size of each move is in `factor_assessments`.

### requirement_assessments

A list with one entry for every requirement in the configuration.

| Field | Type | What it holds |
|---|---|---|
| `requirement_id` | text | The requirement |
| `requirement_text` | text | The requirement's text |
| `applicable` | true or false | Whether the requirement applies to the workload |
| `difficulty_level` | number | Its difficulty. `0` when it does not apply. See [Requirement difficulty](./calculation-methods.md#requirement-difficulty-highest-linked-score) |
| `difficulty_max` | number | The highest difficulty the requirement can have |
| `difficulty_tier` | text | The tier of the difficulty, when it applies |
| `affected_drivers` | list | The driver ids the requirement can affect |
| `activated_drivers` | map | The drivers it affects for this workload, each with the reason |
| `informing_questions` | list | The question ids of the answers linked to it |
| `informing_question_tiers`, `informing_question_scores`, `informing_question_rationales` | map | For each linked answer, by question id: its tier, score and reason |
| `informing_question_quotes`, `informing_question_conditions` | map | For each linked answer: the words the AI quoted, and the condition it judged met |
| `informing_question_unvalidated` | list | The linked answers that are unvalidated. Present only when there is one |
| `link_assessments` | map | For each Yes answer judged for the requirement, by question id: `linked`, `reason`, and `decided_by` (`link`, `critique` or `check`, the step that decided) |
| `notes` | text | The analysis notes for the requirement |
| `source` | text | `user` when the requirement was changed in Review and Adjust |
| `field_provenance` | map | Where seven of the fields come from: `difficulty_level`, `notes`, `informing_questions` and `activated_drivers` from the AI requirement analysis (`ai_requirement_analysis`); `requirement_text`, `affected_drivers` and `difficulty_max` from the configuration (`configuration`) |

### provider_gravity

| Field | Type | What it holds |
|---|---|---|
| `highest_gravity_provider` | text or null | The provider id with the most gravity. `null` when providers tie on top or none has gravity. See [Highest gravity provider](./calculation-methods.md#highest-gravity-provider) |
| `equivalent_candidates` | list | The provider ids tied on top. Empty without a tie |
| `current_provider` | text | The current provider's id |
| `gravity_max_possible` | number | The largest gravity total a provider could reach from the gravity questions answered. See [Gravity strength](./calculation-methods.md#gravity-strength-min-max-normalisation) |
| `provider_rankings` | list | One entry per target, most gravity first ([details](#provider_rankings)) |
| `lead_robustness` | object | How solid the leading provider's lead is ([details](#lead_robustness)). See [Gravity Lead](../explanation/findings-summary.md#gravity-lead) |
| `gravity_spread` | object | Each provider's share of all gravity ([details](#gravity_spread)) |
| `migration_complexity` | text or null | `low`, `medium` or `high`. `null` with no current provider. See [Migration complexity](./calculation-methods.md#migration-complexity-weighted-additive-with-min-max-normalisation) |
| `migration_complexity_details` | object or null | The numbers behind migration complexity ([details](#migration_complexity_details)) |

#### provider_rankings

| Field | Type | What it holds |
|---|---|---|
| `provider` | text | The provider id |
| `total_score` | number | The provider's total gravity, which sets the ranking. See [Gravity](./calculation-methods.md#gravity-weighted-additive-value) and [Ranking](./calculation-methods.md#ranking) |
| `gravity_bonus` | number | The same total |
| `gravity_score` | number | The sum of the provider's gravity on each driver in `gravity_details` |
| `gravity_details` | map | By driver id: the provider's gravity on that driver (`score`), the driver's name (`driver_name`) and the answers it comes from (`sources`) |
| `strengths` | list of text | The ties that count in the provider's favour, one sentence each |
| `considerations` | list of text | The risks for the provider, one sentence each |
| `risk_sources` | list | The risks as records ([details](#risk_sources)) |

Each entry in `sources` is one answer that gives the provider gravity on the driver:

| Field | Type | What it holds |
|---|---|---|
| `question_id`, `short_label` | text | The question |
| `question_text` | text | The start of the question's text, up to 80 characters |
| `score`, `tier` | number, text | The gravity score of the answer for the provider, and its tier |
| `score_source` | text | Where the score comes from: `ai_provider_score` (the AI), `user` (changed in Review and Adjust) or `roc_unvalidated` (an unvalidated answer) |
| `score_rationale` | text | The reason for the score |
| `weighted_gravity` | number | The gravity this answer adds on this driver. See [Gravity](./calculation-methods.md#gravity-weighted-additive-value) |
| `priority` | number | The driver priority used |
| `formula` | text | The calculation of `weighted_gravity` written out with these numbers |
| `rationale` | text | The driver's configured reason for the question |
| `scored_provider` | text | The provider the answer names. It differs from the provider of this ranking when `inverted` is `true` |
| `inverted` | true or false | `true` on a question that places the workload away from the provider named, so its gravity goes to the other providers. See [Concentration risk](../explanation/gravity.md#concentration-risk) |
| `weighting_source` | text | The same value as `score_source` |
| `rationale_source` | text | `configuration`: `rationale` comes from the configuration |
| `requirement_ids` | list | An empty list |

#### risk_sources

| Field | Type | What it holds |
|---|---|---|
| `driver_id`, `driver_name` | text | The driver the risk is about |
| `kind` | text | `own` (the provider's own gravity on a risk driver), `concentration` (an answer that places the workload away from a provider) or `missing_gravity` (another provider has gravity on a driver where this one has none) |
| `question_id`, `short_label` | text | The answer the risk comes from |
| `provider` | text | The provider id the risk comes from |
| `gravity` | number | The gravity involved |
| `rationale`, `config_rationale` | text | The reason, and the driver's configured reason for the question |
| `credited_to` | list | For `concentration`: the provider ids the gravity goes to |

#### lead_robustness

| Field | Type | What it holds |
|---|---|---|
| `leaders` | list | The provider ids with the most gravity |
| `totals` | map | Each provider's gravity total |
| `draws`, `seed` | number | How many draws were made, and the starting value that makes them repeatable |
| `acceptability` | list | For each provider: `first_draws` (the draws it came first in) and `share` (that as a share of all draws, 0 to 1). See [Rank acceptability](./calculation-methods.md#rank-acceptability-smaa) |
| `leader_share` | number or null | The leader's share |
| `threshold` | number | The share at or above which a lead is firm. See [Firm-lead threshold](./calculation-methods.md#firm-lead-threshold) |
| `firm` | true or false | Whether the lead is firm |
| `runner_up` | text or null | The provider in second place |
| `links` | list | Each scored link in the draws: the answer, the provider, the score and its range |
| `leave_one_out` | list | For each gravity answer: the totals and leaders without it, and `changes_lead`. See [Deciding answers](./calculation-methods.md#deciding-answers-one-at-a-time-sensitivity-analysis) |
| `deciding` | list | The question ids whose removal changes the leader |
| `tie` | object or null | What the draws say about a tie on top: `reason`, `lean`, `margin`, `equal_share` and `expected_shift`. See [Tie readings](./calculation-methods.md#tie-readings) |

#### gravity_spread

| Field | Type | What it holds |
|---|---|---|
| `total` | number | All gravity across the targets |
| `equal_share` | number | The percentage each provider would hold if gravity were spread equally |
| `shares` | list | For each provider: `gravity`, `share` (percent of the total) and `difference` (from the equal share). See [Gravity spread](./calculation-methods.md#gravity-spread-percentage-share) |

#### migration_complexity_details

| Field | Type | What it holds |
|---|---|---|
| `score` | number | The migration complexity score. See [Migration complexity](./calculation-methods.md#migration-complexity-weighted-additive-with-min-max-normalisation) |
| `bands` | object | The score ranges for `low`, `medium` and `high` |
| `alignment_score`, `alignment_contribution`, `portability_weight` | number | The readiness score, the part it contributes, and its weight |
| `current_gravity`, `normalized_gravity`, `gravity_contribution`, `gravity_weight` | number | The leaving cost, the leaving cost on a 0 to 100 scale, the part it contributes, and its weight |
| `max_leaving_cost` | number | The highest leaving cost possible |
| `leaving_cost_sources` | list | Each tie to the current provider, by leaving-cost question and driver, with its gravity, score and where the score came from |
| `leaving_cost_maximum` | list | Each leaving-cost question's largest possible contribution |
| `total_priority`, `gravity_scale` | number | The numbers the leaving cost is scaled by |
| `formula` | text | The calculation written out with these numbers |

### run_record

| Field | Type | What it holds |
|---|---|---|
| `analysis_at` | text | When the analysis ran: a date and time in UTC |
| `bedrock_model_id` | text | The Amazon Bedrock model the AI steps used |
| `app_version` | text | The version of the app |

A field is empty when the app did not know its value.

---

## analysis_metadata

The record of the last analysis step and of the configuration in use. `analysis_results` holds the same two objects.

| Field | Type | What it holds |
|---|---|---|
| `ai_metadata` | object | The record of the step that produced the results: `component`, `outcome`, `degraded` (whether it fell short of a full result) and `result_count` |
| `config_provenance` | object | Which configuration produced the results ([details](#config_provenance)) |

### config_provenance

| Field | Type | What it holds |
|---|---|---|
| `hash` | text | The configuration's fingerprint: equal fingerprints mean the same configuration |
| `algorithm` | text | `sha256`, the method the fingerprint is made with |
| `source` | text | Where the configuration was read from: `deployed` (the deployment's configuration bucket) or `repository` (the `data/` folder on disk) |
| `overrides` | number | How many changes saved on the Configure Model page the configuration includes. See [Configuring the Scoring Model](../guides/model-configuration.md) |
| `generation` | text | Which version of those saved changes was applied. `base:` followed by the fingerprint when there are none |
| `schema_version` | number | The version of the saved changes' layout |
| `files` | list | The configuration files the fingerprint covers |

---

## model_configuration

A copy of the configuration documents that produced the results, so the file holds the names, texts and settings behind every id. Each field holds one configuration file as it was when the results were calculated:

| Field | Copy of |
|---|---|
| `questions` | `data/questions.json` |
| `drivers` | `data/drivers.json` |
| `factors` | `data/factors.json` |
| `requirements` | `data/requirements.json` |
| `model_config` | `data/model_config.json` |
| `synergies` | `data/synergies.json` |

[Configuration Files](./configuration-files.md) describes each file's fields.

---

## Before reading many reports

- **Check `report_version`.** This page describes version `1.x`.
- **Compare like with like.** Two reports scored with different configurations can differ for that reason alone. Compare `analysis_metadata.config_provenance.hash`: equal fingerprints mean the same configuration.
- **Separate AI values from changed ones.** The `source` and `score_source` fields, and `review_edits`, say which values were changed in Review and Adjust.
- **Leave the file as it is if you want to upload it again.** The app checks a report on upload and refuses one that does not match this layout.

---

## Related documentation

- [User Guide: Saving Your Work](../guides/user-guide.md#saving-your-work) — the scenario, report and PDF files
- [The PDF Audit Report](./audit-report.md) — the PDF, which carries this file inside it
- [Calculation Methods](./calculation-methods.md) — how each number is worked out
- [Multicloud Readiness](../explanation/readiness.md) and [Gravity](../explanation/gravity.md) — what the results mean
- [Configuration Files](./configuration-files.md) — the files in `model_configuration`
