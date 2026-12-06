# Wine Ontology: Intelligent Wine Identification

An academic AI project from Mahindra University that ranks candidate wine entities from incomplete or noisy sensory observations using ontology-based knowledge representation, fuzzy logic and Bayesian reasoning.

## Authors

- Bhuvanagiri Varun — SE26MAID002
- Dasari Gyan Vivek — SE26MAID004
- Lakshmi Nivas Ilapakurthy — SE26MAID026

## Methodology

1. Parse RDF/OWL wine knowledge and extract sensory attributes.
2. Construct a knowledge graph and visualize wine characteristics.
3. Compare exact matching, fuzzy compatibility, Bayesian ranking and hybrid ranking.
4. Evaluate Top-1 and Top-3 retrieval under missing and altered observations.

The implementation uses colour, sweetness, body and flavour. Food-pairing recommendations are not implemented.

## Repository contents

| Path | Purpose |
| --- | --- |
| `wine_ontology_project.ipynb` | Google Colab notebook |
| `reproduce.py` | Reproduce pilot evaluation and sensitivity sweep |
| `requirements.txt` | Python dependencies |
| `environment.json` | Recorded experimental environment |
| `expected_evaluation_summary.csv` | Reference pilot metrics |
| `sensitivity.csv` | Hybrid-weight sensitivity results |
| `wine_project_outputs/` | Synthetic RDF graph, wine catalog, shortlist and evaluation results |
| `paper.tex` | Editable IEEE LaTeX manuscript |
| `Wine_Ontology_IEEE_Revised.pdf` | Revised research paper |
| `README.txt` | Original reproducibility instructions |

## Run in Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Choose File > Upload notebook and select `wine_ontology_project.ipynb`.
3. Set `FORCE_DEMO = True` in the setup cell to reproduce the synthetic pilot, then choose Runtime > Run all. The default setting attempts to retrieve the W3C ontology and may fall back to demo data; inspect the reported source.

## Reproduce locally

The recorded Python version is 3.13.5. From the repository root:

```bash
python -m pip install -r requirements.txt
python reproduce.py
```

The script checks the regenerated aggregate metrics and performs the hybrid-weight sensitivity sweep. It writes outputs in the repository folder.

## Experimental scope and limitations

The reported pilot uses 16 synthetic wine entities and 640 evaluation queries. It does not constitute validation against the official W3C ontology or real-world sensory observations. The Bayesian likelihoods are illustrative assumptions. The hybrid method is not claimed to outperform all baselines. The official W3C dataset run remains to be validated.

## Reference

[W3C OWL Guide and Wine Ontology](https://www.w3.org/TR/owl-guide/). See the manuscript for further references.

This repository contains an academic manuscript with author contact details. Obtain team approval before making it public. No open-source license is specified.
