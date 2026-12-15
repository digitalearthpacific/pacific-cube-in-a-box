from ows_config.common.ows_legend_cfg import legend_idx_0_1_5ticks

ls_range = [1000.0, 4000.0]
s2_range = [0.0, 3000.0]
lsc2_range = [7272.0, 18181.0]

RAMP_NDVI = [
    {"value": -0.0, "color": "#8F3F20", "alpha": 0.0},
    {"value": 0.0, "color": "#8F3F20", "alpha": 1.0},
    {"value": 0.1, "color": "#A35F18"},
    {"value": 0.2, "color": "#B88512"},
    {"value": 0.3, "color": "#CEAC0E"},
    {"value": 0.4, "color": "#E5D609"},
    {"value": 0.5, "color": "#FFFF0C"},
    {"value": 0.6, "color": "#C3DE09"},
    {"value": 0.7, "color": "#88B808"},
    {"value": 0.8, "color": "#529400"},
    {"value": 0.9, "color": "#237100"},
    {"value": 1.0, "color": "#114D04"},
]

RAMP_WATER_0_05 = [
    {"value": -0.1, "color": "#f7fbff", "alpha": 0.0},
    {"value": 0.0, "color": "#d8e7f5"},
    {"value": 0.1, "color": "#b0d2e8"},
    {"value": 0.2, "color": "#73b3d8"},
    {"value": 0.3, "color": "#3e8ec4"},
    {"value": 0.4, "color": "#1563aa"},
    {"value": 0.5, "color": "#08306b"},
]

RAMP_MNDWI_0_1 = [
    {"value": -0.1, "color": "#f7fbff", "alpha": 0.0},
    {"value": 0.0, "color": "#d8e7f5"},
    {"value": 0.2, "color": "#b0d2e8"},
    {"value": 0.4, "color": "#73b3d8"},
    {"value": 0.6, "color": "#3e8ec4"},
    {"value": 0.8, "color": "#1563aa"},
    {"value": 1.0, "color": "#08306b"},
]

LEGEND_WATER_0_05 = {
    "begin": "0.0",
    "end": "0.5",
    "decimal_places": 1,
    "ticks": ["0.0", "0.2", "0.4", "0.5"],
    "tick_labels": {
        "0.0": {"prefix": "<"},
        "0.2": {"label": "0.2"},
        "0.4": {"label": "0.4"},
        "0.5": {"prefix": ">"},
    },
}

MULTI_DATE_DELTA_BASE = {
    "allowed_count_range": [2, 2],
    "animate": False,
    "preserve_user_date_order": True,
    "aggregator_function": {"function": "datacube_ows.band_utils.multi_date_delta"},
    "mpl_ramp": "RdYlBu",
    "range": [-1.0, 1.0],
    "legend": {"begin": "-1.0", "end": "1.0", "ticks": ["-1.0", "0.0", "1.0"]},
}


def _grayscale_style(name, title, abstract, band, scale_range):
    return {
        "name": name,
        "title": title,
        "abstract": abstract,
        "components": {"red": {band: 1.0}, "green": {band: 1.0}, "blue": {band: 1.0}},
        "scale_range": scale_range,
    }


def _mad_style(name, title, band, function, scale_from, label_suffix, scale=None):
    kwargs = {"band": band, "scale_from": scale_from, "scale_to": [0.0, 4.0]}
    if scale is not None:
        kwargs["scale"] = scale
    return {
        "name": name,
        "title": title,
        "abstract": "Good for cropland and forest",
        "index_function": {
            "function": function,
            "mapped_bands": True,
            "kwargs": kwargs,
        },
        "needed_bands": [band],
        "mpl_ramp": "coolwarm",
        "range": [0.0, 4.0],
        "legend": {
            "start": "0.0",
            "end": "4.0",
            "ticks": ["0.0", "4.0"],
            "tick_labels": {
                "0.0": {"label": f"Low\n{label_suffix}"},
                "4.0": {"label": f"High\n{label_suffix}"},
            },
        },
    }


def _rgb_style(name, title, abstract, components, scale_range, multi_date=None):
    style = {
        "name": name,
        "title": title,
        "abstract": abstract,
        "components": components,
        "scale_range": scale_range,
    }
    if multi_date is not None:
        style["multi_date"] = multi_date
    return style


# Sentinel-2 & shared optical styles
style_s2_rgb = _rgb_style(
    "simple_rgb",
    "Simple RGB",
    "Simple true-colour image, using the red, green and blue bands",
    {"red": {"red": 1.0}, "green": {"green": 1.0}, "blue": {"blue": 1.0}},
    s2_range,
)
style_gm_simple_s2_rgb = _rgb_style(
    "simple_rgb",
    "Geomedian - Red, Green, Blue",
    "Simple true-colour image, using the red, green and blue bands",
    {"red": {"red": 1.0}, "green": {"green": 1.0}, "blue": {"blue": 1.0}},
    s2_range,
    multi_date=[{"allowed_count_range": [2, 4], "animate": True}],
)
style_s2_irg = _rgb_style(
    "infrared_green",
    "False colour - Green, SWIR, NIR",
    "False Colour image with SWIR1->Red, NIR->Green, and Green->Blue",
    {"red": {"swir_1": 1.0}, "green": {"nir": 1.0}, "blue": {"green": 1.0}},
    s2_range,
)
style_gm_s2_irg = _rgb_style(
    "infrared_green",
    "Geomedian - SWIR, NIR, Green",
    "False Colour image with SWIR1->Red, NIR->Green, and Green->Blue",
    {"red": {"swir_1": 1.0}, "green": {"nir": 1.0}, "blue": {"green": 1.0}},
    s2_range,
)

style_ndvi = {
    "name": "ndvi",
    "title": "NDVI - Red, NIR",
    "abstract": "Normalised Difference Vegetation Index - a derived index that correlates well with the existence of vegetation",
    "index_function": {
        "function": "datacube_ows.band_utils.norm_diff",
        "mapped_bands": True,
        "kwargs": {"band1": "nir", "band2": "red"},
    },
    "needed_bands": ["red", "nir"],
    "color_ramp": RAMP_NDVI,
    "legend": legend_idx_0_1_5ticks,
    "multi_date": [
        {**MULTI_DATE_DELTA_BASE, "feature_info_label": "ndvi_delta"},
        {"allowed_count_range": [3, 4], "animate": True},
    ],
}

style_ndwi = {
    "name": "ndwi",
    "title": "NDWI - Green, NIR",
    "abstract": "Normalised Difference Water Index - a derived index that correlates well with the existence of water (McFeeters 1996)",
    "index_function": {
        "function": "datacube_ows.band_utils.norm_diff",
        "mapped_bands": True,
        "kwargs": {"band1": "green", "band2": "nir"},
    },
    "needed_bands": ["green", "nir"],
    "color_ramp": RAMP_WATER_0_05,
    "legend": LEGEND_WATER_0_05,
    "multi_date": [
        {**MULTI_DATE_DELTA_BASE, "feature_info_label": "ndwi_delta"},
        {"allowed_count_range": [3, 4], "animate": True},
    ],
}

style_ls_mndwi = {
    "name": "mndwi",
    "title": "MNDWI - Green, SWIR",
    "abstract": "Modified Normalised Difference Water Index - a derived index that correlates well with the existence of water (Xu 2006)",
    "index_function": {
        "function": "datacube_ows.band_utils.norm_diff",
        "mapped_bands": True,
        "kwargs": {"band1": "green", "band2": "swir1"},
    },
    "needed_bands": ["green", "swir1"],
    "color_ramp": RAMP_MNDWI_0_1,
    "legend": legend_idx_0_1_5ticks,
}

style_s2_mndwi = {
    "name": "mndwi",
    "title": "MNDWI - SWIR, NIR",
    "abstract": "Modified Normalised Difference Water Index - a derived index that correlates well with the existence of water (Xu 2006)",
    "index_function": {
        "function": "datacube_ows.band_utils.norm_diff",
        "mapped_bands": True,
        "kwargs": {"band1": "green", "band2": "swir_1"},
    },
    "needed_bands": ["green", "swir_1"],
    "color_ramp": RAMP_MNDWI_0_1,
    "legend": legend_idx_0_1_5ticks,
}

style_s2_ndmi = {
    "name": "ndmi",
    "title": "NDMI - NIR, SWIR",
    "abstract": "Normalised Difference Moisture Index - a derived index that correlates well with the existence of water in leaves",
    "index_function": {
        "function": "datacube_ows.band_utils.norm_diff",
        "mapped_bands": True,
        "kwargs": {"band1": "nir", "band2": "swir16"},
    },
    "needed_bands": ["nir", "swir16"],
    "color_ramp": RAMP_WATER_0_05,
    "legend": LEGEND_WATER_0_05,
}

style_s2_ndbi = {
    "name": "ndbi",
    "title": "NDBI - SWIR, NIR",
    "abstract": "Normalised Difference Built-up Index - a derived index that correlates well with the existence of built-up areas",
    "index_function": {
        "function": "datacube_ows.band_utils.norm_diff",
        "mapped_bands": True,
        "kwargs": {"band1": "swir_1", "band2": "nir"},
    },
    "needed_bands": ["nir", "swir_1"],
    "color_ramp": [
        {"value": -0.1, "color": "#f7fbff", "alpha": 0.0},
        {"value": 0.0, "color": "#feebe2"},
        {"value": 0.2, "color": "#fa9fb5"},
        {"value": 0.4, "color": "#f768a1"},
        {"value": 0.6, "color": "#dd3497"},
        {"value": 0.8, "color": "#ae017e"},
        {"value": 1.0, "color": "#7a0177"},
    ],
    "legend": legend_idx_0_1_5ticks,
}

style_s2_ndci = {
    "name": "ndci",
    "title": "NDCI - Red Edge, Red",
    "abstract": "Normalised Difference Chlorophyll Index - a derived index that correlates well with the existence of chlorophyll",
    "index_function": {
        "function": "datacube_ows.band_utils.sentinel2_ndci",
        "mapped_bands": True,
        "kwargs": {
            "b_red_edge": "red_edge_1",
            "b_red": "red",
            "b_green": "green",
            "b_swir": "swir_2",
        },
    },
    "needed_bands": ["red_edge_1", "red", "green", "swir_2"],
    "color_ramp": [
        {"value": -0.1, "color": "#1696FF"},
        {"value": -0.1, "color": "#1696FF"},
        {"value": 0.0, "color": "#00FFDF"},
        {"value": 0.1, "color": "#FFF50E"},
        {"value": 0.2, "color": "#FFB50A"},
        {"value": 0.4, "color": "#FF530D"},
        {"value": 0.5, "color": "#FF0000"},
    ],
    "legend": {
        "begin": "-0.1",
        "end": "0.5",
        "decimal_places": 1,
        "ticks": ["-0.1", "0.0", "0.2", "0.5"],
        "tick_labels": {"-0.1": {"prefix": "<"}, "0.5": {"prefix": ">"}},
    },
}

style_s2_pure_aerosol = _grayscale_style(
    "aerosol",
    "Narrow Blue - 440",
    "Coastal Aerosol or Narrow Blue band, approximately 435nm to 450nm",
    "coastal_aerosol",
    s2_range,
)
style_s2_pure_blue = _grayscale_style(
    "blue", "Blue - 490", "Blue band, centered on 490nm", "blue", s2_range
)
style_ls_pure_green = _grayscale_style(
    "green", "Green - 560", "Green band, centered on 560nm", "green", ls_range
)
style_s2_pure_green = _grayscale_style(
    "green", "Green - 560", "Green band, centered on 560nm", "green", s2_range
)
style_ls_pure_red = _grayscale_style(
    "red", "Red - 660", "Red band, centered on 660nm", "red", ls_range
)
style_s2_pure_red = _grayscale_style(
    "red", "Red", "Red band", "red", s2_range
)
style_s2_pure_redge_1 = _grayscale_style(
    "red_edge_1",
    "Vegetation Red Edge - 710",
    "Near infra-red band, centred on 710nm",
    "red_edge_1",
    s2_range,
)
style_s2_pure_redge_2 = _grayscale_style(
    "red_edge_2",
    "Vegetation Red Edge - 740",
    "Near infra-red band, centred on 740nm",
    "red_edge_2",
    s2_range,
)
style_s2_pure_redge_3 = _grayscale_style(
    "red_edge_3",
    "Vegetation Red Edge - 780",
    "Near infra-red band, centred on 780nm",
    "red_edge_3",
    s2_range,
)
style_ls_pure_nir = _grayscale_style(
    "nir",
    "Near Infrared (NIR) - 840",
    "Near infra-red band, centered on 840nm",
    "nir",
    ls_range,
)
style_s2_pure_nir = _grayscale_style(
    "nir",
    "Near Infrared (NIR) - 870",
    "Near infra-red band, centered on 870nm",
    "nir",
    s2_range,
)
style_s2_pure_narrow_nir = _grayscale_style(
    "narrow_nir",
    "Narrow Near Infrared - 870",
    "Near infra-red band, centred on 865nm",
    "nir",
    s2_range,
)
style_s2_pure_swir1 = _grayscale_style(
    "swir_1",
    "Shortwave Infrared (SWIR) - 1610",
    "Short wave infra-red band 1, centered on 1610nm",
    "B11",
    s2_range,
)
style_s2_pure_swir2 = _grayscale_style(
    "swir_2",
    "Shortwave Infrared (SWIR) - 2200",
    "Short wave infra-red band 2, centered on 2200nm",
    "swir_2",
    s2_range,
)

style_s2_scl = {
    "name": "scl",
    "title": "Scene Classification",
    "abstract": "Sentinel-2 Scene Classification Layer",
    "value_map": {
        "SCL": [
            {"title": "", "abstract": "", "values": [0], "alpha": 0.0, "color": "#707070"},
            {"title": "Saturated or Defective", "abstract": "", "values": [1], "color": "#ff0004"},
            {"title": "Dark Areas", "abstract": "", "values": [2], "color": "#C4281B"},
            {"title": "Cloud Shadow", "abstract": "", "values": [3], "color": "#A59B8F"},
            {"title": "Vegetation", "abstract": "", "values": [4], "color": "#88B053"},
            {"title": "Bare Soil", "abstract": "", "values": [5], "color": "#DFC35A"},
            {"title": "Water", "abstract": "", "values": [6], "color": "#419BDF"},
            {"title": "Unclassified", "abstract": "", "values": [7], "color": "#75001b"},
            {"title": "Medium Probability Cloud", "abstract": "", "values": [8], "color": "#d0d0d0"},
            {"title": "High Probability Cloud", "abstract": "", "values": [9], "color": "#616161"},
            {"title": "Cirrus", "abstract": "", "values": [10], "color": "#c3e7f0"},
            {"title": "Snow or Ice", "abstract": "", "values": [11], "color": "#A8EBFF"},
        ]
    },
    "legend": {"width": 3.0, "height": 3.0},
}

# Landsat Collection 2 styles (scaled to 65455 instead of 10000)
style_lsc2_sr_simple_rgb = _rgb_style(
    "simple_rgb",
    "True colour - RGB",
    "True-colour image, using the red, green and blue bands",
    {"red": {"red": 1.0}, "green": {"green": 1.0}, "blue": {"blue": 1.0}},
    lsc2_range,
)
style_lsc2_sr_irg = _rgb_style(
    "infrared_green",
    "False colour - SWIR, NIR, Green",
    "False colour image with SWIR1->Red, NIR->Green, and Green->Blue",
    {"red": {"swir_1": 1.0}, "green": {"nir": 1.0}, "blue": {"green": 1.0}},
    lsc2_range,
)

style_lsc2_sr_ndvi = {
    "name": "ndvi",
    "title": "NDVI - Red, NIR",
    "abstract": "Normalised Difference Vegetation Index - a derived index that correlates well with the existence of vegetation",
    "index_expression": "(nir*1.0-red)/(nir+red-14545.4545)",
    "color_ramp": RAMP_NDVI,
    "legend": legend_idx_0_1_5ticks,
}

style_lsc2_sr_mndwi = {
    "name": "mndwi",
    "title": "MNDWI - Green, SWIR",
    "abstract": "Modified Normalised Difference Water Index - a derived index that correlates well with the existence of water (Xu 2006)",
    "index_expression": "(green*1.0-swir_1)/(green+swir_1-14545.4545)",
    "color_ramp": RAMP_MNDWI_0_1,
    "legend": legend_idx_0_1_5ticks,
}

style_lsc2_sr_pure_blue = _grayscale_style("blue", "Blue", "Blue band", "blue", lsc2_range)
style_lsc2_sr_pure_green = _grayscale_style("green", "Green", "Green band", "green", lsc2_range)
style_lsc2_sr_pure_red = _grayscale_style("red", "Red", "Red band", "red", lsc2_range)
style_lsc2_sr_pure_nir = _grayscale_style(
    "nir", "Near Infrared (NIR)", "Near infra-red band", "nir", lsc2_range
)
style_lsc2_sr_swir_1 = _grayscale_style(
    "swir_1", "Shortwave Infrared 1 (SWIR1)", "Shortwave infrared band 1", "swir_1", lsc2_range
)
style_lsc2_sr_swir_2 = _grayscale_style(
    "swir_2", "Shortwave Infrared 2 (SWIR2)", "Shortwave infrared band 2", "swir_2", lsc2_range
)

_LSC2_PQ_COMMON_ENTRIES = [
    {"title": "", "abstract": "", "flags": {"nodata": True}, "alpha": 0.0, "color": "#707070"},
    {"title": "Water", "abstract": "", "flags": {"water": "water"}, "color": "#4F81BD"},
    {"title": "Cloud", "abstract": "", "flags": {"cloud": "high_confidence"}, "color": "#c2c1c0"},
    {"title": "Dilated cloud", "abstract": "", "flags": {"dilated_cloud": "dilated"}, "color": "#707070"},
]
_LSC2_PQ_TAIL_ENTRIES = [
    {"title": "Cloud Shadow", "abstract": "", "flags": {"cloud_shadow": "high_confidence"}, "color": "#4b4b37"},
    {"title": "Snow", "abstract": "", "flags": {"snow": "high_confidence"}, "color": "Beige"},
    {"title": "Land", "abstract": "", "flags": {"water": "land_or_cloud"}, "color": "#96966e"},
]

style_lsc2_pq = {
    "name": "pixel_quality",
    "title": "Pixel Quality",
    "abstract": "Pixel Quality",
    "value_map": {"pq": [*_LSC2_PQ_COMMON_ENTRIES, *_LSC2_PQ_TAIL_ENTRIES]},
}

style_ls8c2_pq = {
    "name": "pixel_quality",
    "title": "Pixel Quality",
    "abstract": "Pixel Quality",
    "value_map": {
        "pq": [
            *_LSC2_PQ_COMMON_ENTRIES,
            {"title": "Cirrus", "abstract": "", "flags": {"cirrus": "high_confidence"}, "color": "#708090"},
            *_LSC2_PQ_TAIL_ENTRIES,
        ]
    },
}

# GeoMAD MAD & count styles
sdev_scaling = [0.00, 0.10]
bdev_scaling = [0.01, 0.10]
edev_scaling = [250.0, 2000]

sdev_scaling_2 = [0.0, 0.05]
bdev_scaling_2 = [0.02257398, 0.07464499]
edev_scaling_2 = [533.782714, 1695.34313]

style_tmad_sdev_std = _mad_style(
    "arcsec_sdev",
    "Spectral MAD (SMAD)",
    "sdev",
    "datacube_ows.band_utils.single_band_arcsec",
    sdev_scaling,
    "SMAD",
)
style_tmad_edev_std = _mad_style(
    "log_edev",
    "Euclidean MAD (EMAD)",
    "edev",
    "datacube_ows.band_utils.single_band",
    edev_scaling,
    "EMAD",
)
style_tmad_bcdev_std = _mad_style(
    "log_bcdev",
    "Bray-Curtis MAD (BCMAD)",
    "bcdev",
    "datacube_ows.band_utils.single_band_offset_log",
    bdev_scaling,
    "BCMAD",
)

style_tmad_rgb_std = {
    "name": "tmad_rgb_std",
    "title": "MADs - SMAD, EMAD, BCMAD",
    "abstract": "Good for cropland and forest",
    "components": {
        "red": {
            "function": "datacube_ows.band_utils.single_band_arcsec",
            "mapped_bands": True,
            "kwargs": {"band": "sdev", "scale_from": sdev_scaling},
        },
        "green": {
            "function": "datacube_ows.band_utils.single_band",
            "mapped_bands": True,
            "kwargs": {"band": "edev", "scale_from": edev_scaling},
        },
        "blue": {
            "function": "datacube_ows.band_utils.single_band_offset_log",
            "mapped_bands": True,
            "kwargs": {"band": "bcdev", "scale_from": bdev_scaling},
        },
    },
    "additional_bands": ["sdev", "bcdev", "edev"],
}

style_tmad_rgb_sens = {
    "inherits": style_tmad_rgb_std,
    "name": "tmad_rgb_sens",
    "title": "MADs (alt.) - SMAD, EMAD, BCMAD",
    "abstract": "Good for arid land and desert",
    "components": {
        "red": {"kwargs": {"scale_from": sdev_scaling_2}},
        "green": {"kwargs": {"scale_from": edev_scaling_2}},
        "blue": {"kwargs": {"scale_from": bdev_scaling_2}},
    },
}

# Sentinel-2 GeoMAD 1.0.0 stores smad and bcmad as uint16 scaled by 0.0001
# (emad is already in DN units matching reflectance).
style_s2_tmad_sdev_std = _mad_style(
    "arcsec_sdev",
    "Spectral MAD (SMAD)",
    "sdev",
    "ows_config.common.ows_util_tools.single_band_arcsec_scaled",
    sdev_scaling,
    "SMAD",
    scale=0.0001,
)
style_s2_tmad_bcdev_std = _mad_style(
    "log_bcdev",
    "Bray-Curtis MAD (BCMAD)",
    "bcdev",
    "datacube_ows.band_utils.single_band_offset_log",
    bdev_scaling,
    "BCMAD",
    scale=0.0001,
)

style_s2_tmad_rgb_std = {
    "name": "tmad_rgb_std",
    "title": "MADs - SMAD, EMAD, BCMAD",
    "abstract": "Good for cropland and forest",
    "components": {
        "red": {
            "function": "ows_config.common.ows_util_tools.single_band_arcsec_scaled",
            "mapped_bands": True,
            "kwargs": {"band": "sdev", "scale": 0.0001, "scale_from": sdev_scaling},
        },
        "green": {
            "function": "datacube_ows.band_utils.single_band",
            "mapped_bands": True,
            "kwargs": {"band": "edev", "scale_from": edev_scaling},
        },
        "blue": {
            "function": "datacube_ows.band_utils.single_band_offset_log",
            "mapped_bands": True,
            "kwargs": {"band": "bcdev", "scale": 0.0001, "scale_from": bdev_scaling},
        },
    },
    "additional_bands": ["sdev", "bcdev", "edev"],
}

style_s2_tmad_rgb_sens = {
    "inherits": style_s2_tmad_rgb_std,
    "name": "tmad_rgb_sens",
    "title": "MADs (alt.) - SMAD, EMAD, BCMAD",
    "abstract": "Good for arid land and desert",
    "components": {
        "red": {"kwargs": {"scale_from": sdev_scaling_2}},
        "green": {"kwargs": {"scale_from": edev_scaling_2}},
        "blue": {"kwargs": {"scale_from": bdev_scaling_2}},
    },
}

style_gm_s2_clear_fraction = {
    "name": "clear_fraction",
    "title": "Clear observation fraction",
    "abstract": "Fraction of clear observations included in geomedian/MAD calculations (0–100%)",
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {"band": "clear_fraction"},
    },
    "needed_bands": ["clear_fraction"],
    "include_in_feature_info": False,
    "color_ramp": [
        {"value": 0, "color": "#666666", "alpha": 0},
        {"value": 1, "color": "#FFFFFF", "alpha": 1},
        {"value": 2000, "color": "#edf8b1"},
        {"value": 4000, "color": "#7fcdbb"},
        {"value": 6000, "color": "#41b6c4"},
        {"value": 8000, "color": "#225ea8"},
        {"value": 10000, "color": "#081d58"},
    ],
    "legend": {
        "begin": "0",
        "end": "10000",
        "decimal_places": 0,
        "ticks": ["0", "2000", "4000", "6000", "8000", "10000"],
        "tick_labels": {
            "0": {"label": "0%"},
            "2000": {"label": "20%"},
            "4000": {"label": "40%"},
            "6000": {"label": "60%"},
            "8000": {"label": "80%"},
            "10000": {"label": "100%"},
        },
    },
}

style_gm_s2_count = {
    "name": "count",
    "title": "Clear observation count",
    "abstract": "Count of observations included in geomedian/MAD calculations",
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {"band": "count"},
    },
    "needed_bands": ["count"],
    "include_in_feature_info": False,
    "color_ramp": [
        {"value": 0, "color": "#666666", "alpha": 0},
        {"value": 0.2, "color": "#FFFFFF", "alpha": 1},
        {"value": 10, "color": "#f3fabf"},
        {"value": 20, "color": "#e1f3b2"},
        {"value": 30, "color": "#c6e9b4"},
        {"value": 40, "color": "#97d6b9"},
        {"value": 50, "color": "#6bc6be"},
        {"value": 60, "color": "#42b6c4"},
        {"value": 70, "color": "#299dc1"},
        {"value": 80, "color": "#1f80b8"},
        {"value": 90, "color": "#225da8"},
        {"value": 100, "color": "#24419a"},
        {"value": 110, "color": "#1b2c80"},
        {"value": 120, "color": "#081d58"},
    ],
    "legend": {
        "begin": "0",
        "end": "120",
        "decimal_places": 0,
        "ticks_every": 20,
        "tick_labels": {"120": {"suffix": "<"}},
    },
}

style_gm_ls_count = {
    "name": "count",
    "title": "Clear observation count",
    "abstract": "Count of observations included in Geomedian/MAD calculations",
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {"band": "count"},
    },
    "needed_bands": ["count"],
    "include_in_feature_info": False,
    "color_ramp": [
        {"value": 0, "color": "#666666", "alpha": 0},
        {"value": 0.2, "color": "#FFFFFF", "alpha": 1},
        {"value": 5, "color": "#edf8b1"},
        {"value": 10, "color": "#c6e9b4"},
        {"value": 15, "color": "#7ecdbb"},
        {"value": 20, "color": "#40b5c4"},
        {"value": 25, "color": "#1d90c0"},
        {"value": 30, "color": "#225da8"},
        {"value": 35, "color": "#243392"},
        {"value": 40, "color": "#081d58"},
    ],
    "legend": {
        "begin": "0",
        "end": "40",
        "decimal_places": 0,
        "ticks_every": 5,
        "tick_labels": {"40": {"suffix": "<"}},
    },
}

styles_s2_list = [
    style_s2_rgb,
    style_s2_irg,
    style_ndvi,
    style_ndwi,
    style_s2_mndwi,
    style_s2_ndci,
    style_s2_pure_aerosol,
    style_s2_pure_blue,
    style_ls_pure_green,
    style_ls_pure_red,
    style_s2_pure_redge_1,
    style_s2_pure_redge_2,
    style_s2_pure_redge_3,
    style_ls_pure_nir,
    style_s2_pure_narrow_nir,
    style_s2_pure_swir1,
    style_s2_pure_swir2,
    style_s2_scl,
]

styles_landsat_5_7 = [
    style_lsc2_sr_simple_rgb,
    style_lsc2_sr_irg,
    style_lsc2_sr_ndvi,
    style_lsc2_sr_mndwi,
    style_lsc2_sr_pure_blue,
    style_lsc2_sr_pure_green,
    style_lsc2_sr_pure_red,
    style_lsc2_sr_pure_nir,
    style_lsc2_sr_swir_1,
    style_lsc2_sr_swir_2,
    style_lsc2_pq,
]

styles_landsat_8_9 = [
    style_lsc2_sr_simple_rgb,
    style_lsc2_sr_irg,
    style_lsc2_sr_ndvi,
    style_lsc2_sr_mndwi,
    style_lsc2_sr_pure_blue,
    style_lsc2_sr_pure_green,
    style_lsc2_sr_pure_red,
    style_lsc2_sr_pure_nir,
    style_lsc2_sr_swir_1,
    style_lsc2_sr_swir_2,
    style_ls8c2_pq,
]

styles_ls_geomad = [
    style_lsc2_sr_simple_rgb,
    style_lsc2_sr_irg,
    style_tmad_rgb_std,
    style_tmad_rgb_sens,
    style_ndvi,
    style_ndwi,
    style_ls_mndwi,
    style_lsc2_sr_pure_blue,
    style_lsc2_sr_pure_green,
    style_lsc2_sr_pure_red,
    style_lsc2_sr_pure_nir,
    style_lsc2_sr_swir_1,
    style_lsc2_sr_swir_2,
    style_tmad_sdev_std,
    style_tmad_edev_std,
    style_tmad_bcdev_std,
    style_gm_ls_count,
]

styles_s2_geomad = [
    style_gm_simple_s2_rgb,
    style_gm_s2_irg,
    style_s2_tmad_rgb_std,
    style_s2_tmad_rgb_sens,
    style_ndvi,
    style_ndwi,
    style_s2_ndbi,
    style_s2_ndmi,
    style_s2_mndwi,
    style_s2_ndci,
    style_s2_pure_aerosol,
    style_s2_pure_blue,
    style_s2_pure_green,
    style_s2_pure_red,
    style_s2_pure_redge_1,
    style_s2_pure_redge_2,
    style_s2_pure_redge_3,
    style_s2_pure_nir,
    style_s2_pure_narrow_nir,
    style_s2_pure_swir1,
    style_s2_pure_swir2,
    style_s2_tmad_sdev_std,
    style_tmad_edev_std,
    style_s2_tmad_bcdev_std,
    style_gm_s2_count,
    style_gm_s2_clear_fraction,
]

styles_s2_geomad_v0 = [
    style_gm_simple_s2_rgb,
    style_gm_s2_irg,
    style_tmad_rgb_std,
    style_tmad_rgb_sens,
    style_ndvi,
    style_ndwi,
    style_s2_ndbi,
    style_s2_ndmi,
    style_s2_mndwi,
    style_s2_ndci,
    style_s2_pure_blue,
    style_s2_pure_green,
    style_s2_pure_red,
    style_s2_pure_redge_1,
    style_s2_pure_redge_2,
    style_s2_pure_redge_3,
    style_s2_pure_nir,
    style_s2_pure_narrow_nir,
    style_s2_pure_swir1,
    style_s2_pure_swir2,
    style_tmad_sdev_std,
    style_tmad_edev_std,
    style_tmad_bcdev_std,
    style_gm_s2_count,
]
