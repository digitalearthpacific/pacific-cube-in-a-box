from ows_config.common.ows_reslim_cfg import reslim_wms_min_zoom_15


def _fc_legend(cover_label):
    return {
        "begin": 0,
        "end": 100,
        "ticks_every": 25,
        "title": f"Percentage of pixel covered by {cover_label}",
        "rcParams": {"font.size": 9},
    }


def _fc_percentile_style(name, title, abstract, band, color_ramp, legend):
    return {
        "name": name,
        "title": title,
        "abstract": abstract,
        "index_function": {
            "function": "datacube_ows.band_utils.single_band",
            "mapped_bands": True,
            "kwargs": {"band": band},
        },
        "include_in_feature_info": False,
        "needed_bands": [band],
        "color_ramp": color_ramp,
        "legend": legend,
    }


legend_idx_0_100_pixel_fc_25ticks = _fc_legend("green vegetation")
legend_idx_0_100_pixel_fc_ngv_25ticks = _fc_legend("non-green vegetation")
legend_idx_0_100_pixel_fc_bs_25ticks = _fc_legend("bare soil")

RAMP_GREEN_VEG = [
    {"value": 0, "color": "#ffffcc"},
    {"value": 25, "color": "#c2e699"},
    {"value": 50, "color": "#78c679"},
    {"value": 75, "color": "#31a354"},
    {"value": 100, "color": "#006837"},
]

RAMP_NON_GREEN_VEG = [
    {"value": 0, "color": "#ffffd4"},
    {"value": 25, "color": "#fed98e"},
    {"value": 50, "color": "#fe9929"},
    {"value": 75, "color": "#d95f0e"},
    {"value": 100, "color": "#993404"},
]

RAMP_BARE_SOIL = [
    {"value": 0, "color": "#feebe2"},
    {"value": 25, "color": "#fbb4b9"},
    {"value": 50, "color": "#f768a1"},
    {"value": 75, "color": "#c51b8a"},
    {"value": 100, "color": "#7a0177"},
]

bands_fc_percentile = {
    "pv_pc_10": [],
    "pv_pc_50": [],
    "pv_pc_90": [],
    "npv_pc_10": [],
    "npv_pc_50": [],
    "npv_pc_90": [],
    "bs_pc_10": [],
    "bs_pc_50": [],
    "bs_pc_90": [],
    "count_valid": [],
}

green_veg_10 = _fc_percentile_style(
    "green_veg_10",
    "Lowest Green Veg. Cover (10th Percentile)",
    "10th Percentile of Green Vegetation",
    "pv_pc_10",
    RAMP_GREEN_VEG,
    legend_idx_0_100_pixel_fc_25ticks,
)
green_veg_50 = _fc_percentile_style(
    "green_veg_50",
    "Median Green Veg. Cover",
    "50th Percentile of Green Vegetation",
    "pv_pc_50",
    RAMP_GREEN_VEG,
    legend_idx_0_100_pixel_fc_25ticks,
)
green_veg_90 = _fc_percentile_style(
    "green_veg_90",
    "Highest Green Veg. Cover (90th Percentile)",
    "90th Percentile of Green Vegetation",
    "pv_pc_90",
    RAMP_GREEN_VEG,
    legend_idx_0_100_pixel_fc_25ticks,
)

non_green_veg_10 = _fc_percentile_style(
    "non_green_veg_10",
    "Lowest Non-green Veg. Cover (10th Percentile)",
    "10th Percentile of Non Green Vegetation",
    "npv_pc_10",
    RAMP_NON_GREEN_VEG,
    legend_idx_0_100_pixel_fc_ngv_25ticks,
)
non_green_veg_50 = _fc_percentile_style(
    "non_green_veg_50",
    "Median Non-green Veg. Cover",
    "50th Percentile of Non Green Vegetation",
    "npv_pc_50",
    RAMP_NON_GREEN_VEG,
    legend_idx_0_100_pixel_fc_ngv_25ticks,
)
non_green_veg_90 = _fc_percentile_style(
    "non_green_veg_90",
    "Highest Non-green Veg. Cover (90th Percentile)",
    "90th Percentile of Non Green Vegetation",
    "npv_pc_90",
    RAMP_NON_GREEN_VEG,
    legend_idx_0_100_pixel_fc_ngv_25ticks,
)

bare_ground_10 = _fc_percentile_style(
    "bare_ground_10",
    "Lowest Bare Soil Cover (10th Percentile)",
    "10th Percentile of Bare Soil",
    "bs_pc_10",
    RAMP_BARE_SOIL,
    legend_idx_0_100_pixel_fc_bs_25ticks,
)
bare_ground_50 = _fc_percentile_style(
    "bare_ground_50",
    "Median Bare Soil Cover",
    "50th Percentile of Bare Soil",
    "bs_pc_50",
    RAMP_BARE_SOIL,
    legend_idx_0_100_pixel_fc_bs_25ticks,
)
bare_ground_90 = _fc_percentile_style(
    "bare_ground_90",
    "Highest Bare Soil Cover (90th Percentile)",
    "90th Percentile of Bare Soil",
    "bs_pc_90",
    RAMP_BARE_SOIL,
    legend_idx_0_100_pixel_fc_bs_25ticks,
)

fc_rgb = {
    "name": "fc_rgb",
    "title": "Median Fractional Cover",
    "abstract": "Fractional cover medians - red is bare soil, green is green vegetation and blue is non-green vegetation",
    "components": {
        "red": {"bs_pc_50": 1.0},
        "green": {"pv_pc_50": 1.0},
        "blue": {"npv_pc_50": 1.0},
    },
    "scale_range": [0.0, 100.0],
    "legend": {
        "show_legend": True,
        "url": {
            "en": "https://deafrica-services.s3.af-south-1.amazonaws.com/fc_ls/fc_legend.png",
        },
    },
}

fc_percentiles_styles = [
    fc_rgb,
    green_veg_10,
    green_veg_50,
    green_veg_90,
    non_green_veg_10,
    non_green_veg_50,
    non_green_veg_90,
    bare_ground_10,
    bare_ground_50,
    bare_ground_90,
]

layer = {
    "title": "Fractional Cover annual summary",
    "name": "dep_ls_fc_summary_annual",
    "abstract": """
Fractional cover provides information about the proportions of green vegetation, non-green vegetation (including deciduous trees during autumn, dry grass, etc.), and bare soil for every 30 m x 30 m ground footprint. Fractional cover provides insight into how areas of dry vegetation and/or bare soil and green vegetation are changing over time. The percentile summaries are designed to make it easier to analyse and interpret fractional cover. Percentiles provide an indicator of where an observation sits, relative to the rest of the observations for the pixel. For example, the 90th percentile is the value below which 90% of the observations fall.

Each annual summary contains the 10th, 50th, and 90th percentiles estimated independently for the green vegetation, non-green vegetation, and bare fractions observed in a calendar year. It provides robust estimates of the lowest, median, and highest proportion values observed for each cover type, which can be used to characterise the land cover. The annual summaries are available from 1984 to the most recent full calendar year.

The fractional cover algorithm was developed by the Joint Remote Sensing Research Program. Before the percentile calculation, areas of water and cloud cover, as mapped in the Water Observations from Space (WOfS) Feature Layer, are excluded.
""",
    "product_name": "dep_ls_fc_summary_annual",
    "time_resolution": "summary",
    "bands": bands_fc_percentile,
    "resource_limits": reslim_wms_min_zoom_15,
    "native_crs": "EPSG:3832",
    "native_resolution": [30, -30],
    "image_processing": {
        "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
        "always_fetch_bands": [],
        "manual_merge": False,
    },
    "styling": {
        "default_style": "fc_rgb",
        "styles": fc_percentiles_styles,
    },
}
