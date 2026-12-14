from ows_config.common.ows_reslim_cfg import reslim_continental


def carbon_density(data):
    # Negative values are display-only stops for transparency and unavailable inputs.
    status = data["status"]
    density = data["carbon"].where(status == 4, -2)
    return density.where(status != 1, -1).where(status != 7, 0)


carbon = {
    "name": "carbon",
    "title": "Aboveground Carbon Density",
    "abstract": "Living aboveground vegetation carbon density (t C/ha)",
    "needed_bands": ["carbon", "status"],
    "index_function": "ows_config.vegetation.agc.carbon_density",
    "include_in_feature_info": False,
    "color_ramp": [
        {"value": -2, "color": "#000000", "alpha": 0.0},
        {"value": -1, "color": "#919191"},
        {"value": 0, "color": "#ffffff"},
        {"value": 30, "color": "#ffffcc"},
        {"value": 100, "color": "#c2e699"},
        {"value": 200, "color": "#78c679"},
        {"value": 300, "color": "#004529"},
    ],
    "range": [0, 300],
    "legend": {
        "title": "Aboveground Carbon Density",
        "begin": "0",
        "end": "300",
        "ticks_every": "50",
        "units": "t C/ha",
        "tick_labels": {"300": {"label": "300+"}},
    },
}

status = {
    "name": "status",
    "title": "Status",
    "abstract": "Carbon estimate status classification",
    "needed_bands": ["status"],
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {
            "band": "status",
        },
    },
    "value_map": {
        "status": [
            {
                "title": "",
                "abstract": "",
                "values": [255],
                "alpha": 0.0,
                "color": "#707070",
            },
            {
                "title": "Excluded water",
                "abstract": "",
                "values": [0],
                "color": "#4a90d9",
            },
            {
                "title": "Unavailable inputs",
                "abstract": "",
                "values": [1],
                "color": "#b3b2ae",
            },
            {
                "title": "Modelled",
                "abstract": "",
                "values": [4],
                "color": "#35b779",
            },
            {
                "title": "Unknown classification",
                "abstract": "",
                "values": [5],
                "color": "#e67e22",
            },
            {
                "title": "NDVI-assumed zero",
                "abstract": "",
                "values": [7],
                "color": "#f1c40f",
            },
        ]
    },
    "legend": {"width": 3.0, "height": 2.0},
}

layer = {
    "name": "dep_s2_agc",
    "title": "Aboveground Carbon",
    "abstract": (
        "Annual estimates of living aboveground vegetation carbon density for the Pacific "
        "region at 10 m resolution, in tonnes of carbon per hectare."
    ),
    "product_name": "dep_s2_agc",
    "time_resolution": "summary",
    "resource_limits": reslim_continental,
    "image_processing": {
        "extent_mask_func": {
            "function": "datacube_ows.ogc_utils.mask_by_val_in_band",
            "kwargs": {"mask_band": "status"},
        },
        "always_fetch_bands": [],
        "manual_merge": False,
    },
    "native_crs": "EPSG:3832",
    "native_resolution": [10, -10],
    "wcs": {},
    "bands": {
        "carbon": [],
        "status": [],
    },
    "styling": {
        "default_style": "carbon",
        "styles": [carbon, status],
    },
}
