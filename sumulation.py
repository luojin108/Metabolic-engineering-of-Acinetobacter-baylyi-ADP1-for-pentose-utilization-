import cobra
from cobra import Reaction

path_WT_model = "ADP1_model_V4.json"
path_Pentose_strain =  "ADP1_model_V4_Weimberg_pathway.json"

WT = cobra.io.load_json_model(path_WT_model)
# Introduce a glutamate efflux reaction to the WT model
glu_efflux = Reaction('Glt_efflux') 
glu_efflux.name = "Glt_efflux"
glu_efflux.subsystem = ""
glu_efflux.lower_bound = 0
glu_efflux.upper_bound = 1000
glu_efflux.add_metabolites({
    WT.metabolites.get_by_id("GLT_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("GLT_LBRACKET_E_RBRACKET_[E]"): 1})
WT.add_reactions([glu_efflux])
WT.medium

Pentose_strain = cobra.io.load_json_model(path_Pentose_strain)
# Introduce a glutamate efflux reaction to the model contaning the Weimberg pathway 
glu_efflux = Reaction('Glt_efflux') 
glu_efflux.name = "Glt_efflux"
glu_efflux.subsystem = ""
glu_efflux.lower_bound = 0
glu_efflux.upper_bound = 1000
glu_efflux.add_metabolites({
    Pentose_strain.metabolites.get_by_id("GLT_LBRACKET_C_RBRACKET_[C]"): -1,
    Pentose_strain.metabolites.get_by_id("GLT_LBRACKET_E_RBRACKET_[E]"): 1})
Pentose_strain.add_reactions([glu_efflux])
Pentose_strain.medium

# WT strain, optimized for growth, glucose as the sole carbon source (uptake rate 10 mmol/gCDW/h)
# Save the flux data in json format, which can be used for visualization with Escher
WT.reactions.get_by_id("EXF-SUC_LBRACKET_E_RBRACKET_").lower_bound = 0
WT.reactions.get_by_id("EXF-GLC_LBRACKET_E_RBRACKET_").lower_bound = -10
WT.objective = WT.reactions.get_by_id("GROWTH-RXN")
resul_1= WT.optimize()
resul_1.objective_value
resul_1.fluxes.to_json("WT_fluxes_1.json")

# WT strain, the sucAB reaction set to zero, optimized for growth, glucose as the sole carbon source (uptake rate 10 mmol/gCDW/h)
# Save the flux data in json format, which can be used for visualization with Escher
WT.reactions.get_by_id("2OXOGLUTARATEDEH-RXN").lower_bound = 0
WT.reactions.get_by_id("2OXOGLUTARATEDEH-RXN").upper_bound = 0
WT.reactions.get_by_id("EXF-SUC_LBRACKET_E_RBRACKET_").lower_bound = 0
WT.reactions.get_by_id("EXF-GLC_LBRACKET_E_RBRACKET_").lower_bound = -10
WT.objective = WT.reactions.get_by_id("GROWTH-RXN")
resul_2= WT.optimize()
resul_2.objective_value
resul_2.fluxes.to_json("WT_fluxes_1.json")

# Pentose-utilizing strain, optimized for growth
# xylose as the sole carbon sources (uptake rate 10 mmol/gCDW/h)
# Save the flux data in json format, which can be used for visualization with Escher

Pentose_strain.reactions.get_by_id("EXF-SUC_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EX_D-XYL_LBRACKET_E_RBRACKET_[E]").lower_bound = -10
Pentose_strain.objective = WT.reactions.get_by_id("GROWTH-RXN")
resul_3= Pentose_strain.optimize()
resul_3.objective_value
resul_3.fluxes.to_json("Pentose_utilizing_strain_fluxes_1.json")


# Pentose-utilizing strain, exchange reactions of other AKG-derived metabolites are set to zero, optimized for growth
# glucose and xylose as the carbon sources (uptake rate 10 mmol/gCDW/h)
# Save the flux data in json format, which can be used for visualization with Escher
Pentose_strain.reactions.get_by_id("EXF-2-KETOGLUTARATE_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-2-KETOGLUTARATE_LBRACKET_E_RBRACKET_").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-PRO_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-PRO_LBRACKET_E_RBRACKET_").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-L-ORNITHINE_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-L-ORNITHINE_LBRACKET_E_RBRACKET_").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-ARG_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-ARG_LBRACKET_E_RBRACKET_").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-SUC_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-GLC_LBRACKET_E_RBRACKET_").lower_bound = -10
Pentose_strain.reactions.get_by_id("EX_D-XYL_LBRACKET_E_RBRACKET_[E]").lower_bound = -10
Pentose_strain.objective = WT.reactions.get_by_id("GROWTH-RXN")
resul_4= Pentose_strain.optimize()
resul_4.objective_value
resul_4.fluxes.to_json("Pentose_utilizing_strain_fluxes_2.json")

# Pentose-utilizing strain, the sucAB reaction set to zero, exchange reactions of other AKG-derived metabolites are set to zero, optimized for growth
# glucose and xylose as the carbon sources (uptake rate 10 mmol/gCDW/h)
# Save the flux data in json format, which can be used for visualization with Escher
Pentose_strain.reactions.get_by_id("2OXOGLUTARATEDEH-RXN").lower_bound = 0
Pentose_strain.reactions.get_by_id("2OXOGLUTARATEDEH-RXN").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-2-KETOGLUTARATE_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-2-KETOGLUTARATE_LBRACKET_E_RBRACKET_").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-PRO_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-PRO_LBRACKET_E_RBRACKET_").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-L-ORNITHINE_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-L-ORNITHINE_LBRACKET_E_RBRACKET_").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-ARG_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-ARG_LBRACKET_E_RBRACKET_").upper_bound = 0
Pentose_strain.reactions.get_by_id("EXF-SUC_LBRACKET_E_RBRACKET_").lower_bound = 0
Pentose_strain.reactions.get_by_id("EXF-GLC_LBRACKET_E_RBRACKET_").lower_bound = -10
Pentose_strain.reactions.get_by_id("EX_D-XYL_LBRACKET_E_RBRACKET_[E]").lower_bound = -10
Pentose_strain.objective = WT.reactions.get_by_id("GROWTH-RXN")
resul_5= Pentose_strain.optimize()
resul_5.objective_value
resul_5.fluxes.to_json("Pentose_utilizing_strain_fluxes_3.json")

