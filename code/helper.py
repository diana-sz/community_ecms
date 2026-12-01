import cobra
from cobra import Metabolite


def flip_reverse_reactions(model, lb_threshold=-999.0, ub_threshold=0.0):
    """Reverse reactions that can only run backwards (lower bound <= -999, upper bound 0), so they run forwards."""
    for rxn in model.reactions:
        lb = rxn.lower_bound
        if lb <= lb_threshold and rxn.upper_bound == ub_threshold:
            rxn.add_metabolites({met: -coeff for met, coeff in rxn.metabolites.items()}, combine=False)
            rxn.bounds = (0.0, -lb)


def add_product_to_reaction(model, reaction_id, metabolite_id, stoichiometry=1.0):
    """Add a new (cytosolic) metabolite to a reaction; positive stoichiometry = product."""
    metabolite = Metabolite(id=metabolite_id, name=metabolite_id, compartment="c")
    model.reactions.get_by_id(reaction_id).add_metabolites({metabolite: stoichiometry})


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
