import streamlit as st
import pandas as pd

# st.title('Facebook Network Data')

pd_df = pd.read_csv("facebook_combined.csv", sep = " ", names = ["source", "target"])
print(pd_df.head())