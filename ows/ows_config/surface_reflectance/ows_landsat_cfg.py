from ows_config.common.ows_reslim_cfg import reslim_continental, reslim_landsat
from ows_config.surface_reflectance.band_sr_cfg import (
    bands_ls5_7_sr,
    bands_ls8_9_sr,
    bands_ls_geomad,
)
from ows_config.surface_reflectance.style_sr_cfg import (
    styles_landsat_5_7,
    styles_landsat_8_9,
    styles_ls_geomad,
)


def _landsat_sr_layer(number, bands, styles):
    product = f"ls{number}_c2l2_sr"
    return {
        "title": f"Landsat {number} C2L2",
        "name": product,
        "abstract": (
            f"USGS Landsat {number} Collection 2 Level-2 surface reflectance imagery "
            "at 30 m resolution across the Pacific. Atmospherically corrected and "
            "analysis-ready, these scenes are part of the multi-decade Landsat archive "
            "used to observe long-term changes across Pacific landscapes and coasts."
        ),
        "product_name": product,
        "bands": bands,
        "dynamic": True,
        "resource_limits": reslim_landsat,
        "image_processing": {
            "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
            "always_fetch_bands": [],
            "manual_merge": False,
            "apply_solar_corrections": False,
        },
        "native_crs": "EPSG:3857",
        "native_resolution": [30.0, -30.0],
        "styling": {
            "default_style": "simple_rgb",
            "styles": styles,
        },
    }


dep_ls_geomad = {
    "title": "Annual GeoMAD (Landsat)",
    "name": "dep_ls_geomad",
    "abstract": (
        "Annual cloud-free Landsat surface reflectance composites for the Pacific at "
        "30 m resolution, produced by Digital Earth Pacific. By combining the "
        "multi-spectral geometric median (GeoMedian) with Median Absolute Deviation "
        "(MAD) measures of yearly variability, this product offers a clean, consistent "
        "multi-decade baseline for tracking long-term land, forest, and coastal change."
    ),
    "product_name": "dep_ls_geomad",
    "bands": bands_ls_geomad,
    "dynamic": False,
    "resource_limits": reslim_continental,
    "time_resolution": "summary",
    "image_processing": {
        "extent_mask_func": "ows_config.common.ows_util_tools.mask_by_emad_nan",
        "always_fetch_bands": ["emad"],
        "manual_merge": False,
        "apply_solar_corrections": False,
    },
    "native_crs": "EPSG:3832",
    "native_resolution": [30.0, -30.0],
    "styling": {
        "default_style": "simple_rgb",
        "styles": styles_ls_geomad,
    },
}

layer_ls5 = _landsat_sr_layer(5, bands_ls5_7_sr, styles_landsat_5_7)
layer_ls7 = _landsat_sr_layer(7, bands_ls5_7_sr, styles_landsat_5_7)
layer_ls8 = _landsat_sr_layer(8, bands_ls8_9_sr, styles_landsat_8_9)
layer_ls9 = _landsat_sr_layer(9, bands_ls8_9_sr, styles_landsat_8_9)

bands_ls_common = {
    "blue": ["blue"],
    "green": ["green"],
    "red": ["red"],
    "nir08": ["nir"],
    "swir_1": ["swir_1"],
    "swir_2": ["swir_2"],
    "pq": ["pq"],
}

styles_ls_common = [style for style in styles_landsat_5_7 if style["name"] != "pixel_quality"]

combined_layer = {
    "title": "Surface Reflectance (Landsat)",
    "name": "landsat-c2-l2-sr",
    "abstract": "USGS Landsat Analysis Ready Data Collection 2 Level 2, Surface Reflectance (SR) products for Landsat 5, 7, 8 and 9.",
    "multi_product": True,
    "product_names": [
        "ls5_c2l2_sr",
        "ls7_c2l2_sr",
        "ls8_c2l2_sr",
        "ls9_c2l2_sr",
    ],
    "bands": bands_ls_common,
    "resource_limits": reslim_landsat,
    "dynamic": True,
    "native_crs": "EPSG:3832",
    "native_resolution": [30, -30],
    "image_processing": {
        "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
        "always_fetch_bands": [],
        "manual_merge": False,
    },
    "flags": [
        {
            "band": "pq",
            "products": [
                "ls5_c2l2_sr",
                "ls7_c2l2_sr",
                "ls8_c2l2_sr",
                "ls9_c2l2_sr",
            ],
            "ignore_time": False,
            "ignore_info_flags": [],
        }
    ],
    "styling": {"default_style": "simple_rgb", "styles": styles_ls_common},
}
