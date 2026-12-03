# Community elementary conversion modes — uranium-reducing community

Computes elementary conversion modes (ECMs) for each species without fixing the growth rate, then combines them into community modes at fixed growth rates (both species grow at the same rate), which describe the feasible community compositions.

Shared settings (organisms, exchange pattern with uptake and secretion bounds, cross-fed metabolites, medium, growth-rate fractions) are defined once in `code/config.py`; helper functions are in `code/helper.py` and `code/polytope.py` (convex hulls).

**Requirements**
* The conda environment in `environment.yml`, plus lrslib (`conda install -c conda-forge lrslib`, needed by ecmtool to hide metabolites) and Java (for ecmtool and efmtool).
* [ecmtool](https://github.com/SystemsBioinformatics/ecmtool), cloned next to this repository (i.e. `../ecmtool`). If it is somewhere else, set `ECMTOOL_PATH` in `code/config.py` and adapt the paths in `2_make_ecmtool_inputs.ipynb`.

**Step 1: Calculate composition ranges with PyCoMo** (`1_pycomo_composition.ipynb`)
* Builds the community model with the exchange pattern, calculates the max. community growth rate and the composition ranges with FVA.
* The max. community growth rate is used in step 4.

**Step 2: Build ecmtool inputs** (`2_make_ecmtool_inputs.ipynb`)
* For each species, restrict exchanges to the pattern: the uptake of the carbon sources (`UPTAKE_BOUNDS`) and the secretion of the cross-fed metabolites (`SECRETION_BOUNDS`) have upper bounds, the growth rate is not fixed.
* Lump all released carbon (CO2 and all other secreted carbon compounds except the cross-fed ones) into one pseudo-metabolite `carbon_released`, counted in carbon atoms.
* Convert each model to a bound-free form and export it as `models/<organism>_ecmtool.xml`.
* Writes `3_run_ecmtool.sh`.

**Step 3: Compute ECMs** (`3_run_ecmtool.sh`)
Runs ecmtool on both models, with all external metabolites hidden except the growth rate, fumarate, acetate, succinate and the released carbon. The ECMs (`results/<organism>_ecms.csv`) are therefore the corners of each species' feasible flux states in these quantities. Has to be executed from the ecmtool folder that contains main.py.

**Step 4: Compute community modes** (`4_community_modes.ipynb`)
* For each growth rate (`GROWTH_FRACTIONS` of the PyCoMo max. community growth rate, saved in `results/growth_rates.json`), combine both species' ECMs into one system with one row per cross-fed metabolite and one growth-rate row per species, and calculate its elementary flux modes with efmtool. The notebook explains the system with a toy example.
* Saves the community modes as `results/community_modes_<mu>.csv`: ECM weights, Geobacter fraction, secretion, uptake and leftover of acetate and succinate, carbon lost and carbon yield.

**Step 5: Plot community compositions** (`5_plot_compositions.ipynb`)
* Community compositions from the community modes compared with the PyCoMo composition ranges (`figures/compositions.png`).
* Exchange space at all growth rates (Geobacter fraction vs. acetate and succinate uptake, vs. their secretion, and vs. what is left over in the medium) as rotatable 3D plots of the community modes (colored by carbon yield) and their convex hull (plotly, next to the composition plot - click a growth rate there to show it), saved as `figures/exchange_space.html`.
