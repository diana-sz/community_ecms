# Community elementary conversion modes — uranium-reducing community

Computes elementary conversion modes (ECMs) for each species at a fixed growth rate, then combines them into elementary community modes that describe feasible community compositions.

Shared settings (organisms, exchange pattern and uptake bounds, cross-fed metabolites, medium, growth-rate fractions) are defined once in `code/config.py`; helper functions are in `code/helper.py`.

**Step 1: Calculate composition ranges with PyCoMo** (`1_pycomo_composition.ipynb`)
* Builds the community model with the exchange pattern, calculates the max. community growth rate and the composition ranges with FVA.
* Run this first: the max. community growth rate is used in Step 2.

**Step 2: Build ecmtool inputs** (`2_make_ecmtool_inputs.ipynb`)
* For each species, restrict exchanges to the pattern and calculate the max. growth rate.
* Growth rates: fractions (`GROWTH_FRACTIONS`) of the slower species' max. growth rate, plus the PyCoMo max. community growth rate.
* Fix growth rate and carbon uptake bounds by converting each model to a bound-free form, and export one SBML file per species/growth rate.
* Writes `3_run_ecmtool.sh` and `run_metadata.pkl` (growth rates).

**Step 3: Compute ECMs** (`3_run_ecmtool.sh`)
Runs ecmtool on each SBML file to compute the full conversion cone. Has to be executed from the ecmtool folder that contains main.py. Models with existing output are skipped.

**Step 4: Filter ECMs and compute community modes** (`4_community_modes.ipynb`)
* Filter ECMs down to the ones matching the exchange pattern.
* Combine both species' filtered ECMs into one matrix and run efmtool on it. The resulting EFMs are the elementary community modes, from which the community composition is calculated.

**Step 5: Plot composition ranges calculated with elementary modes / PyCoMo** (`5_plot_compositions.ipynb`)

**Toy example** (`toy_example.ipynb`)
Shows the calculation on a small toy example where each species has just one or two ECMs.