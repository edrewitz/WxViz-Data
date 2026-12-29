import os 
import xarray as xr
from wxdata import ecmwf_ifs
from pathlib import Path

import glob
import xarray as xr

# Get the absolute directory where this python script is located in the WxViz GitHub Repository
repo_root = Path(os.environ.get("GITHUB_WORKSPACE") or Path(__file__).resolve().parents[1])

data_dir = (repo_root / "ECMWF_IFS" / "GPH").resolve()

print(data_dir)

ecmwf_ifs(
    variables=['geopotential height'],
    levels=[850, 500, 200],
    source='ecmwf',
    process_data=False,
    clear_data=True,
    custom_directory=data_dir,
    return_values=False,
)



grib_files = sorted(glob.glob(f"{repo_root}/**/*.grib*", recursive=True))
print("GRIB files found:", len(grib_files), grib_files[:2])

if grib_files:
    # Opens the file directly without wxdata hiding the error
    raw_ds = xr.open_dataset(grib_files[0], engine="cfgrib")
    print("Successfully opened:", list(raw_ds.data_vars))