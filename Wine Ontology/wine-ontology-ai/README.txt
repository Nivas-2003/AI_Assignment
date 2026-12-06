Wine ontology paper: reproducibility supplement

This archive reproduces the synthetic pilot, not official W3C validation.
- wine_ontology_project.ipynb: original Colab notebook (set FORCE_DEMO=True to reproduce the reported pilot).
- reproduce.py: runs the relevant notebook cells in synthetic mode, checks the original aggregate results, then sweeps lambda over the original seeded altered queries.
- environment.json: versions used for the reproduced run.
- expected_evaluation_summary.csv and sensitivity.csv: verified pilot outputs.
- wine_project_outputs/: exported synthetic RDF, catalog and result files.
- paper.tex: revised IEEE LaTeX source (IEEEtran and TikZ/PGFPlots required).

For local reproduction, install dependencies from requirements.txt, then run python reproduce.py. The script writes generated outputs in this folder. Python 3.13.5 was used. The original notebook does not contain the sensitivity sweep; this is implemented by reproduce.py.
