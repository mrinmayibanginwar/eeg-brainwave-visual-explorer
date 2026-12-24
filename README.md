# Tabular-EEG-to-Visual Explorer
Student: Mrinmayi Banginwar, SIASUG2023-0154

An interactive visual explorer that converts tabular EEG emotion recordings into 49×52 color "brainwave fingerprints" to explore similarity and clustering across Positive, Neutral, and Negative states.

## Screenshots
![Gradio App](screenshots/gradio_app.png)
![Streamlit App](screenshots/streamlit_app.png)

## Data
"EEG Brainwave Dataset: Feeling Emotions" (Kaggle, J. J. Bird et al.). 2132 rows, 2548 features, 3 labels (`NEUTRAL`: 716, `NEGATIVE`: 708, `POSITIVE`: 708).
Source: https://www.kaggle.com/datasets/birdy654/eeg-brainwave-dataset-feeling-emotions
Download `emotions.csv` from Kaggle and place it at `data/emotions.csv` (raw data is not uploaded to this repo). Attribution: J. J. Bird et al. (DISP'19, Complexity 2019); check the Kaggle data card for current terms/licence.

## Run (Python 3.10+)
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python prepare_dataset.py
    python extract_features.py
    python main.py --item 0 --rep all
    python app_gradio.py
    streamlit run app_streamlit.py

## Method
- Fingerprint: z-score each feature, clip to ±3, group by family, reshape to 49x52.
- Representations: all features, FFT only, non-FFT; each PCA(50) + L2 norm.
- Similarity: cosine. Arrangements: original file order, random, greedy nearest-neighbour chain.

## Limitations
- Labels are not used to build embeddings, but are used to evaluate them.
- No participant or time IDs in the CSV. Related windows may be neighbours, so scores do not show generalisation to new people.
- Neighbouring pixels are not physically neighbouring signals.

## Links
Report: [Visual Data Exploration Report](https://docs.google.com/document/d/1D_e6oHISpB0f9Pm36s_iDGCyDmrYhLzTyRbM3S4JRig/edit?usp=sharing)  

Video: [YouTube Showcase](https://youtu.be/KM9_MpG8_f4)

## AI and collaboration disclosure
Gemini assisted with assignment breakdown, selecting an interdisciplinary psychology/EEG dataset, debugging the Windows OneDrive PermissionError, interpreting Precision@10 results, and drafting the report outline.
I verified code execution locally in .venv, confirmed Precision@10 outputs directly from python main.py, and inspected both Gradio and Streamlit UIs manually.

Collaborators: none (individual project).
