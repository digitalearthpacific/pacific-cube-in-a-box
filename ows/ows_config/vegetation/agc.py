from ows_config.common.ows_reslim_cfg import reslim_continental

carbon = {
    "name": "carbon",
    "title": "Aboveground Carbon Density",
    "abstract": "Living aboveground vegetation carbon density (t C/ha)",
    "needed_bands": ["carbon"],
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {
            "band": "carbon",
        },
    },
    "color_ramp": [
        {
            "value": 0.0,
            "color": "black",
        },
        {
            "value": 0.1,
            "color": "#440154",
        },
        {
            "value": 15.0,
            "color": "#443983",
        },
        {
            "value": 40.0,
            "color": "#31688e",
        },
        {
            "value": 75.0,
            "color": "#21918c",
        },
        {
            "value": 125.0,
            "color": "#35b779",
        },
        {
            "value": 185.0,
            "color": "#90d743",
        },
        {
            "value": 250.0,
            "color": "#fde725",
        },
    ],
    "range": [0, 250],
    "legend": {
        "title": "Aboveground Carbon Density",
        "begin": "0",
        "end": "250",
        "ticks_every": "50",
        "units": "t C/ha",
        "tick_labels": {"250.0": {"label": "250+"}},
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
        "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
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
