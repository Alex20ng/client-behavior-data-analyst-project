import numpy as np
import pandas as pd
from scipy.stats import pearsonr, kruskal


# verifier si le dataset contient des valeurs manquantes
def search_missing_value(data_frame: pd.DataFrame):
    return data_frame.isna().sum()


def count_outlier_per_column(data_frame: pd.DataFrame, column: str):
    Q1 = data_frame[column].quantile(0.25)
    Q3 = data_frame[column].quantile(0.75)

    IQR = Q3 - Q1

    borne_inferieur = Q1 - 1.5 * IQR
    borne_superieur = Q3 + 1.5 * IQR

    return (
        (data_frame[column] < borne_inferieur) | (data_frame[column] > borne_superieur)
    ).sum()


def count_all_outlier(data_frame: pd.DataFrame):
    data = {}
    df = data_frame.drop(columns="ID", errors="ignore")
    df = df.select_dtypes(include="number")

    for column in df.columns:
        data[column] = count_outlier_per_column(df, column)
    return data


def teste_pearson(data_frame: pd.DataFrame, facteur: str):
    corr, p_value = pearsonr(data_frame[facteur], data_frame["NumWebPurchases"])
    return corr, p_value


def teste_kruskal_wallis(data_frame: pd.DataFrame, facteur: str):
    stat, p_value = kruskal(data_frame)
    return stat, p_value
