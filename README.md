# Nyabera Milestone 2 — Drug-Associated Falls Analysis

## Overview

This project identifies the 25 pharmaceutical drugs most frequently linked to patient fall events, using real-world adverse event data from the FDA's FAERS (FDA Adverse Event Reporting System) database via the openFDA public API.

## Background

Patient falls are among the most serious adverse outcomes in clinical and community settings, and certain medications — particularly those affecting balance, blood pressure, or neurological function — are known contributors. By querying the openFDA FAERS dataset, this analysis surfaces which drugs appear most often alongside "FALL" as a reported patient reaction, providing a data-driven starting point for pharmacovigilance research and clinical risk assessment.

## What It Does

The core script (`nyabera_falls_analysis.py`) sends a single API request to the openFDA drug event endpoint, filtering for reports where the patient reaction includes a fall. It then tallies those reports by drug name, retrieves the top 25 results, and outputs both a printed table and a saved CSV file (`top25_falls.csv`).

Findings include commonly prescribed drugs such as Aspirin, Atorvastatin, Metformin, Eliquis, and Gabapentin, as well as biologics like Humira and Enbrel — highlighting that fall risk spans a wide therapeutic range rather than being confined to a single drug class.

A companion Jupyter notebook (`fda_falls_analysis.ipynb`) provides an interactive environment for exploring and visualizing the results.

## Usage

Install dependencies and run the script:

```bash
pip install -r requirements
python nyabera_falls_analysis.py
```

Output is printed to the terminal and written to `top25_falls.csv`.

## Data Source

All data is retrieved live from the [openFDA API](https://open.fda.gov/apis/drug/event/), which draws on FAERS adverse event reports submitted to the FDA.
