# -*- coding: utf-8 -*-
"""
Created on Sat Apr  6 00:08:28 2024

@author: luoji
"""

import cobra
from cobra import Metabolite, Reaction
path_to_WT_model = "ADP1_model_V4.json"
output_path = "ADP1_model_V4_XR_XDH_pathway.json"

WT = cobra.io.load_json_model(path_to_WT_model)
# Create metabolites to be added
D_XYL_LBRACKET_E_RBRACKET = Metabolite("D-XYL_LBRACKET_E_RBRACKET_[E]", name = "D-xylose",compartment="E")
D_XYL_LBRACKET_C_RBRACKET = Metabolite("D-XYL_LBRACKET_C_RBRACKET_[C]", name = "D-xylose",compartment="C")
D_XYLULOSE_LBRACKET_C_RBRACKET = Metabolite("D-XYLULOSE_LBRACKET_C_RBRACKET_[C]", name = "D-xylulose",compartment="C")
xylitol_LBRACKET_C_RBRACKET= Metabolite("xylitol_C_RBRACKET_[C]", name = "xylitol",compartment="C")

# Create reactions to be added
XYLOSE_1 = Reaction("XYLOSE_1")
XYLOSE_1.name = "XYLOSE_11"
XYLOSE_1.subsystem = "XYLOSE"
XYLOSE_1.lower_bound = -1000
XYLOSE_1.upper_bound = 1000
XYLOSE_1.add_metabolites({
    D_XYL_LBRACKET_E_RBRACKET: -1,
    WT.metabolites.get_by_id("PROTON_LBRACKET_P_RBRACKET_[P]"): -1,
    WT.metabolites.get_by_id("PROTON_LBRACKET_C_RBRACKET_[C]"): 1,
    D_XYL_LBRACKET_C_RBRACKET: 1})




XYLOSE_2 = Reaction("XYLOSE_2")
XYLOSE_2.name = "XYLOSE_22"
XYLOSE_2.subsystem = "XYLOSE"
XYLOSE_2.lower_bound = -1000
XYLOSE_2.upper_bound = 1000
XYLOSE_2.add_metabolites({
    D_XYL_LBRACKET_C_RBRACKET: -1,
    WT.metabolites.get_by_id("NADH_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("PROTON_LBRACKET_C_RBRACKET_[C]"):-1,
    xylitol_LBRACKET_C_RBRACKET: 1,
    WT.metabolites.get_by_id("NAD_LBRACKET_C_RBRACKET_[C]"): 1})

XYLOSE_3 = Reaction("XYLOSE_3")
XYLOSE_3.name = "XYLOSE_33"
XYLOSE_3.subsystem = "XYLOSE"
XYLOSE_3.lower_bound = -1000
XYLOSE_3.upper_bound = 1000
XYLOSE_3.add_metabolites({
    D_XYL_LBRACKET_C_RBRACKET: -1,
    WT.metabolites.get_by_id("NADPH_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("PROTON_LBRACKET_C_RBRACKET_[C]"):-1,
    xylitol_LBRACKET_C_RBRACKET: 1,
    WT.metabolites.get_by_id("NADP_LBRACKET_C_RBRACKET_[C]"): 1})

XYLOSE_4 = Reaction("XYLOSE_4")
XYLOSE_4.name = "XYLOSE_44"
XYLOSE_4.subsystem = "XYLOSE"
XYLOSE_4.lower_bound = -1000
XYLOSE_4.upper_bound = 1000
XYLOSE_4.add_metabolites({
    xylitol_LBRACKET_C_RBRACKET: -1,
    WT.metabolites.get_by_id("NADP_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("PROTON_LBRACKET_C_RBRACKET_[C]"):1,
    D_XYLULOSE_LBRACKET_C_RBRACKET: 1,
    WT.metabolites.get_by_id("NADPH_LBRACKET_C_RBRACKET_[C]"): 1})

XYLOSE_5 = Reaction("XYLOSE_5")
XYLOSE_5.name = "XYLOSE_55"
XYLOSE_5.subsystem = "XYLOSE"
XYLOSE_5.lower_bound = -1000
XYLOSE_5.upper_bound = 1000
XYLOSE_5.add_metabolites({
    xylitol_LBRACKET_C_RBRACKET: -1,
    WT.metabolites.get_by_id("NAD_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("PROTON_LBRACKET_C_RBRACKET_[C]"):1,
    D_XYLULOSE_LBRACKET_C_RBRACKET: 1,
    WT.metabolites.get_by_id("NADH_LBRACKET_C_RBRACKET_[C]"): 1})


XYLOSE_6 = Reaction("XYLOSE_6")
XYLOSE_6.name = "XYLOSE_66"
XYLOSE_6.subsystem = "XYLOSE"
XYLOSE_6.lower_bound = -1000
XYLOSE_6.upper_bound = 1000
XYLOSE_6.add_metabolites({
    D_XYLULOSE_LBRACKET_C_RBRACKET: -1,
    WT.metabolites.get_by_id("ATP_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("ADP_LBRACKET_C_RBRACKET_[C]"): 1,
    WT.metabolites.get_by_id("XYLULOSE-5-PHOSPHATE_LBRACKET_C_RBRACKET_[C]"): 1})



WT.add_reactions([XYLOSE_1,XYLOSE_2,XYLOSE_3,XYLOSE_4,XYLOSE_5,XYLOSE_6])
WT.add_boundary(WT.metabolites.get_by_id("D-XYL_LBRACKET_E_RBRACKET_[E]"), type="exchange")

F6P_FBP  = Reaction("F6P_FBP")
F6P_FBP.name = "F6P_FBP"
F6P_FBP.lower_bound = -1000
F6P_FBP.upper_bound = 1000
F6P_FBP.add_metabolites({
    WT.metabolites.get_by_id("FRUCTOSE-6P_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("ATP_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("ADP_LBRACKET_C_RBRACKET_[C]"): 1,
    WT.metabolites.get_by_id("FRUCTOSE-16-DIPHOSPHATE_LBRACKET_C_RBRACKET_[C]"):1})
WT.add_reactions([F6P_FBP])

# Create an export reaction for succinate
suc_product = Metabolite("suc_[E]", name = "suc_product",compartment="E")
suc_reaction  = Reaction("suc")
suc_reaction.name = "suc"
suc_reaction.lower_bound = 0
suc_reaction.upper_bound = 1000
suc_reaction.add_metabolites({
    WT.metabolites.get_by_id("SUC_LBRACKET_C_RBRACKET_[C]"): -1,
    suc_product:1})
WT.add_reactions([suc_reaction])
WT.add_boundary(WT.metabolites.get_by_id("suc_[E]"), type="exchange")

# Create an export reaction for oxaloacetate
oxaloacetate_product = Metabolite("OXALACETIC_ACID_LBRACKET_E_RBRACKET_[E]", name = "oxalacetic acid",compartment="E")
oxaloacetate_transport_reaction  = Reaction("oxalacetic_acid_transport")
oxaloacetate_transport_reaction.name = "oxalacetic acid transport"
oxaloacetate_transport_reaction.lower_bound = -1000
oxaloacetate_transport_reaction.upper_bound = 1000
oxaloacetate_transport_reaction.add_metabolites({
    WT.metabolites.get_by_id("OXALACETIC_ACID_LBRACKET_C_RBRACKET_[C]"): -1,
    oxaloacetate_product:1})
WT.add_reactions([oxaloacetate_transport_reaction])
WT.add_boundary(WT.metabolites.get_by_id("OXALACETIC_ACID_LBRACKET_E_RBRACKET_"), type="exchange")

# Save the modified model containing the XR-XDH pathway
cobra.io.save_json_model(WT, output_path)
