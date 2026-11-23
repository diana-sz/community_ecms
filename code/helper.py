import cobra
from cobra import Metabolite

def flip_reverse_reactions(model, lb_threshold=-999.0, ub_threshold=0.0, verbose=False):
    """
    Flip reactions in a COBRApy model that only allow reverse flux
    (e.g. lower_bound ~ -1000 and upper_bound = 0) so they become forward reactions.

    Parameters
    ----------
    model : cobra.Model
        The COBRApy model
    lb_threshold : float
        Threshold to detect "very negative" lower bounds (default: -999)
    ub_threshold : float
        Threshold for upper bound (default: 0)
    verbose : bool
        Print flipped reactions

    Returns
    -------
    flipped_rxns : list
        List of reaction IDs that were flipped
    """

    flipped_rxns = []

    for rxn in model.reactions:
        lb = rxn.lower_bound
        ub = rxn.upper_bound

        # Detect reverse-only reactions
        if lb <= lb_threshold and ub == ub_threshold:
            # Flip stoichiometry
            new_stoich = {met: -coeff for met, coeff in rxn.metabolites.items()}
            rxn.add_metabolites(new_stoich, combine=False)

            # Set bounds to forward direction
            rxn.lower_bound = 0.0
            rxn.upper_bound = -lb  # e.g. 1000

            flipped_rxns.append(rxn.id)

            if verbose:
                print(f"Flipped reaction: {rxn.id}")

    return flipped_rxns


def add_product_to_reaction(model, 
                            reaction_id, 
                            metabolite_id,
                            stoichiometry = 1.0,
                            name = ""):
    """
    Add a new product to an existing reaction in a COBRApy model.

    Parameters
    ----------
    model          : cobra.Model  – the model to modify
    reaction_id    : str          – ID of the reaction to update
    metabolite_id  : str          – ID of the metabolite to add as product
    stoichiometry  : float        – stoichiometric coefficient (positive = product)
    name           : str          – human-readable metabolite name (optional)
    """

    metabolite = Metabolite(
        id=metabolite_id,
        name=name,
        compartment="c"
    )
    reaction = model.reactions.get_by_id(reaction_id)
    reaction.add_metabolites({metabolite: stoichiometry})


def load_model(organism):
    """Load the organism's .mat model and remove blocked and demand reactions."""
    model = cobra.io.load_matlab_model(f"../models/{organism}.mat")

    blocked = [rxn for rxn in model.reactions
               if abs(rxn.lower_bound) < 1e-15 and abs(rxn.upper_bound) < 1e-15]
    for rxn in blocked:
        print(f"{rxn.id} removed")
    model.remove_reactions(blocked)
    cobra.manipulation.delete.prune_unused_metabolites(model)

    if organism == "Geobacter":
        model.reactions.ATPM.bounds = (0., 1000.)
        model.remove_reactions([rxn.id for rxn in model.reactions if rxn.id.startswith("DM_")])

    return model
