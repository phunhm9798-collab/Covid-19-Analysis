In this project, a mini dataset related to the Covid-19 pandemic ([source](https://www.kaggle.com/datasets/rohitgrewal/covide-19-dataset/data))  is taken and analysed 

The commands that were used in this project :

import pandas as pd - To import Pandas library

pd.read_csv - To import the CSV file for further usage.

df.count() - Counts the no. of non-null values of each column.

df.isnull().sum() - Detects the missing values from the dataframe.

import seaborn as sns - To import the Seaborn library.

import matplotlib.pyplot as plt - To import the Matplotlib library.

sns.heatmap(df.isnull()) - Visualize the null values in the dataset in heat map form.
<img width="615" height="386" alt="image" src="https://github.com/user-attachments/assets/5ec5ed11-8302-4e73-b0f2-0c016b153caa" />


plt.show() - To show the plot.

df.groupby(‘Col_name’) - To form groups of all unique values of the column.

df.sort_values(by= ['Col_name'] ) - Sort the entire dataframe by the values of the given column.  

df[df.Col_1 = = ‘Element1’] - Filtering – We are accessing all records with Element1 only of Col_1.
