"""Settings shared by all notebooks of the pipeline.

Metabolites are given by their short id (e.g. "fum"); the notebooks derive the
cobra exchange id ("EX_fum_e"), the ecmtool column ("M_fum_e") and the PyCoMo
ids from it, so the exchange pattern is defined only once.
"""

ORGANISMS = ["Rhodoferax", "Geobacter"]
BIOMASS_RXNS = {"Geobacter": "agg_GS13m", "Rhodoferax": "BIO_Rfer3"}

# carbon sources each organism may take up, with the max. uptake rate (mmol/gDW/h)
UPTAKE_BOUNDS = {"Rhodoferax": {"fum": 5, "succ": 25},
                 "Geobacter": {"fum": 25, "ac": 30}}

# https://pmc.ncbi.nlm.nih.gov/articles/PMC2755013/?utm_source=chatgpt.com#sec5
# https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.0040036

# cross-fed metabolites, by the organism that secretes them
SECRETIONS = {"Geobacter": ["succ"], "Rhodoferax": ["ac"]}
CROSSFED = [met for mets in SECRETIONS.values() for met in mets]

# max. secretion rate of the cross-fed metabolites (mmol/gDW/h), only used in the variant without
# fixed growth rate (2b_make_ecmtool_inputs_free_growth.ipynb); by default the max. uptake rate of the
# species that takes it up
SECRETION_BOUNDS = {"Geobacter": {"succ": 25}, "Rhodoferax": {"ac": 30}}

# carbon source supplied in the community medium and its max. uptake rate
MEDIUM_C_SOURCE = "fum"
MEDIUM_C_UPTAKE = 25

# medium components that can be taken up (in addition to the carbon sources)
MEDIUM = ["so4", "pi", "mg2", "k", "ca2", "fe3", "nh4", "o2"]
# exchanged freely in both directions
FREE_EXCHANGES = ["h2o", "h2", "h"]

# fractions of the PyCoMo max. community growth rate at which ECMs are calculated
GROWTH_FRACTIONS = [1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1]
# the full EFM results are saved for this many of the highest growth rates
N_SAVED_GROWTH_RATES = 3
# exchange space (Geobacter fraction, acetate and succinate uptake): the hull corners are saved
# for all growth rates, plus all EFMs for the N_SAVED_GROWTH_RATES highest and a random sample below
N_SAMPLED_EFMS = 60_000

# folder of the ecmtool repository (https://github.com/SystemsBioinformatics/ecmtool), relative to code/;
# 3_run_ecmtool.sh also expects ecmtool to be cloned next to this repository
ECMTOOL_PATH = "../../ecmtool"

PYCOMO_MAX_GROWTH = "../results/pycomo_max_growth.json"
PYCOMO_RANGES = "../results/pycomo_composition.csv"
GROWTH_RATES = "../results/growth_rates.json"
