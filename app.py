import pandas as pd
import numpy as np
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.model_selection import train_test_split
import streamlit as st
from pmdarima import auto_arima

# Load the data from Excel
data = pd.read_excel(r"C:\Users\Rohit Kesav J\OneDrive\Desktop\Ashok Leyland\Steel factors2.xlsx")

# Convert 'Month' to datetime type
data['Month'] = pd.to_datetime(data['Month'])

# Set the date as the index
data.set_index('Month', inplace=True)

# Define the target variable and external variables
y = data['Price']
X = data[['F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8']]

# Calculate correlations of exogenous variables with the target variable
correlations = X.corrwith(y)

# Split data into train and test sets (e.g., using 80% for training)
y_train, y_test, X_train, X_test = train_test_split(y, X, test_size=0.2, shuffle=False)

# Use pmdarima's auto_arima to determine the best order for SARIMAX model
auto_model = auto_arima(
    y_train,
    exogenous=X_train,
    seasonal=True,
    m=12,
    stepwise=True,
    trace=False
)

# Extract the best orders from the auto_arima model
best_order = auto_model.order  # (p, d, q)
best_seasonal_order = auto_model.seasonal_order  # (P, D, Q, S)

# Streamlit UI with full-screen layout
st.set_page_config(layout="wide")  # Enable wide layout for full-screen usage

# Title and description
st.title("Forecasting with SARIMAX")
st.markdown("Use this tool to forecast the target variable based on selected exogenous variables using the SARIMAX model.")

# Group definitions for proper alignment
groups = ['[Group 1]', '[Group 2]', '[Group 3]']
variables_grouped = [
    ['F1', 'F2', 'F3'],  # Variables in Group 1
    ['F4', 'F5', 'F6'],  # Variables in Group 2
    ['F7', 'F8']         # Variables in Group 3
]

# Initialize session state for checkboxes
if "checkbox_states" not in st.session_state:
    st.session_state.checkbox_states = {var: False for var in sum(variables_grouped, [])}

# Function to update all checkboxes
def update_checkboxes(state):
    for var in st.session_state.checkbox_states:
        st.session_state.checkbox_states[var] = state

# Main layout: Four columns in a full-width container
with st.container():
    col1, col4, col2, col3 = st.columns([1.5, 1, 1, 2])  # Adjust column ratios for better spacing

    # Column 1: Exogenous Variables (Descriptions only)
    with col1:
        st.subheader("Exogenous Variables:")
        for i, vars_list in enumerate(variables_grouped):
            st.write(f"**{groups[i]}**")  # Display group name
            for variable in vars_list:
                st.write(f"{variable}")  # Just display the variable without checkbox

    # Column 4: Checkboxes for selecting variables (with "Select All" and "Clear All" buttons)
    with col4:
        st.subheader("Select Exogenous Variables:")

        # Add "Select All" and "Clear All" buttons
        select_all, clear_all = st.columns([1, 1])
        with select_all:
            if st.button("Select All"):
                update_checkboxes(True)
        with clear_all:
            if st.button("Clear All"):
                # Clear all checkboxes
                update_checkboxes(False)  # Force deselect all checkboxes
                # Set the session state to False for all checkboxes
                for variable in sum(variables_grouped, []):
                    st.session_state.checkbox_states[variable] = False

        # Add checkboxes for each variable
        selected_exogenous = []
        for i, vars_list in enumerate(variables_grouped):
            for variable in vars_list:
                # Display checkbox with the state managed by session state
                checked = st.checkbox(variable, key=f"checkbox_{variable}", value=st.session_state.checkbox_states[variable])
                # Update session state
                st.session_state.checkbox_states[variable] = checked
                if checked:
                    selected_exogenous.append(variable)

    # Column 2: Correlations (with two spacings between groups)
    with col2:
        st.subheader("Correlation with Target Variable:")
        for i, vars_list in enumerate(variables_grouped):
            for variable in vars_list:
                st.write(f"{correlations[variable]:.2f}")

    # Column 3: Forecast Graph
    with col3:
        st.subheader("Forecast Results")

        if len(selected_exogenous) > 0:
            # Fit the SARIMAX model using the selected variables
            sarimax_model = SARIMAX(
                y_train,
                exog=X_train[selected_exogenous],  # Use the selected external variables
                order=best_order,
                seasonal_order=best_seasonal_order
            )

            sarimax_result = sarimax_model.fit()

            # Forecasting future values (e.g., 12 steps ahead)
            forecast_steps = 12
            forecast = sarimax_result.get_forecast(
                steps=forecast_steps,
                exog=X_test[selected_exogenous].iloc[:forecast_steps]
            )

            # Get forecast values and confidence intervals
            forecast_values = forecast.predicted_mean
            confidence_intervals = forecast.conf_int()

            # Create a new index for the forecast dates
            forecast_index = pd.date_range(
                start=y_test.index[-1],
                periods=forecast_steps + 1,
                freq='M'
            )[1:]

            # Assign the new index to forecast values and confidence intervals
            forecast_values.index = forecast_index
            confidence_intervals.index = forecast_index

            # Plot the results
            st.line_chart(pd.DataFrame({
                "Observed": y,
                "Forecast": forecast_values
            }))

            # Add confidence intervals
            st.area_chart(pd.DataFrame({
                "Lower Bound": confidence_intervals.iloc[:, 0],
                "Upper Bound": confidence_intervals.iloc[:, 1]
            }))
        else:
            st.warning("Please select at least one exogenous variable.")
