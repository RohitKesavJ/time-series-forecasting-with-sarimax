SARIMAX Forecasting Tool
Overview

The SARIMAX Forecasting Tool is an interactive web application built with Streamlit that performs time series forecasting using the Seasonal AutoRegressive Integrated Moving Average with eXogenous regressors (SARIMAX) model.
It enables users to select external variables dynamically, visualize correlations, and generate forecasts with confidence intervals.

Features

Automated model selection using pmdarima.auto_arima

Interactive user interface developed with Streamlit

Grouped exogenous variable selection with checkbox controls

Correlation computation between target and external variables

Forecast visualization with upper and lower confidence bounds

Customizable forecast horizon and seasonal configuration

Technology Stack

Programming Language: Python 3.12

Framework: Streamlit

Libraries:

pandas

numpy

statsmodels

pmdarima

scikit-learn

openpyxl

Project Structure
Sarimax UI/
│
├── app.py                # Main Streamlit application
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
└── Steel factors2.xlsx   # Input dataset (local file)

Installation

Clone or download this repository.

Navigate to the project directory:

cd "Sarimax UI"


Install the required dependencies:

pip install -r requirements.txt

Running the Application

To launch the Streamlit app, execute:

streamlit run app.py


The application will automatically open in your default web browser at:

http://localhost:8501

Data Requirements

The application expects an Excel file with the following structure:

A Month column containing date values.

A Price column representing the target variable.

Multiple exogenous variables (e.g., F1, F2, ..., F8).

These variables are used for correlation analysis and as predictors in the SARIMAX model.

Usage Workflow

Launch the application using the command above.

Review available exogenous variables displayed in the left column.

Select one or more variables for inclusion in the SARIMAX model.

View the correlation values with the target variable.

Generate forecasts and visualize observed versus predicted data with confidence intervals.

Model Configuration

The SARIMAX model is automatically optimized using the auto_arima function, which determines:

The best non-seasonal parameters (p, d, q)

The best seasonal parameters (P, D, Q, S)

These parameters are then used to fit the model and forecast the specified number of future periods.

Notes

Ensure all required columns exist and are correctly formatted in the dataset.

The forecast horizon and seasonal period (m=12 for monthly data) can be modified within the code as needed.

Model training time may vary based on dataset size and complexity.

License

This project is licensed under the MIT License.
Users are free to modify and distribute the software in compliance with the license terms.

Author

Rohit Kesav J.