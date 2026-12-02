# Community elementary conversion modes — uranium-reducing community

Computes elementary conversion modes (ECMs) for each species at a fixed growth rate, then combines them into elementary community modes that describe feasible community compositions.

Shared settings (organisms, exchange pattern and uptake bounds, cross-fed metabolites, medium, growth-rate fractions) are defined once in `code/config.py`; helper functions are in `code/helper.py`.

**Requirements**
* The conda environment in `environment.yml`.
* [ecmtool](https://github.com/SystemsBioinformatics/ecmtool), cloned next to this repository (i.e. `../ecmtool`). If it is somewhere else, set `ECMTOOL_PATH` in `code/config.py` and adapt the paths in `3_run_ecmtool.sh`.

**Step 1: Calculate composition ranges with PyCoMo** (`1_pycomo_composition.ipynb`)
* Builds the community model with the exchange pattern, calculates the max. community growth rate and the composition ranges with FVA.
* Run this first: the max. community growth rate is used in Step 2.

**Step 2: Build ecmtool inputs** (`2_make_ecmtool_inputs.ipynb`)
* For each species, restrict exchanges to the pattern.
* Growth rates: fractions (`GROWTH_FRACTIONS`) of the PyCoMo max. community growth rate.
* Fix growth rate and carbon uptake bounds by converting each model to a bound-free form, and export one SBML file per species/growth rate.
* Writes `3_run_ecmtool.sh` and `results/growth_rates.json`.

**Step 3: Compute ECMs** (`3_run_ecmtool.sh`)
Runs ecmtool on each SBML file to compute the full conversion cone. Has to be executed from the ecmtool folder that contains main.py.

**Step 4: Filter ECMs and compute community modes** (`4_community_modes.ipynb`)
* Filter ECMs down to the ones matching the exchange pattern, and add back the few dropped ECMs needed to reach the edges of the composition range (found with two linear programs).
* Combine both species' ECMs into one matrix and run efmtool on it. The resulting EFMs are the elementary community modes, from which the community composition is calculated.
* Saves the exchange space for all growth rates (per EFM: Geobacter fraction, secretion, uptake and leftover of acetate and succinate, carbon released into the medium and carbon yield): the hull corners, plus all EFMs for the `N_SAVED_GROWTH_RATES` highest growth rates and a random sample (`N_SAMPLED_EFMS`) below.
* For the `N_SAVED_GROWTH_RATES` highest growth rates, also saves the full EFMs and each species' exchange fluxes per EFM.

**Step 5: Plot composition ranges calculated with elementary modes / PyCoMo** (`5_plot_compositions.ipynb`)
Also plots the exchange space at all growth rates (Geobacter fraction vs. acetate and succinate uptake, vs. their secretion, and vs. what is left over in the medium) as rotatable 3D plots of the EFMs (colored by carbon yield) and their convex hull (plotly, next to the composition plot - click a growth rate there to show it, also saved as `figures/exchange_space.html`).

**Variant without fixed growth rate** (`2b_make_ecmtool_inputs_free_growth.ipynb`, `3b_run_ecmtool_free_growth.sh`)
* Like steps 2 and 3, but with one model per species in which the growth rate is not fixed: only the carbon-source uptake rates (`UPTAKE_BOUNDS`) and the secretion rates of the cross-fed metabolites (`SECRETION_BOUNDS`) have upper bounds.
* The notebook writes `3b_run_ecmtool_free_growth.sh`, which saves the ECMs to `results/<organism>_free_growth_full_conversions.csv`.
* `4b_community_modes_free_growth.ipynb`: like step 4, but the growth rate is fixed when the ECMs of both species are combined (one extra equality per species in the efmtool system), so ecmtool only has to run once. Instead of the secretion filter and edge filling, the ECMs are reduced to the corners in the quantities that matter for the community (growth rate, fumarate, acetate, succinate, carbon released), which is exact. Saves the same results with `free_growth` in the file names, plus a summary table of the ECMs (`results/ecm_summary_free_growth_<organism>.csv`) and the number of ECMs per species in each community mode.

**Toy example** (`toy_example.ipynb`)
Shows the calculation on a small toy example where each species has just one or two ECMs.