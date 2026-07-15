import matplotlib.pyplot as plt
import seaborn as sns

def correlation_heatmap(df, title):

    plt.figure(figsize=(8,6))

    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title(title)

    return plt.gcf()