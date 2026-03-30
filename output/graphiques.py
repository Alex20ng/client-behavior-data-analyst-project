import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt


def visualisation_outlier(data_frame: pd.DataFrame, column: str):
    sns.boxplot(data_frame[column])
    plt.show()


def visualisation_facteur_vs_nb_achat(
    data_frame: pd.DataFrame, facteur: str, type_graph: str
):
    if type_graph == "scatter":
        sns.scatterplot(x="NumWebPurchases", y=facteur, data=data_frame)
        plt.show()
    if type_graph == "histogramme":
        sns.histplot(x="NumWebPurchases", y=facteur, data=data_frame)
        plt.show()
