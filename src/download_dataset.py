
from pathlib import Path
import requests
import zipfile
import io

# ==========================================
# 1. PROJECT FOLDER CONFIGURATION
# ==========================================

# Find the main project folder automatically
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Define where the dataset will be stored
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Create the folder if it doesn't exist
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. DATASET SOURCE
# ==========================================

# Official UCI Beijing Air Quality Dataset
DATASET_URL = (
    "https://archive.ics.uci.edu/static/public/501/"
    "beijing+multi+site+air+quality+data.zip"
)


# ==========================================
# 3. CHECK EXISTING DATASET
# ==========================================

# Find only the official monitoring-station CSVs
existing_files = list(RAW_DATA_DIR.glob("PRSA_Data_*.csv"))

if len(existing_files) == 12:
    print("Dataset already downloaded!")
    print("Found 12 monitoring-station CSV files.")
    print("Skipping download.")

else:
    # ==========================================
    # 4. DOWNLOAD DATASET
    # ==========================================

    print("Downloading Beijing Air Quality Dataset...")

    response = requests.get(DATASET_URL, timeout=120)
    response.raise_for_status()

    print("Download successful!")
    print("Extracting CSV files...")

    # ==========================================
    # 5. EXTRACT DATASET
    # ==========================================

    def extract_csv_files(zip_bytes):
        """Extract station CSVs from ZIP archives."""

        with zipfile.ZipFile(io.BytesIO(zip_bytes)) as archive:

            for filename in archive.namelist():

                # Handle ZIP files inside the main ZIP
                if filename.lower().endswith(".zip"):

                    nested_zip = archive.read(filename)
                    extract_csv_files(nested_zip)

                # Extract only monitoring-station CSVs
                elif (
                    Path(filename).name.startswith("PRSA_Data_")
                    and filename.lower().endswith(".csv")
                ):

                    output_path = (
                        RAW_DATA_DIR / Path(filename).name
                    )

                    with output_path.open("wb") as file:
                        file.write(archive.read(filename))

                    print("Saved:", output_path.name)

    extract_csv_files(response.content)


# ==========================================
# 6. VERIFY DATASET
# ==========================================

station_files = sorted(
    RAW_DATA_DIR.glob("PRSA_Data_*.csv")
)

print("\n===================================")
print("DATASET VERIFICATION")
print("===================================")

print("Total station CSV files:", len(station_files))

for file in station_files:
    print(file.name)

if len(station_files) == 12:
    print("\nSUCCESS: All 12 station files are available!")
else:
    print("\nWARNING: Expected 12 station files.")

print("\nDataset location:")
print(RAW_DATA_DIR)
