import streamlit as st
import pandas as pd
from utils import plot_hist, plot_gaussain_dist, plot_uniform_dist
import numpy as np

st.title("Histogram Plotter")
dist = Selected_Distribution = st.selectbox("Select a distribution", options = ["Normal Distribution", "Uniform Distribution"], index = 0, key = "dist")
bins = st.slider("numbers of bins",min_value=10,max_value=500,value=100, step=1,key="bins")
N = st.slider("Number simples",min_value=10,max_value=100_000, value=10000,step=1,key="samples")
if dist == "Normal Distribution":
    fig = plot_gaussain_dist(mean=0, std=1, bind=bins,N=N)
else:
    fig = plot_uniform_dist(a=0,b=1, bins=bins, N=N)

fig =(plot_hist(mean=0,std=1,dist=Selected_Distribution,bins=bins,N=1000,))
df = pd.DataFrame(np.random.randn(1000,4) , columns =['A','B','C','D']  )
st.data_editor(df.head())
st.pyplot(fig)
