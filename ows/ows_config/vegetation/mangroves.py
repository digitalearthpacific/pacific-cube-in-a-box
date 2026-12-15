from ows_config.common.ows_reslim_cfg import reslim_continental

style_mangroves = {
    "name": "style_mangroves",
    "title": "Mangrove Cover",
    "abstract": "Mangrove Cover",
    "needed_bands": ["mangroves"],
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {
            "band": "mangroves",
        },
    },
    "value_map": {
        "mangroves": [
            {
                "title": "No Mangroves",
                "abstract": "",
                "values": [0],
                "alpha": 1.0,
                "color": "#BDBDBD",
            },
            {
                "title": "Open Mangroves",
                "abstract": "",
                "values": [1],
                "color": "#5ECC00",
            },
            {
                "title": "Closed Mangroves",
                "abstract": "",
                "values": [2],
                "color": "#3B7F00",
            }
        ]
    },
    "legend": {"width": 2.5, "height": 1.0},
}

style_mangroves_alt = {
    "name": "style_mangroves_alt",
    "title": "Mangrove Cover (Purple)",
    "abstract": "Mangrove Cover in a lovely purple colour scheme",
    "needed_bands": ["mangroves"],
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {
            "band": "mangroves",
        },
    },
    "value_map": {
        "mangroves": [
            {
                "title": "No Mangroves",
                "abstract": "",
                "values": [0],
                "alpha": 1.0,
                "color": "#BDBDBD",
            },
            {
                "title": "Open Mangroves",
                "abstract": "",
                "values": [1],
                "color": "#A15EFF",
            },
            {
                "title": "Closed Mangroves",
                "abstract": "",
                "values": [2],
                "color": "#5E2B97",
            }
        ]
    },
    "legend": {"width": 2.5, "height": 1.0},
}



style_mangroves_percent = {
    "name": "style_mangroves_percent",
    "title": "Mangrove Distribution",
    "abstract": "Mangrove percentage distribution using custom classification ranges",
    "needed_bands": ["mangroves"],
    "index_function": {
        "function": "datacube_ows.band_utils.single_band",
        "mapped_bands": True,
        "kwargs": {
            "band": "mangroves",
        },
    },

    "color_ramp": [
        {"value": 0.0, "color": "#000000", "alpha": 1.0},
        {"value": 10.0, "color": "#ffffcc"},
        {"value": 15.0, "color": "#c2e699"},
        {"value": 20.0, "color": "#a1d884"},  
        {"value": 25.0, "color": "#78c679"},
        {"value": 30.0, "color": "#41ab5d"},
        {"value": 40.0, "color": "#238443"},
        {"value": 60.0, "color": "#006837"},
        {"value": 100.0, "color": "#004529"},
        {"value": 255, "color": "#000000", "alpha": 1.0},
    ],
    
    "legend": {
        "width": 2.5,
        "height": 1.0,
        "begin": 0,
        "end":100,
        "units": "%",
    },
}


layer = {
    "title": "Mangroves",
    "name": "mangroves",
    "abstract": (
        "Annual maps of Pacific mangrove extent and canopy density (open and closed "
        "mangroves) at 10 m resolution, produced by Digital Earth Pacific from "
        "Sentinel-2 imagery. Designed to help Pacific Island countries monitor these "
        "vital coastal ecosystems over time, supporting shoreline protection, "
        "biodiversity conservation, National Forest Inventories, and blue carbon "
        "and REDD+ reporting."
    ),
    "product_name": "dep_s2_mangroves",
    "time_resolution": "summary",
    "bands": {"mangroves": []},
    "resource_limits": reslim_continental,
    "image_processing": {
        "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
        "always_fetch_bands": [],
        "manual_merge": False,
    },
    "native_crs": "EPSG:3832",
    "native_resolution": [
        10,
        -10,
    ],
    "wcs": {},
    "styling": {
        "default_style": "style_mangroves",
        "styles": [style_mangroves, style_mangroves_alt],
    },
}


layer_ammi = {
    "title": "Mangroves (AMMI)",
    "name": "dep_s2_ammi",
    "abstract": """Mangrove distribution map derived from Sentinel-2 data using the Automated Mangrove Mapping Index (AMMI)
""",
    "product_name": "dep_s2_ammi",
    "time_resolution": "summary",
    "bands": {"mangroves": []},
    "resource_limits": reslim_continental,
    "image_processing": {
        "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
        "always_fetch_bands": [],
        "manual_merge": False,
    },
    "native_crs": "EPSG:3832",
    "native_resolution": [
        10,
        -10,
    ],
    "wcs": {},
    "styling": {
        "default_style": "style_mangroves_percent",
        "styles": [style_mangroves_percent],
    },
}
