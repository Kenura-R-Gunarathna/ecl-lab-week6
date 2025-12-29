import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import numpy as np
    import plotly.graph_objects as go
    return go, mo, np, pd


@app.cell
def _(mo):
    mo.md(r"""
    # Capacitance vs Period Analysis
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Calibration
    """)
    return


@app.cell
def _(pd):
    # Load the data provided in CSV format
    # Columns expected: C_uF, f_Hz
    df = pd.read_csv("./data/cap_vs_freq_lab_data.csv")
    return (df,)


@app.cell
def _(df, go, mo, np):
    # 1. DATA PRE-PROCESSING
    # Calculate Period T from Frequency f (T = 1/f)
    df['T_s'] = 1 / df['f_Hz']

    # 2. PERFORM LINEAR REGRESSION (The "NumPy Way")
    # We want T = m*C + c
    # np.polyfit(x, y, degree) returns [slope, intercept]
    slope, intercept = np.polyfit(df['C_uF'], df['T_s'], 1)

    # Generate the "Best Fit" line data points
    df['T_experimental'] = (slope * df['C_uF']) + intercept

    # 3. THEORETICAL CALCULATIONS
    # Theoretical: T = 630.63 * 10^-6 * C
    df['T_theoretical'] = (630.63 * 10**-6) * df['C_uF']

    # 4. PLOTTING
    fig = go.Figure()

    # Scatter plot for Real Measured Data
    fig.add_trace(go.Scatter(
        x=df['C_uF'], 
        y=df['T_s'],
        mode='markers',
        name='Measured Data',
        marker=dict(size=10, color='black')
    ))

    # Line for Experimental Best Fit (Calculated)
    fig.add_trace(go.Scatter(
        x=df['C_uF'], 
        y=df['T_experimental'],
        mode='lines',
        name=f'Best Fit (y={slope:.5f}x + {intercept:.5f})',
        line=dict(color='red')
    ))

    # Line for Theoretical 
    fig.add_trace(go.Scatter(
        x=df['C_uF'], 
        y=df['T_theoretical'],
        mode='lines',
        name='Theoretical (Slope = 0.00063)',
        line=dict(dash='dash', color='blue')
    ))

    # Formatting
    fig.update_layout(
        title="Period (T) vs Capacitance (C)",
        xaxis_title="Capacitance (uF)",
        yaxis_title="Period T (s)",
        template="plotly_white",
        hovermode="x unified"
    )

    # Display in Marimo
    mo.ui.plotly(fig)
    return intercept, slope


@app.cell
def _(df, intercept, mo, slope):
    display_df = df.copy()

    # Round the numbers
    display_df = display_df.round({
        'C_uF': 2,
        'f_Hz': 1,
        'T_s': 6,
        'T_experimental': 6,
        'T_theoretical': 6
    })

    # Rename columns to include clear Units
    display_df = display_df.rename(columns={
        'C_uF': 'Capacitance (µF)',
        'f_Hz': 'Frequency (Hz)',
        'T_s': 'T Measured (s)',
        'T_experimental': 'T Exp. Fit (s)',
        'T_theoretical': 'T Theory (s)'
    })

    # Display the formatted table
    mo.vstack([
        mo.md(f"""
        ### Regression Results
        **Equation:** $T = {slope:.5f} \cdot C + {intercept:.5f}$
        """),
        mo.ui.table(display_df, selection=None)
    ])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Model Verification
    """)
    return


@app.cell
def _(mo, pd):
    df_mv = pd.read_csv("./data/cap_freq_model_validation.csv")
    mo.ui.table(df_mv)
    return (df_mv,)


@app.cell
def _(df_mv, intercept, mo, np, slope):
    df_mv['C_pred_uF'] = (df_mv['T_out_s'] - intercept) / slope

    df_mv['Error_%'] = np.abs((df_mv['C_pred_uF'] - df_mv['C_actual_uF']) / df_mv['C_actual_uF']) * 100

    display_mv = df_mv.copy()

    display_mv = display_mv.round({
        'C_actual_uF': 2,
        'T_out_s': 6,
        'C_pred_uF': 2,
        'Error_%': 2
    })

    display_mv = display_mv.rename(columns={
        'C_actual_uF': 'Actual C (µF)',
        'T_out_s': 'Measured Period (s)',
        'C_pred_uF': 'Predicted C (µF)',
        'Error_%': 'Error (%)'
    })

    mo.vstack([
        mo.md("### Model Validation Results"),
        mo.ui.table(display_mv, selection=None)
    ])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Measuring Unknown Capacitance
    """)
    return


@app.cell
def _(mo, pd):
    df_uk = pd.read_csv("./data/unknown_cap.csv")
    mo.ui.table(df_uk)
    return (df_uk,)


@app.cell
def _(df_uk, intercept, mo, slope):
    df_uk['C_pred_uF'] = (df_uk['T_out_s'] - intercept) / slope

    display_uk = df_uk.copy()

    display_uk = display_uk.round({
        'T_out_s': 6,
        'C_pred_uF': 2
    })

    # 4. Rename columns to include Units
    display_uk = display_uk.rename(columns={
        'C_unk_uF': 'Capacitor ID',
        'T_out_s': 'Measured Period (s)',
        'C_pred_uF': 'Predicted C (µF)'
    })

    # 5. Display
    mo.vstack([
        mo.md("### Measured Unknown Capacitor Results"),
        mo.ui.table(display_uk, selection=None)
    ])
    return


@app.cell
def _(go, mo, pd):
    scenarios = ['Standard (Ra, Rb)', 'Diode Mod (Swap Rb, Ra)']

    measured_dc = [75.28, 23.28]  # Yellow highlighted values
    predicted_dc = [81.08, 56.60] # Predicted values

    # Create the Interactive Bar Chart
    fig2 = go.Figure()

    # Bar for Measured Data
    fig2.add_trace(go.Bar(
        x=scenarios,
        y=measured_dc,
        name='Measured Duty Cycle',
        text=[f"{val}%" for val in measured_dc],
        textposition='auto',
        marker_color='#EF553B' # Red-ish
    ))

    # Bar for Predicted Data
    fig2.add_trace(go.Bar(
        x=scenarios,
        y=predicted_dc,
        name='Predicted Duty Cycle',
        text=[f"{val}%" for val in predicted_dc],
        textposition='auto',
        marker_color='#636EFA' # Blue-ish
    ))

    # Chart Formatting
    fig2.update_layout(
        title='Duty Cycle Reduction: Standard vs Diode Config',
        yaxis_title='Duty Cycle (%)',
        yaxis_range=[0, 100],
        barmode='group', # Groups bars side-by-side
        template='plotly_white',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )

    # Create a Detailed Data Table (Side Content)
    # We restructure the rows/cols to match your spreadsheet logic
    details = {
        "Metric": ["t_on (s)", "T Period (s)", "Duty Cycle (%)"],
        "Std. Measured": [0.003399, 0.004515, 75.28],
        "Std. Predicted": [0.003000, 0.003700, 81.08],
        "Mod. Measured": [0.001082, 0.004648, 23.28],
        "Mod. Predicted": [0.003000, 0.005300, 56.60]
    }
    df_details = pd.DataFrame(details)

    # Optional: Format the table numbers
    df_display = df_details.round(4)

    # Render Side-by-Side using hstack
    # widths=[1, 1] means they take up equal space
    mo.vstack([
        mo.md("### NE555 Configuration Analysis"),
        mo.md("Comparing standard operation vs. the 'Diode Steering' modification to achieve <50% duty cycle."),
        mo.ui.plotly(fig2), 
        mo.vstack([
            mo.md("**Detailed Measurements**"),
            mo.ui.table(df_display, selection=None)
        ])
    ])

    return


if __name__ == "__main__":
    app.run()
