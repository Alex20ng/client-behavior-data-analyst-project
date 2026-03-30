from datetime import datetime
import numpy as np
import pandas as pd


def modifier_les_types_incoherents(data_frame: pd.DataFrame):
    data_frame["Dt_Customer"] = pd.to_datetime(data_frame["Dt_Customer"])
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


def verifier_la_presence_des_doublons(data_frame: pd.DataFrame):
    return data_frame.duplicated().sum()


def gerer_les_champs_incoherents(data_frame: pd.DataFrame):
    data_frame["Marital_Status"] = data_frame["Marital_Status"].replace(
        {"Alone": "Single", "Together": "Married"}
    )

    data_frame["Education"] = data_frame["Education"].replace(
        {"2n Cycle": "Master", "Graduation": "Bachelor"}
    )

    data_frame = data_frame[
        ~data_frame["Marital_Status"].str.contains(r"YOLO|Absurd", case=False, na=False)
    ]

    return data_frame


def gerer_les_valeurs_manquantes(data_frame: pd.DataFrame):
    return data_frame.fillna(data_frame["Income"].median())


def gerer_les_outlier(data_frame: pd.DataFrame) -> pd.DataFrame:
    num_data: pd.DataFrame = np.log1p(data_frame.select_dtypes(include="number"))
    cat_data: pd.DataFrame = data_frame.select_dtypes(exclude="number")

    df = pd.concat([num_data, cat_data], axis=1)

    return df
