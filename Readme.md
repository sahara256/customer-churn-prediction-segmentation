# Customer Churn Prediction & Segmentation

## Project Overview
This project predicts customer churn using XGBoost and segments customers using K-Means clustering.

## Features
- Customer Churn Prediction
- Customer Segmentation
- MLflow Experiment Tracking
- FastAPI REST API
- Streamlit Dashboard

## Tech Stack
- Python
- Pandas
- Scikit-Learn
- XGBoost
- K-Means
- MLflow
- FastAPI
- Streamlit

## Project Structure

├── Data
├── model
├── Notebooks
├── app
├── dashboard
├── Report

## Run FastAPI

uvicorn app.main:app --reload

## Run Streamlit

streamlit run dashboard/streamlit_app.py