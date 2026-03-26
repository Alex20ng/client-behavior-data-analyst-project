from datetime import datetime
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder


def modifier_les_types_incoherents(data_frame: pd.DataFrame):
    data_frame["Kidhome"] = data_frame["Kidhome"].astype(bool)
    data_frame["Teenhome"] = data_frame["Teenhome"].astype(bool)
    data_frame["Dt_Customer"] = pd.to_datetime(data_frame["Dt_Customer"])
    data_frame["Recency"] = data_frame["Recency"].astype(bool)
    data_frame["MntSweetProducts"] = data_frame["MntSweetProducts"].astype(bool)
    data_frame["MntGoldProds"] = data_frame["MntGoldProds"].astype(bool)
    data_frame["AcceptedCmp3"] = data_frame["AcceptedCmp3"].astype(bool)
    data_frame["AcceptedCmp4"] = data_frame["AcceptedCmp4"].astype(bool)
    data_frame["AcceptedCmp5"] = data_frame["AcceptedCmp5"].astype(bool)
    data_frame["AcceptedCmp1"] = data_frame["AcceptedCmp1"].astype(bool)
    data_frame["AcceptedCmp2"] = data_frame["AcceptedCmp2"].astype(bool)
    data_frame["Response"] = data_frame["Response"].astype(bool)
    data_frame["Complain"] = data_frame["Complain"].astype(bool)


def remplacer_year_bith_par_age(data_frame: pd.DataFrame):
    current_date = datetime.now().year
    data_frame["Year_Birth"] = current_date - data_frame["Year_Birth"]
    data_frame.rename(columns={"Year_Birth": "Age"}, inplace=True)


def trier_features_numeriques(data_frame: pd.DataFrame):
    pass


def verifier_la_presence_des_doublons(data_frame: pd.DataFrame):
    return data_frame.duplicated().sum()


# Nettoyage des donnees
def nettoyage():
    num_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    cat_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            "encoder",
            OneHotEncoder(handle_unknown="ignore"),
        ]
    )

    return num_pipeline, cat_pipeline
