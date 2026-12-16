import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv("medical_examination.csv")
#print(df.head())

# 2
df['overweight'] = (df['weight'] / (df['height'] / 100)**2).apply(lambda x: 1 if x > 25 else 0)
#print(df['overweight'].value_counts())

# 3
#print(df['cholesterol'].value_counts())
df['cholesterol'] = df['cholesterol'].apply(lambda x: 1 if x > 1 else 0)
#print(df['cholesterol'].value_counts())
#print(df['gluc'].value_counts())
df['gluc'] = df['gluc'].apply(lambda x: 1 if x > 1 else 0)
#print(df['gluc'].value_counts())

# 4
def draw_cat_plot():
    # 5
    df_cat = df.melt(id_vars='cardio', value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])
    #print(df_cat.head())

    # 6
    df_cat = df_cat.groupby(by=['cardio', 'variable'])['value'].value_counts(sort=False)
    df_cat = df_cat.sort_index()
    #print(df_cat)
    #print(df_cat.shape)
    df_cat = df_cat.reset_index()
    df_cat = df_cat.rename(columns={'count':'total'})
    #print(df_cat.shape)
    #print(df_cat)
    

    # 7
    # FacetGrid not required
    g = sns.catplot(x='variable', 
                    y='total', 
                    hue='value', 
                    data=df_cat, 
                    col='cardio',
                    kind='bar')


    # 8
    fig = g.figure


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    #print(len(df))
    df_heat = df.loc[(df['ap_lo'] <= df['ap_hi']) &
                     (df['height'] >= df['height'].quantile(0.025)) &
                     (df['height'] <= df['height'].quantile(0.975)) &
                     (df['weight'] >= df['weight'].quantile(0.025)) &
                    (df['weight'] <= df['weight'].quantile(0.975))]
    #print(len(df_heat))
    #print(df_heat.head())

    # 12
    corr = df_heat.corr()
    #print(corr)

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))
    #print(mask)


    # 14
    fig, ax = plt.subplots(figsize=(11, 9))

    # 15
    sns.heatmap(corr, 
                mask=mask, 
                annot=True, 
                fmt='.1f',
                vmin=0.08,
                vmax=0.24,
                linewidths=0.5)


    # 16
    fig.savefig('heatmap.png')
    return fig
