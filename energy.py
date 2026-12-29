
import streamlit as st
import pandas as pd
import numpy as np
import requests
import io

st.title("Energy by source - Ireland versus Belgium and Netherlands")


st.image(
    "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=800",
    caption="Energy Sources in Europe",
    width=700
)


DATA_URL = "https://ourworldindata.org/grapher/energy-mix.csv?v=1&csvType=full&useColumnShortNames=false&source=total&metric=by_source"

DATE_COLUMN = "year"

@st.cache_data
def load_data(nrows):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(DATA_URL, headers=headers)
    response.raise_for_status()

    data = pd.read_csv(io.BytesIO(response.content), nrows=nrows)

    lowercase = lambda x: str(x).lower()
    data.rename(lowercase, axis="columns", inplace=True)

    data[DATE_COLUMN] = pd.to_numeric(data[DATE_COLUMN])

    return data

data_load_state = st.text("Loading Data...")

data = load_data(10000)

data_load_state.text("Loading Data...Done")

st.subheader("Raw Data")
st.write(data)


st.subheader("Energy Sources by Year - Ireland")

ireland_data = data[data["entity"] == "Ireland"]

energy_sources = ireland_data.set_index("year")[
    ["hydropower", "wind", "gas"]
]

st.line_chart(energy_sources)


st.subheader("Energy Sources by Country")

df = data[data["entity"].isin(
    ["Ireland", "Netherlands", "Belgium"]
)]

df = df.pivot_table(
    index="year",
    columns="entity",
    values="wind",
    aggfunc="sum"
)

st.line_chart(df)


st.subheader("Energy Sources(Wind) in 2023")

data_2023 = data[
    (data["year"] == 2023) &
    (data["entity"].isin(["Ireland", "Netherlands", "Belgium"]))
]

st.bar_chart(
    data_2023,
    x="entity",
    y="wind"
)

st.subheader("Energy Sources(Gas) in 2023")

data_2023 = data[
    (data["year"] == 2023) &
    (data["entity"].isin(["Ireland", "Netherlands", "Belgium"]))
]

st.bar_chart(
    data_2023,
    x="entity",
    y="gas"
)

st.subheader("Energy Sources(Hydropower) in 2023")

data_2023 = data[
    (data["year"] == 2023) &
    (data["entity"].isin(["Ireland", "Netherlands", "Belgium"]))
]

st.bar_chart(
    data_2023,
    x="entity",
    y="hydropower"
)