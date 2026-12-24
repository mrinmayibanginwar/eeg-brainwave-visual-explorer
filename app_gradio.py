import random
import gradio as gr
from visual_analysis import meta, order
from grid_generator import grid, fingerprint, CELL_W, CELL_H, COLS
from words import *

LAST = -(-len(meta) // PAGE)

def ids_on(arr, rep, page):
    return order(ORDERS[arr], DATA[rep])[(int(page) - 1) * PAGE:int(page) * PAGE]

def render(arr, rep, page, sel):
    top, text, table = result(sel, DATA[rep])
    return (grid(ids_on(arr, rep, page), sel, set(top)), text,
            fingerprint(sel, 5), grid([sel, *top], sel), table)

def click(arr, rep, page, sel, evt: gr.SelectData):
    ids = ids_on(arr, rep, page)
    n = (evt.index[1] // CELL_H) * COLS + evt.index[0] // CELL_W
    return int(ids[n]) if n < len(ids) else sel

with gr.Blocks(title="Feelings in Brain Waves") as demo:
    gr.Markdown("# Feelings in Brain Waves\n" + INTRO)
    sel = gr.State(0)
    with gr.Row():
        arr = gr.Radio(list(ORDERS), value=list(ORDERS)[0], label="How should the pictures be lined up?")
        rep = gr.Radio(list(DATA), value=list(DATA)[0], label="What should be compared?")
    gr.Markdown("## 1. Click any picture\nBlack border = your pick. Gold border = its closest matches.")
    page = gr.Slider(1, LAST, value=1, step=1, label=f"Page (30 pictures each, {LAST} pages)")
    board = gr.Image(show_label=False, interactive=False)
    surprise = gr.Button("🎲 Pick one for me")
    gr.Markdown("## 2. See what you picked")
    with gr.Row():
        big = gr.Image(label="Your pick, enlarged")
        info = gr.Markdown()
    gr.Markdown("## 3. Recordings that look most like it\nYour pick comes first, then the 5 closest.")
    near = gr.Image(show_label=False)
    table = gr.Dataframe()
    io = dict(inputs=[arr, rep, page, sel], outputs=[board, info, big, near, table])
    board.select(click, [arr, rep, page, sel], sel).then(render, **io)
    surprise.click(lambda: random.randrange(len(meta)), None, sel).then(render, **io)
    for c in (arr, rep, page):
        c.change(render, **io)
    demo.load(render, **io)

demo.launch()
