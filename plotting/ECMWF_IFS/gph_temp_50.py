#!/usr/bin/env python3

# This script plots the ECMWF IFS 50mb Geopotential Height & Temperature Graphics

# This script was written by Eric J. Drewitz

###############
### IMPORTS ###
###############

import os
import matplotlib as mpl
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import numpy as np
import pandas as pd
import gc
import shutil

from datetime import(
    datetime, 
    timedelta, 
    UTC
)

from datetime import datetime, timedelta, UTC
from pathlib import Path
from wxdata import(
    ecmwf_ifs,
    cyclic_point
)

mpl.rcParams['font.weight'] = 'bold'
plt.rcParams['figure.dpi'] = 200
plt.rcParams['savefig.dpi'] = 200

# Get the absolute directory where this python script is located in the WxViz GitHub Repository
repo_root = Path(os.environ.get("GITHUB_WORKSPACE") or Path(__file__).resolve().parents[1])

####################################################################
#### DOWNLOAD ECMWF IFS 10 MB GEOPOTENTIAL HEIGHT & TEMPERATURE ####
####################################################################

### SOURCE: ECMWF Open-Data ###

# Ingest our data (Default Settings in WxData ECMWF IFS Client)
# Western Bound = -180 (180°W)
# Eastern Bound = 180 (180°E)
# Southern Bound = -90 (90°S)
# Northern Bound = 90 (90°N)


ds = ecmwf_ifs(variables=['geopotential height',
                          'temperature'],
              levels=[50],
              clear_data=True,
              source='ecmwf',
              custom_directory=f"{repo_root}/ECMWF_IFS/GPH_T_10")

### SUBSET DATASET BY REGION ###
nh_ds = ds.sel(longitude=slice(-180, 180, 1),
               latitude=slice(90, 0, 1))

sh_ds = ds.sel(longitude=slice(-180, 180, 1),
               latitude=slice(0, -90, 1))

runtime = pd.to_datetime(ds['valid_time'].values)

### IMAGE PATHS ###
target_folder_nh = os.path.join(repo_root, f"Graphics/Maps/ECMWF IFS/Dynamics/Geopotential Height & Temperature/50/Northern Hemisphere/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_sh = os.path.join(repo_root, f"Graphics/Maps/ECMWF IFS/Dynamics/Geopotential Height & Temperature/50/Southern Hemisphere/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")

# Extract the current time in UTC
now = datetime.now(UTC)

# Create our graphics directories
os.makedirs(target_folder_nh, exist_ok=True)
os.makedirs(target_folder_sh, exist_ok=True)

### RESOLVES THE 180 DEGREE MERIDIAN FOR HEMISPHERIC PLOTS ###

nh_geopotential_height, nh_longitude = cyclic_point(nh_ds,
                                   'geopotential_height')

nh_temperature, nh_longitude = cyclic_point(nh_ds,
                                   'air_temperature')

sh_geopotential_height, sh_longitude = cyclic_point(sh_ds,
                                   'geopotential_height')

sh_temperature, sh_longitude = cyclic_point(sh_ds,
                                   'air_temperature')

#### NORTHERN HEMISPHERE ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_nh}"):
        os.remove(f"{target_folder_nh}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.NorthPolarStereo())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-180, 180, 20, 90], ccrs.PlateCarree())
    
    # Add our features to the map 
    # Add our coastlines
    ax.add_feature(cfeature.COASTLINE.with_scale('50m'), 
                   linewidth=0.75, 
                   zorder=3)
    
    # Add Borders
    ax.add_feature(
        cfeature.BORDERS.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    
    # Add the oceans, land, states, lakes and Canadian provinces and color them light cyan
    ax.add_feature(cfeature.OCEAN, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAKES, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAND, 
                   color='navajowhite', 
                   zorder=1)
    
    # 50mb Geopotential Height Contours
    c = ax.contour(nh_longitude, 
                   nh_ds['latitude'], 
                   nh_geopotential_height[i, :, :]/10, 
                   levels=np.arange(1850, 2160, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=1)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 50mb Temperature Filled Contours
    cs = ax.contourf(nh_longitude, 
                   nh_ds['latitude'], 
                   nh_temperature[i, :, :], 
                   levels=np.arange(-85, -25, 5), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap='seismic',
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.85, 
                 pad=0.01,
                 ticks=np.arange(-85, -25, 5))
    

    # Plot title
    plt.title(f"ECMWF IFS 0.25x0.25 DEGREE 50 MB GEOPOTENTIAL HEIGHT [DM] & TEMPERATURE [℃]", 
                   fontsize=7, 
                   fontweight='bold',
                   bbox=dict(boxstyle='round', 
                                facecolor='bisque'),
                   loc='left')
    
    # Extract our valid time as a datetime object
    valid_time = pd.to_datetime(ds['valid_time'].values)
    
    # Gets our new forecast hour (eventhough we are plotting the initial frame)
    times = ds['step'].values
    forecast_time = valid_time + timedelta(hours=int(times[i]))
    
    # Secondary title for our model runtime
    plt.title(f"Forecast Valid: {forecast_time.strftime('%m/%d/%Y %H:00')} (t+{int(times[i])} HR)\nModel Initialization: {valid_time.strftime('%m/%d/%Y %H:00')} UTC", 
                    fontsize=6, 
                    fontweight='bold',
                    bbox=dict(boxstyle='round', 
                                facecolor='bisque'),
                    loc='right')
    
    # Adding my signature on the plot
    ax.text(0, 
            -0.001, 
            f"Plot Created by Eric J. Drewitz at {now.strftime('%m/%d %H:%M')} UTC - Powered by WxData", 
            transform=ax.transAxes, 
            fontsize=6, 
            fontweight='bold', 
            bbox=dict(boxstyle='round', 
                    facecolor='bisque'),
            zorder=15)
    
    # Filename
    if int(times[i]) < 10:
        filename = f"ecmwf_ifs_gph_temp_50_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"ecmwf_ifs_gph_temp_50_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"ecmwf_ifs_gph_temp_50_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_nh}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"ECMWF IFS 0.25x0.25 Degree 50mb Geopotential Height & Temperature Northern Hemisphere Saved To: f:{target_folder_nh}")

#### SOUTHERN HEMISPHERE ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_sh}"):
        os.remove(f"{target_folder_sh}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.SouthPolarStereo())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-180, 180, -90, -20], ccrs.PlateCarree())
    
    # Add our features to the map 
    # Add our coastlines
    ax.add_feature(cfeature.COASTLINE.with_scale('50m'), 
                   linewidth=0.75, 
                   zorder=3)
    
    # Add Borders
    ax.add_feature(
        cfeature.BORDERS.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    
    # Add the oceans, land, states, lakes and Canadian provinces and color them light cyan
    ax.add_feature(cfeature.OCEAN, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAKES, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAND, 
                   color='navajowhite', 
                   zorder=1)
    
    # 50mb Geopotential Height Contours
    c = ax.contour(sh_longitude, 
                   sh_ds['latitude'], 
                   sh_geopotential_height[i, :, :]/10, 
                   levels=np.arange(1850, 2160, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=1)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 50mb Temperature Filled Contours
    cs = ax.contourf(sh_longitude, 
                   sh_ds['latitude'], 
                   sh_temperature[i, :, :], 
                   levels=np.arange(-85, -25, 5), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap='seismic',
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.85, 
                 pad=0.01,
                 ticks=np.arange(-85, -25, 5))
    

    # Plot title
    plt.title(f"ECMWF IFS 0.25x0.25 DEGREE 50 MB GEOPOTENTIAL HEIGHT [DM] & TEMPERATURE [℃]", 
                   fontsize=7, 
                   fontweight='bold',
                   bbox=dict(boxstyle='round', 
                                facecolor='bisque'),
                   loc='left')
    
    # Extract our valid time as a datetime object
    valid_time = pd.to_datetime(ds['valid_time'].values)
    
    # Gets our new forecast hour (eventhough we are plotting the initial frame)
    times = ds['step'].values
    forecast_time = valid_time + timedelta(hours=int(times[i]))
    
    # Secondary title for our model runtime
    plt.title(f"Forecast Valid: {forecast_time.strftime('%m/%d/%Y %H:00')} (t+{int(times[i])} HR)\nModel Initialization: {valid_time.strftime('%m/%d/%Y %H:00')} UTC", 
                    fontsize=6, 
                    fontweight='bold',
                    bbox=dict(boxstyle='round', 
                                facecolor='bisque'),
                    loc='right')
    
    # Adding my signature on the plot
    ax.text(0, 
            -0.001, 
            f"Plot Created by Eric J. Drewitz at {now.strftime('%m/%d %H:%M')} UTC - Powered by WxData", 
            transform=ax.transAxes, 
            fontsize=6, 
            fontweight='bold', 
            bbox=dict(boxstyle='round', 
                    facecolor='bisque'),
            zorder=15)
    
    # Filename
    if int(times[i]) < 10:
        filename = f"ecmwf_ifs_gph_temp_50_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"ecmwf_ifs_gph_temp_50_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"ecmwf_ifs_gph_temp_50_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_sh}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"ECMWF IFS 0.25x0.25 Degree 50mb Geopotential Height & Temperature Southern Hemisphere Saved To: f:{target_folder_sh}")

### DELETES MODEL RUNS THAT ARE OVER 12 HOURS OLD ###

cutoff = runtime - timedelta(hours=12)

base_paths = [Path(f"Graphics/Maps/ECMWF IFS/Dynamics/Geopotential Height & Temperature/50/Northern Hemisphere/"),
              Path(f"Graphics/Maps/ECMWF IFS/Dynamics/Geopotential Height & Temperature/50/Southern Hemisphere/")]

for base_path in base_paths:
    for date_dir in base_path.iterdir():
        if not date_dir.is_dir():
            continue

        for hour_dir in date_dir.iterdir():
            if not hour_dir.is_dir():
                continue

            try:
                # Parse folder name and explicitly set it to UTC (offset-aware)
                run_time = datetime.strptime(
                    f"{date_dir.name} {hour_dir.name}", "%m %d %Y %H"
                )
            except ValueError:
                continue

            if run_time < cutoff:
                shutil.rmtree(hour_dir)
                print(f"Deleted expired run folder: {hour_dir}")

        # Remove the date folder if all run hour subfolders inside it were deleted
        if not any(date_dir.iterdir()):
            date_dir.rmdir()