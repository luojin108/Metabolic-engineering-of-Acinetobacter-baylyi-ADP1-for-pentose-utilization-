# -*- coding: utf-8 -*-
"""
Created on Sun Apr  7 18:57:50 2024

@author: luoji
"""

import cobra
import json
# Path to the modified ADP1 model
path = ""


model_Weimberg_pathway = cobra.io.load_json_model(path)
model_Weimberg_pathway.medium

# Change the carbon source from succinate to xylose 
# Lower bounds of the exchange reactions of some other metabolites are set to zero to make sure xylose is the sole carbon source
model_Weimberg_pathway.reactions.get_by_id("EXF-SUC_LBRACKET_E_RBRACKET_").lower_bound = 0
model_Weimberg_pathway.reactions.get_by_id("EXF-SUC_LBRACKET_E_RBRACKET_").upper_bound = 1000
model_Weimberg_pathway.reactions.get_by_id("EXF-GLC_LBRACKET_E_RBRACKET_").lower_bound = 0
model_Weimberg_pathway.reactions.get_by_id("EX_OXALACETIC_ACID_LBRACKET_E_RBRACKET_[E]").lower_bound = 0
model_Weimberg_pathway.reactions.get_by_id("EXF-2-KETOGLUTARATE_LBRACKET_E_RBRACKET_").lower_bound = 0

model_Weimberg_pathway.reactions.get_by_id("EX_D-XYL_LBRACKET_E_RBRACKET_[E]").lower_bound = -10

# Calculation of the yield from xylose to succinate
model_Weimberg_pathway.objective = model_Weimberg_pathway.reactions.get_by_id("SUCC_LBRACKET_E_RBRACKET_[E]")
result= model_Weimberg_pathway.optimize()
result.objective_value

# Calculation of the yield from xylose to oxaloacetate
model_Weimberg_pathway.objective = model_Weimberg_pathway.reactions.get_by_id("EX_OXALACETIC_ACID_LBRACKET_E_RBRACKET_[E]")
result2= model_Weimberg_pathway.optimize()
result2.objective_value

# Calculation of the yield from xylose to AKG
model_Weimberg_pathway.objective = model_Weimberg_pathway.reactions.get_by_id("EXF-2-KETOGLUTARATE_LBRACKET_E_RBRACKET_")
result3= model_Weimberg_pathway.optimize()
result3.objective_value





