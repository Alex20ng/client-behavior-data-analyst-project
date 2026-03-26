import numpy as np
import pandas as pd
from data.exploration import search_missing_value
from output.graphiques import visualisation_outlier, visualisation_facteur_vs_nb_achat
from data.cleaning import (
    modifier_les_types_incoherents,
    remplacer_year_bith_par_age,
    gerer_les_outlier,
    gerer_les_valeurs_manquantes,
)
import matplotlib.pyplot as plt


df = pd.read_csv("./data/marketing_data.csv")
data_frame = pd.DataFrame(df)

modifier_les_types_incoherents(data_frame)
remplacer_year_bith_par_age(data_frame)

data = gerer_les_valeurs_manquantes(data_frame)

visualisation_facteur_vs_nb_achat(data, "Age")
