# Ontology-Driven Personalized Travel Planning Using Fuzzy Logic and Constraint-Based Reasoning

An academic AI research proposal for explainable, personalized travel planning using semantic knowledge, fuzzy preference evaluation, and constraint-based itinerary construction.

## Research paper

[Read the IEEE-format manuscript (PDF)](Travel_Planner_IEEE_Format%20%20Final%281%29.pdf)

## Overview

Conventional travel recommenders may prioritize popularity or ratings without adequately considering a traveller's interests, budget, available time, accessibility needs, or opening hours. This paper proposes a modular framework that retrieves semantically related attractions, ranks them according to flexible preferences, and constructs an itinerary subject to mandatory requirements.

## Objectives

- Represent tourism concepts and relationships using an ontology.
- Distinguish mandatory constraints from soft preferences.
- Evaluate attraction suitability using fuzzy membership functions and interpretable rules.
- Construct feasible itineraries within time, budget, opening-hour and accessibility constraints.
- Explain selections and exclusions, and support adaptive replanning when inputs change.

## Proposed methodology

```text
Traveller profile and requirements
              |
              v
Ontology-based semantic candidate retrieval
              |
              v
Fuzzy preference evaluation and ranking
              |
              v
Constraint-based itinerary scheduling
              |
              v
Personalized itinerary and explanations
              |
              v
Adaptive replanning when inputs change
```

The ontology connects attractions with destinations, categories, activities and facilities. The fuzzy engine evaluates soft preferences such as affordability, distance and interest match. The proposed scheduler uses a greedy feasibility-first strategy, with optional local route swaps. Hard constraints cannot be overridden by a high fuzzy score. Missing or uncertain information is flagged for verification.

## Proposed technologies

| Technology | Intended role |
| --- | --- |
| Python | Data processing and reasoning |
| OWL / Protégé | Tourism ontology design |
| RDFLib / SPARQL | RDF handling and semantic queries |
| Fuzzy membership functions and rules | Preference scoring |
| Greedy scheduling and local search | Itinerary construction |
| Streamlit | Optional interactive interface |

## Planned evaluation

- Precision@K and Recall@K for recommendation relevance.
- Constraint satisfaction rate, budget violations and schedule conflicts.
- Preference alignment, explanation quality and execution time.
- Comparisons against category/rating, ontology-only and fuzzy-only baselines.

## Status and limitations

This folder contains the research manuscript, not a runnable implementation. The paper describes a conceptual architecture, implementation plan and evaluation protocol; no measured accuracy or improvement is reported. The proposed heuristic does not guarantee a globally optimal itinerary. Real-time traffic, closures and ticket availability require additional verified data sources. The manuscript also identifies bibliography entries that need verification before formal submission.

## Authors

**Mahindra University**

| Name | Roll number |
| --- | --- |
| Bhuvanagiri Varun | SE26MAID002 |
| Dasari Gyan Vivek | SE26MAID004 |
| Lakshmi Nivas Ilapakurthy | SE26MAID026 |
