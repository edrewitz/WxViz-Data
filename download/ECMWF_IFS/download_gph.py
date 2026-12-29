import os 
import xarray as xr
from wxdata import ecmwf_ifs
from pathlib import Path

import glob
import xarray as xr

# Get the absolute directory where this python script is located in the WxViz GitHub Repository
repo_root = Path(os.environ.get("GITHUB_WORKSPACE") or Path(__file__).resolve().parents[1])

data_dir = (repo_root / "ECMWF_IFS" / "GPH").resolve()

ecmwf_ifs(
    variables=['geopotential height'],
    levels=[850, 500, 200],
    source='ecmwf',
    process_data=False,
    clear_data=True,
    custom_directory=data_dir,
    return_values=False,
)

