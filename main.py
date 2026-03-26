import numpy as np
import pandas as pd
from data.exploration import search_missing_value
from output.outlier import visualisation_outlier
from data.cleaning import (
    modifier_les_types_incoherents,
    remplacer_year_bith_par_age,
    verifier_la_presence_des_doublons,
)
import matplotlib.pyplot as plt


df = pd.read_csv("./data/marketing_data.csv")
data_frame = pd.DataFrame(df)

modifier_les_types_incoherents(data_frame)
remplacer_year_bith_par_age(data_frame)
