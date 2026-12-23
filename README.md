# CST1510 Data App

A Streamlit web app where a registered user can log in, browse and search COVID-19 data for 231 countries, see a dashboard of charts, add, edit and delete rows, and ask an AI questions about the data. It is coursework for CST1510, built week by week from an API to a database to a web app.

**Live App:** https://cst1510cw2-zircssfomujxkef7ntkja3.streamlit.app

**Data:** COVID-19 cases and deaths by country from the free disease.sh API: https://disease.sh/v3/covid-19/countries

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
python -m streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |
