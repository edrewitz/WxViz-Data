#!/bin/bash

# This shell script is the pipeline for ECMWF IFS 500 MB Geopotential Height Python scripts for the WxViz Repository
# This script is written and maintained by Eric J. Drewitz

# Exit immediately if a command exits with a non-zero status
set -euo pipefail

# Prevent Miniconda from your YAML from colliding with Micromamba
unset CONDA_PREFIX CONDA_DEFAULT_ENV CONDA_EXE _CE_M _CE_CONDA

# Define environment name
ENV_NAME="ecmwf_ifs_gph_500"

echo "========================================="
echo "Setting up Micromamba & environment: $ENV_NAME"
echo "========================================="

# Bootstrap micromamba if not already available
if ! command -v micromamba &> /dev/null; then
    mkdir -p "$HOME/.local/bin"
    curl -fsSL "https://micro.mamba.pm/api/micromamba/linux-64/latest" | tar -xvj -C "$HOME/.local/bin" --strip-components=1 bin/micromamba
    export PATH="$HOME/.local/bin:$PATH"
fi

export MAMBA_ROOT_PREFIX="${RUNNER_TEMP:-$HOME}/micromamba"

# Initialize micromamba shell hook so `micromamba activate` runs all activate.d scripts
eval "$(micromamba shell hook --shell bash)"

# Create the environment and explicitly include cfgrib & eccodes from conda-forge
echo "========================================="
echo "Creating $ENV_NAME Environment..."
echo "Installing wxdata, cfgrib, and eccodes..."
echo "========================================="

micromamba create -y -n "$ENV_NAME" -c conda-forge --override-channels \
    python=3.13 wxdata cfgrib eccodes "jasper=4.2.*"

micromamba activate "$ENV_NAME"

# Verify cfgrib and eccodes load properly in xarray (prints exact error if anything is wrong)
python -c "import cfgrib, cfgrib.xarray_plugin, xarray as xr; print('xarray engines:', list(xr.backends.list_engines())); assert 'cfgrib' in xr.backends.list_engines()"

echo "========================================="
echo "Setup complete! Environment '$ENV_NAME' is ready."
echo "========================================="

### PATHS ###

# Always resolves to the top-level WxViz/ folder
REPO_ROOT="$(git rev-parse --show-toplevel)"
cd "$REPO_ROOT"

### Running Python Scripts ###

python -u download/ECMWF_IFS/download_gph.py
python -u plotting/ECMWF_IFS/Dynamics/GPH/gph_500.py