# Beginner execution guide

1. Extract the ZIP and open the **PM25-Forecasting** folder in VS Code (File > Open Folder).
2. Open Terminal > New Terminal (PowerShell).
3. Run `py --version`. If Python is missing, install Python 3.12 from python.org.
4. Run `py -3.12 -m venv .venv` (or `py -m venv .venv`).
5. Run `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.
6. Open `notebooks/PM25_Forecasting_Capstone.ipynb`. Select the `.venv` kernel at top right.
7. Run the first code cell. If it prints the project root, proceed one cell at a time using Shift+Enter.
8. The download cell needs internet. If it fails, download the UCI archive manually and put its station CSV in `data/raw/`, then rerun the download/load cell.
9. Wait for model training (Random Forest can take several minutes).
10. Check output metrics and figures. Save the notebook with outputs (Ctrl+S). Do not claim metrics until executed.
11. If errors appear, copy the entire error and the cell title into ChatGPT.

Outputs: `figures/*.png`, `models/best_pm25_model.joblib`, `data/processed/modeling_dataset.csv`, `report/model_metrics.csv`.

The notebook is the primary deliverable. The report and presentation should be written from its actual outputs.
