import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt


def visualisation_outlier(data_frame: pd.DataFrame, column: str):
    sns.boxplot(data_frame[column])
    plt.show()
