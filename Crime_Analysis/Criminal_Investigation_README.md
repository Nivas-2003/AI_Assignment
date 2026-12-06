# Ontology-Driven Criminal Investigation Support Using Knowledge Graphs and Bayesian Networks

An academic AI research proposal for structured evidence organization, provenance-preserving knowledge graphs and uncertainty-aware reasoning under human oversight.

## Research paper

[Read the IEEE-format manuscript (PDF)](Crime_KG_Bayesian_IEEE%281%29.pdf)

## Overview

Investigation records may contain incomplete or conflicting observations across reports, statements and evidence items. This paper proposes a modular framework that represents case knowledge using an ontology, connects attributed records in a knowledge graph, flags data-quality issues, and uses Bayesian networks for narrowly defined evidential questions.

## Objectives

- Define a shared vocabulary for cases, incidents, observations, evidence and sources.
- Preserve provenance and verification status for recorded assertions.
- Support semantic queries and rule-based checks for missing or conflicting information.
- Represent selected uncertainties using documented Bayesian assumptions.
- Provide traceable explanations and support human review.

## Proposed methodology

```text
Fictional case records
          |
          v
Validation and provenance capture
          |
          v
Ontology mapping and knowledge graph
          |
          v
Semantic queries and consistency checks
          |
          v
Bounded Bayesian reasoning (where applicable)
          |
          v
Explanations, audit and human review
```

The ontology models cases, incidents, people, locations, objects, evidence items, observations, statements and sources. Graph relationships retain their source and verification status. Conflicting assertions are preserved rather than silently merged. Bayesian inference is intended to examine specific evidential propositions using documented assumptions, not to estimate personal guilt.

## Proposed technologies

| Technology | Intended role |
| --- | --- |
| Python / RDFLib | RDF graph construction and queries |
| OWL / Protégé | Ontology design and consistency checks |
| SPARQL / PROV-O | Semantic querying and provenance representation |
| Neo4j | Optional graph traversal and visualization |
| pgmpy | Proposed Bayesian network implementation |
| Streamlit | Optional review interface |

## Planned evaluation

- Ontology consistency and detection of deliberately introduced modelling errors.
- Entity, relationship and query precision and recall.
- Detection of missing or conflicting information and traceability of results.
- Bayesian sensitivity analysis under documented assumptions.
- Comparisons between tabular, graph-only, graph-with-rules and Bayesian configurations.

## Status and ethical scope

This folder contains the research manuscript, not a runnable implementation. The paper presents an architecture and evaluation plan without measured numerical performance results. The proposed classroom prototype uses fictional data. It is not intended for operational policing, automated enforcement, guilt prediction, or person-level criminal-risk scoring. Probabilistic outputs are conditional on their stated assumptions, and graph connections do not establish guilt or causation. Human oversight and appropriate safeguards remain essential.

## Authors

**Mahindra University**

| Name | Roll number |
| --- | --- |
| Bhuvanagiri Varun | SE26MAID002 |
| Dasari Gyan Vivek | SE26MAID004 |
| Lakshmi Nivas Ilapakurthy | SE26MAID026 |
