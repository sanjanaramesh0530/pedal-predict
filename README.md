# Bike Rental Predictor

A simple website that estimates how many bikes will be rented in a given hour.

**Live website:** https://pedal-predict-c27qecphsm8cd3eeg4kfbd.streamlit.app

## How to use it
Choose a date, time and weather, then click **Predict**.

## How it works
The program learned from bike rental records from 2011 and 2012,
using a method called Random Forest.

## Files
- `app.py`: the website
- `requirements.txt`: tools the website needs
- `hour.csv`: past rental records
- `bike_sharing_demand.ipynb`: the analysis and testing

## Data
UCI Bike Sharing Dataset (this copy was taken from Packt's workshop page on GitHub).

## Note
This is a learning project. It does not predict today's rentals.
