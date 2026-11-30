# Hourly PM2.5 Concentration Forecasting

**Applied Machine Learning Capstone | Regression | Work in progress**

Developer: Anant Sharma (Batch 25) and Aditya Choudhary ( Batch 26 )

## Objective
Predict PM2.5 concentration (µg/m³) one hour ahead at the Beijing Aotizhongxin monitoring station using past pollution readings, observed weather, and calendar features. This is a genuine forecasting task: no future readings are used as features.

## Dataset
UCI Beijing Multi-Site Air Quality Dataset: https://archive.ics.uci.edu/dataset/501/beijing+multi+site+air+quality+data
The notebook downloads the public dataset automatically. Data source should be cited in the report.

## Models
- Persistence baseline (next hour equals current PM2.5)
- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor

## Evaluation
Chronological 70/15/15 train/validation/test split. MAE, MSE, RMSE and R². The validation set is used for model choice; the test set is reserved for final reporting.

## Windows / VS Code quick start
1. Open this folder in VS Code. Install Microsoft's **Python** and **Jupyter** extensions.
2. Open a PowerShell terminal in VS Code.
3. Create an environment: `py -3.12 -m venv .venv` (or `py -m venv .venv` if 3.12 is unavailable).
4. Install packages without needing activation: `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`
5. Open `notebooks/PM25_Forecasting_Capstone.ipynb`, click **Select Kernel**, choose the `.venv` Python interpreter.
6. Run cells from top to bottom. An internet connection is needed for the initial download.
7. Inspect generated figures and results. Use the **real output** when writing the report.

## Project structure
`data/raw` original CSV; `data/processed` processed tables; `notebooks` capstone notebook; `figures` charts; `models` fitted model; `report` and `presentation` submission materials; `docs` notes.

## Important limitations
The initial project uses one station; model performance may not generalize to other stations. Weather variables are observed through the forecast origin, not future forecasts. The notebook must be executed to generate real metrics.

## Academic note
The supplied course guidelines specify a two-member group; confirm individual submission approval with the instructor.
