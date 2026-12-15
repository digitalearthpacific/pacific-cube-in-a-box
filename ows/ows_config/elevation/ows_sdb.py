from ows_config.common.ows_reslim_cfg import reslim_nasadem

style_blues_depth = {
    "name": "blues_depth",
    "title": "Blues (Depth)",
    "abstract": "Blue depth",
    "needed_bands": ["depth"],
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {
            "band": "depth",
        },
    },
    "color_ramp": [
        {"value": -16.0, "color": "#034e7b"},
        {"value": -8.0, "color": "#0570b0"},
        {"value": -6.0, "color": "#3690c0"},
        {"value": -4.0, "color": "#74a9cf"},
        {"value": -3.0, "color": "#a6bddb"},
        {"value": -2.0, "color": "#d0d1e6"},
        {"value": -1.0, "color": "#f1eef6"},
        {"value": -0, "color": "#f1eef6", "alpha": 0.0},
    ],
    "legend": {
        "title": "Depth ",
        "begin": "-16",
        "end": "0",
        "ticks_every": 2,
        "units": "m",
        "tick_labels": {
            "-16": {"prefix": "<"},
        },
    },
}

layer = {
    "title": "Satellite Derived Bathymetry",
    "name": "sdb",
    "abstract": (
        "Annual estimates of shallow-water seabed depth across Pacific coasts and "
        "lagoons at 10 m resolution, produced by Digital Earth Pacific. Derived from "
        "Sentinel-2 optical imagery using machine learning trained on decades of SPC "
        "multibeam sonar surveys, the model maps clear shallow waters down to around "
        "30 m depth to support marine spatial planning, coastal hazard and sea-level "
        "rise modelling, fisheries, and benthic habitat mapping."
    ),
    "product_name": "dep_s2_sdb",
    "time_resolution": "summary",
    "bands": {"depth": []},
    "resource_limits": reslim_nasadem,
    "image_processing": {
        "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
        "always_fetch_bands": [],
        "manual_merge": False,
    },
    "native_crs": "EPSG:3832",
    "native_resolution": [10, -10],
    "wcs": {},
    "styling": {
        "default_style": "blues_depth",
        "styles": [style_blues_depth],
    },
}
