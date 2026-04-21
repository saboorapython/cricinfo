import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Cricket info app")

def load_data(file_path):
    df=pd.read_csv(file_path)
    return df


data_path="./newfile.csv"

data= load_data(data_path)
st.sidebar.header("Filters") 


select_player=st.sidebar.multiselect("Select Player",options=data["Player"].unique())
select_matches=st.sidebar.multiselect("Select Matches",options=data["Matches"].unique())
select_runs=st.sidebar.multiselect("Select Runs",options=data["Runs"].unique())
select_country=st.sidebar.multiselect("Seclect Country",options=data["Country"].unique())

filtered_data= data[(data["Player"].isin(select_player)) & (data["Matches"].isin(select_matches)) & (data["Runs"].isin(select_runs)) & (data["Country"].isin(select_country))]


#data_path="./newfile.csv"

#df=load_data(data_path)

st.dataframe(filtered_data)

matches=df.groupby("Country")["Matches"].sum().sort_values().reset_index()

fig_mat=px.pie(
    matches,
    names="Country",
    values="Matches",
    title="Country wise matches"
)


st.plotly_chart(fig_mat)



fig_m=px.bar(
    matches,
    x="Country",
    y="Matches",
    title="Country wise matches"
)


st.plotly_chart(fig_m)


 
