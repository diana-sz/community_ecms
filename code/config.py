"""Settings shared by all notebooks of the pipeline.

Metabolites are given by their short id (e.g. "fum"); the notebooks derive the
cobra exchange id ("EX_fum_e"), the ecmtool column ("M_fum_e") and the PyCoMo
ids from it, so the exchange pattern is defined only once.
"""

ORGANISMS = ["Rhodoferax", "Geobacter"]
BIOMASS_RXNS = {"Geobacter": "agg_GS13m", "Rhodoferax": "BIO_Rfer3"}

# carbon sources each organism may take up, with the max. uptake rate (mmol/gDW/h)
UPTAKE_BOUNDS = {"Rhodoferax": {"fum": 5, "succ": 10},
                 "Geobacter": {"fum": 10, "ac": 10}}

# cross-fed metabolites, by the organism that secretes them
SECRETIONS = {"Geobacter": ["succ"], "Rhodoferax": ["ac"]}
CROSSFED = [met for mets in SECRETIONS.values() for met in mets]

# carbon source supplied in the community medium and its max. uptake rate
MEDIUM_C_SOURCE = "fum"
MEDIUM_C_UPTAKE = 10

# medium components that can be taken up (in addition to the carbon sources)
MEDIUM = ["so4", "pi", "mg2", "k", "ca2", "fe3", "nh4", "o2"]
# exchanged freely in both directions
FREE_EXCHANGES = ["h2o", "h2", "h"]

# fractions of the max. single-species growth rate at which ECMs are calculated;
# the PyCoMo max. community growth rate is always added on top of these
GROWTH_FRACTIONS = [1, 0.8, 0.6, 0.4, 0.2]

PYCOMO_MAX_GROWTH = "../results/pycomo_max_growth.json"
PYCOMO_RANGES = "../results/pycomo_composition.csv"
RUN_METADATA = "../run_metadata.pkl"
