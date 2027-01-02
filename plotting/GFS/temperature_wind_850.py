#!/usr/bin/env python3

# This script plots GFS 850 MB Temperature & Wind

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
import metpy.calc as mpcalc
import metpy.plots as mpplots
import gc
import shutil

from matplotlib.colors import LinearSegmentedColormap
from datetime import(
    datetime, 
    timedelta, 
    UTC
)

from shapeography import(
    client,
    unzip,
    geometry
)

from pathlib import Path
from wxdata import gfs_0p25

#### DECIMATION FOR WIND BARB SPACING ####
global_decimate = 75
na_decimate = 30
conus_decimate = 10
eu_decimate = 10
sa_decimate = 30
af_decimate = 30
me_decimate = 10
as_decimate = 50
ausnz_decimate = 20
use_decimate = 5
usw_decimate = 5
usne_decimate = 3
usse_decimate = 3
usnw_decimate = 4
ussw_decimate = 4
usc_decimate = 3
usma_decimate = 2
usmw_decimate = 3
usnp_decimate = 3
ussp_decimate = 3
usnr_decimate = 3
ussr_decimate = 3
ussi_decimate = 3
usak_decimate = 8
ushi_decimate = 1

mpl.rcParams['font.weight'] = 'bold'
plt.rcParams['figure.dpi'] = 200
plt.rcParams['savefig.dpi'] = 200

# Get the absolute directory where this python script is located in the WxViz GitHub Repository
repo_root = Path(os.environ.get("GITHUB_WORKSPACE") or Path(__file__).resolve().parents[1])

### CREATE CUSTOM COLORMAP ###

colors = ['indigo',
          'darkblue',
          'dodgerblue',
          'cyan',
          'green',
          'darkorange',
          'orangered',
          'crimson',
          'darkred',
          'violet']

cmap = LinearSegmentedColormap.from_list("temperature", colors)


##################################################
#### DOWNLOAD GFS 850 MB TEMPERATURE & WIND ######
##################################################

### SOURCE: Amazon Web Services ###

# Ingest our data (Default Settings in WxData GFS Client)
# Western Bound = -180 (180°W)
# Eastern Bound = 180 (180°E)
# Southern Bound = -90 (90°S)
# Northern Bound = 90 (90°N)


ds = gfs_0p25(variables=['temperature',
                         'u-component of wind',
                         'v-component of wind'],
                levels=[850],
                source='aws',
                clear_data=True,
                custom_directory=f"{repo_root}/GFS/T_WIND_850")



# CONVERT FROM M/S TO KTS
ds['u_wind_component'] = ds['u_wind_component'] * 1.94384
ds['v_wind_component'] = ds['v_wind_component'] * 1.94384


runtime = pd.to_datetime(ds['valid_time'].values)

### SUBSET DATASET BY REGION ###
na_ds = ds.sel(longitude=slice(-180, -40, 1),
               latitude=slice(85, 20, 1))

conus_ds = ds.sel(longitude=slice(-130, -65, 1),
                  latitude=slice(50, 20, 1))

eu_ds = ds.sel(longitude=slice(-20, 50, 1),
               latitude=slice(75, 30, 1))

sa_ds = ds.sel(longitude=slice(-88, -30, 1),
               latitude=slice(15, -67, 1))

af_ds = ds.sel(longitude=slice(-20, 57, 1),
               latitude=slice(40, -37, 1))

me_ds = ds.sel(longitude=slice(25, 80, 1),
               latitude=slice(45, 10, 1))

as_ds = ds.sel(longitude=slice(53, 180, 1),
               latitude=slice(85, -10, 1))

ausnz_ds = ds.sel(longitude=slice(110, 180, 1),
               latitude=slice(-10, -50, 1))

use_ds = ds.sel(longitude=slice(-107, -65, 1),
                latitude=slice(50, 23 , 1))

usw_ds = ds.sel(longitude=slice(-125, -95, 1),
                latitude=slice(50, 23 , 1))

usne_ds = ds.sel(longitude=slice(-81, -65, 1),
                latitude=slice(48, 37 , 1))

usse_ds = ds.sel(longitude=slice(-95, -74, 1),
                latitude=slice(37, 23 , 1))

ussw_ds = ds.sel(longitude=slice(-125, -100, 1),
                latitude=slice(43, 28 , 1))

usnw_ds = ds.sel(longitude=slice(-125, -100, 1),
                latitude=slice(50, 39 , 1))

usc_ds = ds.sel(longitude=slice(-115, -84, 1),
                latitude=slice(50, 25 , 1))

usma_ds = ds.sel(longitude=slice(-84, -73, 1),
                latitude=slice(41, 36 , 1))

usmw_ds = ds.sel(longitude=slice(-98, -79, 1),
                latitude=slice(50, 35 , 1))

usnp_ds = ds.sel(longitude=slice(-110, -94, 1),
                latitude=slice(50, 39 , 1))

ussp_ds = ds.sel(longitude=slice(-110, -94, 1),
                latitude=slice(41, 25 , 1))

usnr_ds = ds.sel(longitude=slice(-118, -103, 1),
                latitude=slice(50, 40 , 1))

ussr_ds = ds.sel(longitude=slice(-118, -103, 1),
                latitude=slice(43, 31 , 1))

ussi_ds = ds.sel(longitude=slice(-124, -114, 1),
                latitude=slice(40, 32 , 1))

usak_ds = ds.sel(longitude=slice(-180, -125, 1),
                latitude=slice(75, 50 , 1))

ushi_ds = ds.sel(longitude=slice(-161, -154, 1),
                latitude=slice(23, 18 , 1))


### IMAGE PATHS ###

target_folder_global = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/Global/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_na = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/North America/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_conus = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/CONUS/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_eu = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/Europe/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_sa = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/South America/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_af = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/Africa/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_me = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/Middle East/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_as = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/Asia/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_ausnz = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/Australia New Zealand/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_use = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - East/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usw = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - West/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usne = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Northeast/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usse = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Southeast/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_ussw = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Southwest/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usnw = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Northwest/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usc = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Central/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usma = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Mid Atlantic/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usmw = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Midwest/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usnp = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Northern Plains/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_ussp = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Southern Plains/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usnr = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Northern Rockies/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_ussr = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Southern Rockies/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_ussi = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Sierra/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_usak = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Alaska/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")
target_folder_ushi = os.path.join(repo_root, f"Graphics/Maps/GFS/Temperature & Wind/850/US - Hawaii/{runtime.strftime('%m %d %Y')}/{runtime.strftime('%H')}")

# Extract the current time in UTC
now = datetime.now(UTC)

# Create our graphics directories
os.makedirs(target_folder_global, exist_ok=True)
os.makedirs(target_folder_na, exist_ok=True)
os.makedirs(target_folder_conus, exist_ok=True)
os.makedirs(target_folder_eu, exist_ok=True)
os.makedirs(target_folder_sa, exist_ok=True)
os.makedirs(target_folder_af, exist_ok=True)
os.makedirs(target_folder_me, exist_ok=True)
os.makedirs(target_folder_as, exist_ok=True)
os.makedirs(target_folder_ausnz, exist_ok=True)
os.makedirs(target_folder_use, exist_ok=True)
os.makedirs(target_folder_usw, exist_ok=True)
os.makedirs(target_folder_usne, exist_ok=True)
os.makedirs(target_folder_usse, exist_ok=True)
os.makedirs(target_folder_ussw, exist_ok=True)
os.makedirs(target_folder_usnw, exist_ok=True)
os.makedirs(target_folder_usc, exist_ok=True)
os.makedirs(target_folder_usma, exist_ok=True)
os.makedirs(target_folder_usmw, exist_ok=True)
os.makedirs(target_folder_usnp, exist_ok=True)
os.makedirs(target_folder_ussp, exist_ok=True)
os.makedirs(target_folder_usnr, exist_ok=True)
os.makedirs(target_folder_ussr, exist_ok=True)
os.makedirs(target_folder_ussi, exist_ok=True)
os.makedirs(target_folder_usak, exist_ok=True)
os.makedirs(target_folder_ushi, exist_ok=True)

#### GLOBAL ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_global}"):
        os.remove(f"{target_folder_global}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-180, 180, -90, 90], ccrs.PlateCarree())
    
    # Add our features to the map 
    # Add our coastlines
    ax.add_feature(cfeature.COASTLINE.with_scale('50m'), 
                   linewidth=0.75, 
                   zorder=3)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(ds['longitude'], 
                   ds['latitude'], 
                   mpcalc.smooth_gaussian(ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(ds['longitude'], 
                   ds['latitude'], 
                   ds['temperature'][i, :, :], 
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.4, 
                 pad=0.01,
                 ticks=np.arange(-30, 40, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(ds['longitude'][::global_decimate], 
                                      ds['latitude'][::global_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = ds['u_wind_component'][i, ::global_decimate, ::global_decimate].to_numpy().flatten()
    v = ds['v_wind_component'][i, ::global_decimate, ::global_decimate].to_numpy().flatten()
    
    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_global}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature Global Saved To: f:{target_folder_global}")

#### NORTH AMERICA ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_na}"):
        os.remove(f"{target_folder_na}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-180, -40, 20, 85], ccrs.PlateCarree())
    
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
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=1,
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
    
    # 850 mb Temperature Contours
    c = ax.contour(na_ds['longitude'], 
                   na_ds['latitude'], 
                   mpcalc.smooth_gaussian(na_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(na_ds['longitude'], 
                   na_ds['latitude'], 
                   na_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.4, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(na_ds['longitude'][::na_decimate], 
                                      na_ds['latitude'][::na_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = na_ds['u_wind_component'][i, ::na_decimate, ::na_decimate].to_numpy().flatten()
    v = na_ds['v_wind_component'][i, ::na_decimate, ::na_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_na}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature North America Saved To: f:{target_folder_na}")

#### CONUS ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_conus}"):
        os.remove(f"{target_folder_conus}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-130, -65, 20, 50], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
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
    
    # 850 mb Temperature Contours
    c = ax.contour(conus_ds['longitude'], 
                   conus_ds['latitude'], 
                   mpcalc.smooth_gaussian(conus_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(conus_ds['longitude'], 
                   conus_ds['latitude'], 
                   conus_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.4, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(conus_ds['longitude'][::conus_decimate], 
                                      conus_ds['latitude'][::conus_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = conus_ds['u_wind_component'][i, ::conus_decimate, ::conus_decimate].to_numpy().flatten()
    v = conus_ds['v_wind_component'][i, ::conus_decimate, ::conus_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_conus}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature CONUS Saved To: f:{target_folder_conus}")

#### EUROPE ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_eu}"):
        os.remove(f"{target_folder_eu}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-20, 50, 30, 75], ccrs.PlateCarree())
    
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
        linewidth=1,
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
    
    # 850 mb Temperature Contours
    c = ax.contour(eu_ds['longitude'], 
                   eu_ds['latitude'], 
                   mpcalc.smooth_gaussian(eu_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(eu_ds['longitude'], 
                   eu_ds['latitude'], 
                   eu_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.55, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(eu_ds['longitude'][::eu_decimate], 
                                      eu_ds['latitude'][::eu_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = eu_ds['u_wind_component'][i, ::eu_decimate, ::eu_decimate].to_numpy().flatten()
    v = eu_ds['v_wind_component'][i, ::eu_decimate, ::eu_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=6, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_eu}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature Europe Saved To: f:{target_folder_eu}")

#### SOUTH AMERICA ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_sa}"):
        os.remove(f"{target_folder_sa}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-88, -30, -67, 15], ccrs.PlateCarree())
    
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
        linewidth=1,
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
    
    # 850 mb Temperature Contours
    c = ax.contour(sa_ds['longitude'], 
                   sa_ds['latitude'], 
                   mpcalc.smooth_gaussian(sa_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(sa_ds['longitude'], 
                   sa_ds['latitude'], 
                   sa_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=1, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(sa_ds['longitude'][::sa_decimate], 
                                      sa_ds['latitude'][::sa_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = sa_ds['u_wind_component'][i, ::sa_decimate, ::sa_decimate].to_numpy().flatten()
    v = sa_ds['v_wind_component'][i, ::sa_decimate, ::sa_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_sa}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature South America Saved To: f:{target_folder_sa}")

#### AFRICA ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_af}"):
        os.remove(f"{target_folder_af}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-20, 57, -37, 40], ccrs.PlateCarree())
    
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
        linewidth=1,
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
    
    # 850 mb Temperature Contours
    c = ax.contour(af_ds['longitude'], 
                   af_ds['latitude'], 
                   mpcalc.smooth_gaussian(af_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(af_ds['longitude'], 
                   af_ds['latitude'], 
                   af_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.875, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(af_ds['longitude'][::af_decimate], 
                                      af_ds['latitude'][::af_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = af_ds['u_wind_component'][i, ::af_decimate, ::af_decimate].to_numpy().flatten()
    v = af_ds['v_wind_component'][i, ::af_decimate, ::af_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_af}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature Africa Saved To: f:{target_folder_af}")

#### MIDDLE EAST ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_me}"):
        os.remove(f"{target_folder_me}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([25, 80, 10, 45], ccrs.PlateCarree())
    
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
        linewidth=1,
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
    
    # 850 mb Temperature Contours
    c = ax.contour(me_ds['longitude'], 
                   me_ds['latitude'], 
                   mpcalc.smooth_gaussian(me_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(me_ds['longitude'], 
                   me_ds['latitude'], 
                   me_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.55, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(me_ds['longitude'][::me_decimate], 
                                      me_ds['latitude'][::me_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = me_ds['u_wind_component'][i, ::me_decimate, ::me_decimate].to_numpy().flatten()
    v = me_ds['v_wind_component'][i, ::me_decimate, ::me_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=6, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_me}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature Middle East Saved To: f:{target_folder_me}")

#### ASIA ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_as}"):
        os.remove(f"{target_folder_as}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([53, 180, -10, 85], ccrs.PlateCarree())
    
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
        linewidth=1,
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
    
    # 850 mb Temperature Contours
    c = ax.contour(as_ds['longitude'], 
                   as_ds['latitude'], 
                   mpcalc.smooth_gaussian(as_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(as_ds['longitude'], 
                   as_ds['latitude'], 
                   as_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.6, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(as_ds['longitude'][::as_decimate], 
                                      as_ds['latitude'][::as_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = as_ds['u_wind_component'][i, ::as_decimate, ::as_decimate].to_numpy().flatten()
    v = as_ds['v_wind_component'][i, ::as_decimate, ::as_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_as}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature Asia Saved To: f:{target_folder_as}")

#### AUSTRALIA NEW ZEALAND ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_ausnz}"):
        os.remove(f"{target_folder_ausnz}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([110, 180, -50, -10], ccrs.PlateCarree())
    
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
        linewidth=1,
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
    
    # 850 mb Temperature Contours
    c = ax.contour(ausnz_ds['longitude'], 
                   ausnz_ds['latitude'], 
                   mpcalc.smooth_gaussian(ausnz_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(ausnz_ds['longitude'], 
                   ausnz_ds['latitude'], 
                   ausnz_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.45, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(ausnz_ds['longitude'][::ausnz_decimate], 
                                      ausnz_ds['latitude'][::ausnz_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = ausnz_ds['u_wind_component'][i, ::ausnz_decimate, ::ausnz_decimate].to_numpy().flatten()
    v = ausnz_ds['v_wind_component'][i, ::ausnz_decimate, ::ausnz_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_ausnz}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature Australia New Zealand Saved To: f:{target_folder_ausnz}")

####################################
###### REGIONAL U.S. GRAPHICS ######
####################################

### RETRIEVE AND EXTRACT U.S. COUNTY SHAPEFILE GEOMETRIES ###

client.get_shapefiles(f"https://raw.githubusercontent.com/edrewitz/shapeography/refs/heads/main/Geographic%20Boundaries/US_Counties.zip",
                     f"Shapefiles/US Counties",
                     f"US_Counties.zip")

unzip.extract_files(f"Shapefiles/US Counties")

counties = geometry.cartopy_shapefeature(f"Shapefiles/US Counties/US_Counties/c_03mr26.shp")

#### U.S. EAST ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_use}"):
        os.remove(f"{target_folder_use}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-107, -65, 23, 50], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(use_ds['longitude'], 
                   use_ds['latitude'], 
                   mpcalc.smooth_gaussian(use_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(use_ds['longitude'], 
                   use_ds['latitude'], 
                   use_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.55, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(use_ds['longitude'][::use_decimate], 
                                      use_ds['latitude'][::use_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = use_ds['u_wind_component'][i, ::use_decimate, ::use_decimate].to_numpy().flatten()
    v = use_ds['v_wind_component'][i, ::use_decimate, ::use_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_use}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. East Saved To: f:{target_folder_use}")

#### U.S. WEST ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usw}"):
        os.remove(f"{target_folder_usw}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-125, -95, 23, 50], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usw_ds['longitude'], 
                   usw_ds['latitude'], 
                   mpcalc.smooth_gaussian(usw_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usw_ds['longitude'], 
                   usw_ds['latitude'], 
                   usw_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.775, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usw_ds['longitude'][::usw_decimate], 
                                      usw_ds['latitude'][::usw_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usw_ds['u_wind_component'][i, ::usw_decimate, ::usw_decimate].to_numpy().flatten()
    v = usw_ds['v_wind_component'][i, ::usw_decimate, ::usw_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usw}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. West Saved To: f:{target_folder_usw}")

#### U.S. NORTHEAST ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usne}"):
        os.remove(f"{target_folder_usne}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-80.6, -65, 37, 48], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usne_ds['longitude'], 
                   usne_ds['latitude'], 
                   mpcalc.smooth_gaussian(usne_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usne_ds['longitude'], 
                   usne_ds['latitude'], 
                   usne_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.6, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usne_ds['longitude'][::usne_decimate], 
                                      usne_ds['latitude'][::usne_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usne_ds['u_wind_component'][i, ::usne_decimate, ::usne_decimate].to_numpy().flatten()
    v = usne_ds['v_wind_component'][i, ::usne_decimate, ::usne_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usne}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Northeast Saved To: f:{target_folder_usne}")

#### U.S. SOUTHEAST ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usse}"):
        os.remove(f"{target_folder_usse}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-94.35, -74.75, 23, 36.75], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usse_ds['longitude'], 
                   usse_ds['latitude'], 
                   mpcalc.smooth_gaussian(usse_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usse_ds['longitude'], 
                   usse_ds['latitude'], 
                   usse_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.6, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usse_ds['longitude'][::usse_decimate], 
                                      usse_ds['latitude'][::usse_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usse_ds['u_wind_component'][i, ::usse_decimate, ::usse_decimate].to_numpy().flatten()
    v = usse_ds['v_wind_component'][i, ::usse_decimate, ::usse_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usse}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Southeast Saved To: f:{target_folder_usse}")

#### U.S. SOUTHWEST ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_ussw}"):
        os.remove(f"{target_folder_ussw}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-125, -100, 28.75, 42.25], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(ussw_ds['longitude'], 
                   ussw_ds['latitude'], 
                   mpcalc.smooth_gaussian(ussw_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(ussw_ds['longitude'], 
                   ussw_ds['latitude'], 
                   ussw_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.45, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(ussw_ds['longitude'][::ussw_decimate], 
                                      ussw_ds['latitude'][::ussw_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = ussw_ds['u_wind_component'][i, ::ussw_decimate, ::ussw_decimate].to_numpy().flatten()
    v = ussw_ds['v_wind_component'][i, ::ussw_decimate, ::ussw_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_ussw}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Southwest Saved To: f:{target_folder_ussw}")

#### U.S. NORTHWEST ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usnw}"):
        os.remove(f"{target_folder_usnw}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-125, -100, 39, 50], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=1,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usnw_ds['longitude'], 
                   usnw_ds['latitude'], 
                   mpcalc.smooth_gaussian(usnw_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usnw_ds['longitude'], 
                   usnw_ds['latitude'], 
                   usnw_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.375, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usnw_ds['longitude'][::usnw_decimate], 
                                      usnw_ds['latitude'][::usnw_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usnw_ds['u_wind_component'][i, ::usnw_decimate, ::usnw_decimate].to_numpy().flatten()
    v = usnw_ds['v_wind_component'][i, ::usnw_decimate, ::usnw_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usnw}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Northwest Saved To: f:{target_folder_usnw}")

#### U.S. CENTRAL ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usc}"):
        os.remove(f"{target_folder_usc}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-115, -84.7, 25, 50], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usc_ds['longitude'], 
                   usc_ds['latitude'], 
                   mpcalc.smooth_gaussian(usc_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usc_ds['longitude'], 
                   usc_ds['latitude'], 
                   usc_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.7, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usc_ds['longitude'][::usc_decimate], 
                                      usc_ds['latitude'][::usc_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usc_ds['u_wind_component'][i, ::usc_decimate, ::usc_decimate].to_numpy().flatten()
    v = usc_ds['v_wind_component'][i, ::usc_decimate, ::usc_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usc}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Central Saved To: f:{target_folder_usc}")

#### U.S. MID-ATLANTIC ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usma}"):
        os.remove(f"{target_folder_usma}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-84, -73.75, 36.25, 40.5], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usma_ds['longitude'], 
                   usma_ds['latitude'], 
                   mpcalc.smooth_gaussian(usma_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usma_ds['longitude'], 
                   usma_ds['latitude'], 
                   usma_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.375, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usma_ds['longitude'][::usma_decimate], 
                                      usma_ds['latitude'][::usma_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usma_ds['u_wind_component'][i, ::usma_decimate, ::usma_decimate].to_numpy().flatten()
    v = usma_ds['v_wind_component'][i, ::usma_decimate, ::usma_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usma}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Mid-Atlantic Saved To: f:{target_folder_usma}")

#### U.S. MID-WEST ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usmw}"):
        os.remove(f"{target_folder_usmw}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-98, -79.75, 35.5, 50], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usmw_ds['longitude'], 
                   usmw_ds['latitude'], 
                   mpcalc.smooth_gaussian(usmw_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usmw_ds['longitude'], 
                   usmw_ds['latitude'], 
                   usmw_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.65, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usmw_ds['longitude'][::usmw_decimate], 
                                      usmw_ds['latitude'][::usmw_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usmw_ds['u_wind_component'][i, ::usmw_decimate, ::usmw_decimate].to_numpy().flatten()
    v = usmw_ds['v_wind_component'][i, ::usmw_decimate, ::usmw_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usmw}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Mid-West Saved To: f:{target_folder_usmw}")

#### U.S. NORTHERN PLAINS ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usnp}"):
        os.remove(f"{target_folder_usnp}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-110, -94, 39.75, 50], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usnp_ds['longitude'], 
                   usnp_ds['latitude'], 
                   mpcalc.smooth_gaussian(usnp_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usnp_ds['longitude'], 
                   usnp_ds['latitude'], 
                   usnp_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.55, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usnp_ds['longitude'][::usnp_decimate], 
                                      usnp_ds['latitude'][::usnp_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usnp_ds['u_wind_component'][i, ::usnp_decimate, ::usnp_decimate].to_numpy().flatten()
    v = usnp_ds['v_wind_component'][i, ::usnp_decimate, ::usnp_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usnp}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Northern Plains Saved To: f:{target_folder_usnp}")

#### U.S. SOUTHERN PLAINS ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_ussp}"):
        os.remove(f"{target_folder_ussp}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-110, -94, 25.25, 40.25], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(ussp_ds['longitude'], 
                   ussp_ds['latitude'], 
                   mpcalc.smooth_gaussian(ussp_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(ussp_ds['longitude'], 
                   ussp_ds['latitude'], 
                   ussp_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.75, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(ussp_ds['longitude'][::ussp_decimate], 
                                      ussp_ds['latitude'][::ussp_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = ussp_ds['u_wind_component'][i, ::ussp_decimate, ::ussp_decimate].to_numpy().flatten()
    v = ussp_ds['v_wind_component'][i, ::ussp_decimate, ::ussp_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_ussp}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Southern Plains Saved To: f:{target_folder_ussp}")

#### U.S. NORTHERN ROCKIES ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usnr}"):
        os.remove(f"{target_folder_usnr}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-117.25, -103.8, 40.5, 50], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(usnr_ds['longitude'], 
                   usnr_ds['latitude'], 
                   mpcalc.smooth_gaussian(usnr_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usnr_ds['longitude'], 
                   usnr_ds['latitude'], 
                   usnr_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.55, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usnr_ds['longitude'][::usnr_decimate], 
                                      usnr_ds['latitude'][::usnr_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usnr_ds['u_wind_component'][i, ::usnr_decimate, ::usnr_decimate].to_numpy().flatten()
    v = usnr_ds['v_wind_component'][i, ::usnr_decimate, ::usnr_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usnr}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Northern Rockies Saved To: f:{target_folder_usnr}")

#### U.S. SOUTHERN ROCKIES ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_ussr}"):
        os.remove(f"{target_folder_ussr}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-117.25, -103.8, 31, 42.25], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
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
    
    # 850 mb Temperature Contours
    c = ax.contour(ussr_ds['longitude'], 
                   ussr_ds['latitude'], 
                   mpcalc.smooth_gaussian(ussr_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(ussr_ds['longitude'], 
                   ussr_ds['latitude'], 
                   ussr_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.7, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(ussr_ds['longitude'][::ussr_decimate], 
                                      ussr_ds['latitude'][::ussr_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = ussr_ds['u_wind_component'][i, ::ussr_decimate, ::ussr_decimate].to_numpy().flatten()
    v = ussr_ds['v_wind_component'][i, ::ussr_decimate, ::ussr_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_ussr}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Southern Rockies Saved To: f:{target_folder_ussr}")

#### U.S. SIERRA ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_ussi}"):
        os.remove(f"{target_folder_ussi}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-124, -114, 32.25, 40], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
    # Add the oceans, land, states, lakes 
    ax.add_feature(cfeature.OCEAN, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAKES, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAND, 
                   color='navajowhite', 
                   zorder=1)
    
    # 850 mb Temperature Contours
    c = ax.contour(ussi_ds['longitude'], 
                   ussi_ds['latitude'], 
                   mpcalc.smooth_gaussian(ussi_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(ussi_ds['longitude'], 
                   ussi_ds['latitude'], 
                   ussi_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.675, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(ussi_ds['longitude'][::ussi_decimate], 
                                      ussi_ds['latitude'][::ussi_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = ussi_ds['u_wind_component'][i, ::ussi_decimate, ::ussi_decimate].to_numpy().flatten()
    v = ussi_ds['v_wind_component'][i, ::ussi_decimate, ::ussi_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_ussi}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Sierra Saved To: f:{target_folder_ussi}")

#### U.S. ALASKA ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_usak}"):
        os.remove(f"{target_folder_usak}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-180, -125, 50, 75], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
    # Add the oceans, land, states, lakes 
    ax.add_feature(cfeature.OCEAN, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAKES, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAND, 
                   color='navajowhite', 
                   zorder=1)
    
    # 850 mb Temperature Contours
    c = ax.contour(usak_ds['longitude'], 
                   usak_ds['latitude'], 
                   mpcalc.smooth_gaussian(usak_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(usak_ds['longitude'], 
                   usak_ds['latitude'], 
                   usak_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.4, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(usak_ds['longitude'][::usak_decimate], 
                                      usak_ds['latitude'][::usak_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = usak_ds['u_wind_component'][i, ::usak_decimate, ::usak_decimate].to_numpy().flatten()
    v = usak_ds['v_wind_component'][i, ::usak_decimate, ::usak_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_usak}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Alaska Saved To: f:{target_folder_usak}")

#### U.S. HAWAII ####
# Clears out old image files if they exist
try:
    for file in os.listdir(f"{target_folder_ushi}"):
        os.remove(f"{target_folder_ushi}/{file}")
except Exception as e:
    pass

# Create our figure
for i in range(0, len(ds['step']), 1):
    fig = plt.figure(figsize=(12,12))
    
    # Create our subplot with a PlateCarree (lat/lon) projection
    ax = fig.add_subplot(1,1,1, projection=ccrs.PlateCarree())
    
    # Set our boundaries in a latlon format of [western_bound, eastern_bound, southern_bound, northern_bound] followed by our PlateCarree projection
    ax.set_extent([-160.75, -154, 18.5, 22.75], ccrs.PlateCarree())
    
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
        linewidth=1,
        zorder=10
    )
    
    ax.add_feature(
        cfeature.STATES.with_scale('50m'),
        edgecolor='black',
        facecolor='none',
        linewidth=0.75,
        zorder=10
    )
    
    # Add Counties
    ax.add_geometries(counties.geometries(), 
                      crs=ccrs.PlateCarree(), 
                      facecolor='none', 
                      edgecolor='black', 
                      linewidth=0.25, 
                      zorder=10)
    
    # Add the oceans, land, states, lakes 
    ax.add_feature(cfeature.OCEAN, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAKES, 
                   color='lightcyan', 
                   zorder=1)
    
    ax.add_feature(cfeature.LAND, 
                   color='navajowhite', 
                   zorder=1)
    
    # 850 mb Temperature Contours
    c = ax.contour(ushi_ds['longitude'], 
                   ushi_ds['latitude'], 
                   mpcalc.smooth_gaussian(ushi_ds['temperature'][i, :, :], 8),
                   levels=np.arange(-30, 40, 10), 
                   transform=ccrs.PlateCarree(), 
                   colors='black', 
                   linewidths=0.75)
    
    # Contour labels
    ax.clabel(c, fontsize=6, inline=True)
    
    # 850 mb Temperature Filled Contours
    cs = ax.contourf(ushi_ds['longitude'], 
                   ushi_ds['latitude'], 
                   ushi_ds['temperature'][i, :, :], 
                   levels=np.arange(-20, 21, 1), 
                   transform=ccrs.PlateCarree(),
                   alpha=0.5,
                   cmap=cmap,
                   extend='both')
    
    # Create our colorbar for our filled contours
    fig.colorbar(cs, 
                 shrink=0.55, 
                 pad=0.01,
                 ticks=np.arange(-20, 30, 10))
    
    # Creates a 2-D grid for the coordinates of our wind barb
    plot_lon, plot_lat = np.meshgrid(ushi_ds['longitude'][::ushi_decimate], 
                                      ushi_ds['latitude'][::ushi_decimate])

    # Defines how our wind barbs will be plotted
    barbs = mpplots.StationPlot(ax, plot_lon.flatten(), plot_lat.flatten(),
                                    transform=ccrs.PlateCarree(), 
                                    clip_on=True)

    # Finds the values of u and v at the points our wind barbs will be plotted
    u = ushi_ds['u_wind_component'][i, ::ushi_decimate, ::ushi_decimate].to_numpy().flatten()
    v = ushi_ds['v_wind_component'][i, ::ushi_decimate, ::ushi_decimate].to_numpy().flatten()

    # ASPECT RATIO FOR WIND BARBS
    bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    aspect = bbox.width / bbox.height
    barb_lw = 0.8 / (aspect ** 0.5)

    # Plots our wind barbs
    barbs.plot_barb(u, 
                  v,
                  color='black',
                  length=4.5,
                  linewidth=barb_lw)
    

    # Plot title
    plt.title(f"GFS 0.25x0.25 DEGREE 850 MB TEMPERATURE [°C] & WIND [KT]", 
                   fontsize=8, 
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
                    fontsize=7, 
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
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f00{int(times[i])}.png"
    elif int(times[i]) >= 10 and int(times[i]) < 100:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f0{int(times[i])}.png"
    else:
        filename = f"gfs_temp_wind_850_{valid_time.strftime('%m%d%Y%H')}_f{int(times[i])}.png"
    
    # Saves our frame to our graphics directory
    fig.savefig(f"{target_folder_ushi}/{filename}", bbox_inches='tight')
    
    fig.clf()
    plt.close('all')
    gc.collect()
        
print(f"GFS 0.25x0.25 Degree 850 MB Temperature U.S. Hawaii Saved To: f:{target_folder_ushi}")

### DELETES MODEL RUNS THAT ARE OVER 12 HOURS OLD ###

cutoff = runtime - timedelta(hours=12)

base_paths = [Path(f"Graphics/Maps/GFS/Temperature & Wind/850/Global/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/North America/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/CONUS/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/Europe/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/South America/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/Africa/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/Middle East/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/Asia/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/Australia New Zealand/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - East/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - West/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Northeast/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Southeast/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Southwest/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Northwest/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Central/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Mid Atlantic/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Midwest/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Northern Plains/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Southern Plains/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Northern Rockies/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Southern Rockies/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Sierra/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Alaska/"),
              Path(f"Graphics/Maps/GFS/Temperature & Wind/850/US - Hawaii/")]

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