import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
df  = pd.read_csv('medical_examination.csv')
df['overweight'] = (df['weight']/((df['height']/100)**2)) > 25
df['overweight'] = df['overweight'].astype(int)
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)
def draw_cat_plot():
    # 5
    df_cat = pd.melt(df,
                     id_vars=["cardio"],
                     value_vars=["cholesterol", "gluc", "alco", "active", "smoke"] )


    # 6
    df_cat = df_cat.groupby(["cardio", "variable", "value"]).size().reset_index(name="total")

    # 7



    # 8
    fig = sns.catplot(
        data= df_cat,
        x="variable",
        y = "total",
        hue="value",
        col="cardio",
        kind="bar"
    )


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    df_heat = df.drop(df[(df['ap_lo'] > df['ap_hi'])|(df['height'] < df['height'].quantile(0.025))|((df['height']) > df['height'].quantile(0.975)) 
    |(df['weight'] < df['weight'].quantile(0.025))| ((df['weight']) > df['weight'].quantile(0.975))].index)
    corr = df_heat.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    fig, ax = plt.subplots(figsize=(12, 8))  # tamaño de la figura

    # Dibujar heatmap
    sns.heatmap(
        corr,                  # matriz de correlación
        mask=mask,             # aplica la máscara
        annot=True,            # muestra valores en las celdas
        fmt=".1f",             # formato de los números
        center=0,              # centra el color en 0
        linewidths=.5,         # líneas divisorias
        cbar_kws={"shrink": .5} # tamaño de la barra de colores
    )
    fig.savefig('heatmap.png')
    return fig


