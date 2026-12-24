import random
import streamlit as st
from visual_analysis import meta, order, neighbour_agreement
from grid_generator import grid, fingerprint
from words import *

st.set_page_config(page_title="Feelings in Brain Waves", layout="wide")
st.title("Feelings in Brain Waves")
st.markdown(INTRO)
arr = ORDERS[st.sidebar.radio("How should the pictures be lined up?", list(ORDERS))]
rep = DATA[st.sidebar.radio("What should be compared?", list(DATA))]
if st.sidebar.button("🎲 Pick one for me"):
    st.session_state.pick = random.choice(meta.id.tolist())
pick = st.sidebar.selectbox("Choose a recording", meta.id, key="pick")
sel = meta.id.tolist().index(pick)
page = st.sidebar.number_input("Page of pictures", 1, -(-len(meta) // PAGE), 1)
top, text, table = result(sel, rep)

st.header("1. Your pick")
left, right = st.columns([1, 2])
left.image(fingerprint(sel, 5))
right.markdown(text)
st.header("2. Recordings that look most like it")
st.image(grid([sel, *top], sel))
st.dataframe(table, hide_index=True)
st.header("3. Browse all recordings")
st.caption("Black border = your pick. Gold border = its closest matches.")
st.image(grid(order(arr, rep)[(page - 1) * PAGE:page * PAGE], sel, set(top)))
if st.checkbox("How often do look-alikes share a feeling?"):
    for name, r in DATA.items():
        st.write(f"**{name}**: share of the 10 closest matches with the same feeling")
        st.dataframe({MOOD[k]: [f"{v:.0%}"] for k, v in neighbour_agreement(r).items()})
