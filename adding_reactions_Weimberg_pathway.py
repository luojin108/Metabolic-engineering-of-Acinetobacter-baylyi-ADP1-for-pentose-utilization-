# -*- coding: utf-8 -*-
"""
Created on Sat Apr  6 00:08:28 2024

@author: luoji
"""

import cobra
from cobra import Metabolite, Reaction
path_to_WT_model = "ADP1_model_V4.json"
output_path = "ADP1_model_V4_Weimberg_pathway.json"

WT = cobra.io.load_json_model(path_to_WT_model)
# Create metabolites to be added
D_XYL_LBRACKET_E_RBRACKET = Metabolite("D-XYL_LBRACKET_E_RBRACKET_[E]", name = "D-xylose",compartment="E")
D_XYL_LBRACKET_P_RBRACKET = Metabolite("D-XYL_LBRACKET_P_RBRACKET_[P]", name = "D-xylose",compartment="P")
D_XYLONOLACTONE_LBRACKET_P_RBRACKET = Metabolite("D-XYLONOLACTONE_LBRACKET_P_RBRACKET_[P]", name = "D-xylonolactone",compartment="P")
XYLONATE_LBRACKET_P_RBRACKET = Metabolite("XYLONATE_LBRACKET_P_RBRACKET_[P]", name = "Xylonate",compartment="P")
XYLONATE_LBRACKET_C_RBRACKET = Metabolite("XYLONATE_LBRACKET_C_RBRACKET_[C]", name = "Xylonate",compartment="C")
D_2_KETO_3_DEOXY_XYLONATE_LBRACKET_C_RBRACKET = Metabolite("D-2-KETO-3-DEOXY-XYLONATE_LBRACKET_C_RBRACKET_[C]", name = "D-2-keto-3-deoxy-xylonate",compartment="C")
ALPHA_KETOGLUTARIC_SEMIALDEHYDE_LBRACKET_C_RBRACKET = Metabolite("ALPHA-KETOGLUTARIC-SEMIALDEHYDE_LBRACKET_C_RBRACKET_[C]", name = "Alpha-ketoglutaric-semialdehyde",compartment="C")

# Create reactions to be added
XYLOSE_1 = Reaction("XYLOSE_1")
XYLOSE_1.name = "Xylose transport"
XYLOSE_1.subsystem = "Xylose transport"
XYLOSE_1.lower_bound = -1000
XYLOSE_1.upper_bound = 1000
XYLOSE_1.add_metabolites({
    D_XYL_LBRACKET_E_RBRACKET: -1,
    D_XYL_LBRACKET_P_RBRACKET: 1})

XYLOSE_2 = Reaction("XYLOSE_2")
XYLOSE_2.name = "Xylose degydrogenase"
XYLOSE_2.subsystem = "Xylose catabolism"
XYLOSE_2.lower_bound = 0
XYLOSE_2.upper_bound = 1000
XYLOSE_2.add_metabolites({
    D_XYL_LBRACKET_P_RBRACKET: -1,
    WT.metabolites.get_by_id("PQQ_LBRACKET_P_RBRACKET_[P]"): -1,
    D_XYLONOLACTONE_LBRACKET_P_RBRACKET: 1,
    WT.metabolites.get_by_id("CPD-104_LBRACKET_P_RBRACKET_[P]"): 1})

XYLOSE_3 = Reaction("XYLOSE_3")
XYLOSE_3.name = "Xylonolactonase"
XYLOSE_3.subsystem = "Xylose catabolism"
XYLOSE_3.lower_bound = -1000
XYLOSE_3.upper_bound = 1000
XYLOSE_3.add_metabolites({
    D_XYLONOLACTONE_LBRACKET_P_RBRACKET: -1,
    WT.metabolites.get_by_id("WATER_LBRACKET_P_RBRACKET_[P]"): -1,
    XYLONATE_LBRACKET_P_RBRACKET: 1})

XYLOSE_4 = Reaction("XYLOSE_4")
XYLOSE_4.name = "Xylonate permease"
XYLOSE_4.subsystem = "Xylose catabolism"
XYLOSE_4.lower_bound = 0
XYLOSE_4.upper_bound = 1000
XYLOSE_4.add_metabolites({
    XYLONATE_LBRACKET_P_RBRACKET: -1,
    XYLONATE_LBRACKET_C_RBRACKET: 1})

XYLOSE_5 = Reaction("XYLOSE_5")
XYLOSE_5.name = "Xylonate dehydrase"
XYLOSE_5.subsystem = "Xylose catabolism"
XYLOSE_5.lower_bound = -1000
XYLOSE_5.upper_bound = 1000
XYLOSE_5.add_metabolites({
    XYLONATE_LBRACKET_C_RBRACKET: -1,
    D_2_KETO_3_DEOXY_XYLONATE_LBRACKET_C_RBRACKET: 1,
    WT.metabolites.get_by_id("WATER_LBRACKET_C_RBRACKET_[C]"): 1})

XYLOSE_6 = Reaction("XYLOSE_6")
XYLOSE_6.name = "D-2-keto-3-deoxy-xylonate dehydrase"
XYLOSE_6.subsystem = "Xylose catabolism"
XYLOSE_6.lower_bound = -1000
XYLOSE_6.upper_bound = 1000
XYLOSE_6.add_metabolites({
    D_2_KETO_3_DEOXY_XYLONATE_LBRACKET_C_RBRACKET: -1,
    ALPHA_KETOGLUTARIC_SEMIALDEHYDE_LBRACKET_C_RBRACKET: 1,
    WT.metabolites.get_by_id("WATER_LBRACKET_C_RBRACKET_[C]"): 1})

XYLOSE_7 = Reaction("XYLOSE_7")
XYLOSE_7.name = "Alpha-ketoglutaric semialdehyde dehydrogenase 1"
XYLOSE_7.subsystem = "Xylose catabolism"
XYLOSE_7.lower_bound = 0
XYLOSE_7.upper_bound = 1000
XYLOSE_7.add_metabolites({
    ALPHA_KETOGLUTARIC_SEMIALDEHYDE_LBRACKET_C_RBRACKET: -1,
    WT.metabolites.get_by_id("NAD_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("2-KETOGLUTARATE_LBRACKET_C_RBRACKET_[C]"): 1,
    WT.metabolites.get_by_id("NADH_LBRACKET_C_RBRACKET_[C]"): 1})

XYLOSE_8 = Reaction("XYLOSE_8")
XYLOSE_8.name = "Alpha-ketoglutaric semialdehyde dehydrogenase 2"
XYLOSE_8.subsystem = "Xylose catabolism"
XYLOSE_8.lower_bound = 0
XYLOSE_8.upper_bound = 1000
XYLOSE_8.add_metabolites({
    ALPHA_KETOGLUTARIC_SEMIALDEHYDE_LBRACKET_C_RBRACKET: -1,
    WT.metabolites.get_by_id("NADP_LBRACKET_C_RBRACKET_[C]"): -1,
    WT.metabolites.get_by_id("2-KETOGLUTARATE_LBRACKET_C_RBRACKET_[C]"): 1,
    WT.metabolites.get_by_id("NADPH_LBRACKET_C_RBRACKET_[C]"): 1})

WT.add_reactions([XYLOSE_1,XYLOSE_2,XYLOSE_3,XYLOSE_4,XYLOSE_5,XYLOSE_6,XYLOSE_7,XYLOSE_8])
WT.add_boundary(WT.metabolites.get_by_id("D-XYL_LBRACKET_E_RBRACKET_[E]"), type="exchange")

# Create an export reaction for succinate
suc_product = Metabolite("SUCC_LBRACKET_E_RBRACKET_[E]", name = "suc_product",compartment="E")
suc_reaction  = Reaction("suc")
suc_reaction.name = "suc"
suc_reaction.lower_bound = -1000
suc_reaction.upper_bound = 1000
suc_reaction.add_metabolites({
    WT.metabolites.get_by_id("SUC_LBRACKET_C_RBRACKET_[C]"): -1,
    suc_product:1})
WT.add_reactions([suc_reaction])
WT.add_boundary(WT.metabolites.get_by_id("SUCC_LBRACKET_E_RBRACKET_[E]"), type="exchange")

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

# Save the modified model containing the Weimberg pathway
cobra.io.save_json_model(WT, output_path)




