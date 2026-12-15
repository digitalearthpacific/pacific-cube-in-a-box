from ows_config.common.ows_reslim_cfg import reslim_continental, reslim_sentinel2
from ows_config.surface_reflectance.band_sr_cfg import (
    bands_s2_geomad,
    bands_s2_geomad_v0,
    bands_sentinel2,
)
from ows_config.surface_reflectance.style_sr_cfg import (
    styles_s2_geomad,
    styles_s2_geomad_v0,
    styles_s2_list,
)

layer = {
    "title": "Sentinel-2 L2A",
    "name": "sentinel_2_c1_l2a",
    "abstract": (
        "Copernicus Sentinel-2 Collection 1 Level-2A surface reflectance imagery at "
        "10 m resolution across the Pacific. These atmospherically corrected scenes "
        "provide frequent, detailed multispectral views of islands, coastlines, "
        "forests, and reefs, ready for visual inspection or environmental analysis."
    ),
    "product_name": "sentinel_2_c1_l2a",
    "bands": bands_sentinel2,
    "dynamic": True,
    "resource_limits": reslim_sentinel2,
    "image_processing": {
        "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
        "always_fetch_bands": [],
        "manual_merge": False,  # True
        "apply_solar_corrections": False,
    },
    "native_crs": "EPSG:3857",
    "native_resolution": [10.0, -10.0],
    "styling": {
        "default_style": "simple_rgb",
        "styles": styles_s2_list,
    },
}


dep_s2_geomad = {
    "title": "Annual GeoMAD (Sentinel-2)",
    "name": "dep_s2_geomad",
    "abstract": (
        "Annual cloud-free Sentinel-2 surface reflectance composites for the Pacific "
        "at 10 m resolution, produced by Digital Earth Pacific. Each yearly mosaic "
        "combines the multi-spectral geometric median (GeoMedian) with three Median "
        "Absolute Deviation (MAD) measures of spectral, Euclidean, and Bray-Curtis "
        "variability—giving you a clean, consistent view of the landscape even over "
        "persistently cloudy islands, ideal for mapping vegetation, agriculture, "
        "coasts, and post-disaster change."
    ),
    "product_name": "dep_s2_geomad",
    "bands": bands_s2_geomad,
    "dynamic": False,
    "resource_limits": reslim_continental,
    "time_resolution": "summary",
    "image_processing": {
        "extent_mask_func": "datacube_ows.ogc_utils.mask_by_val",
        "always_fetch_bands": [],
        "manual_merge": True,
        "apply_solar_corrections": False,
    },
    "native_crs": "EPSG:3832",
    "native_resolution": [10, -10],
    "styling": {
        "default_style": "simple_rgb",
        "styles": styles_s2_geomad,
    },
}


dep_s2_geomad_v0 = {
    **dep_s2_geomad,
    "bands": bands_s2_geomad_v0,
    "image_processing": {
        "extent_mask_func": "ows_config.common.ows_util_tools.mask_by_emad_nan",
        "always_fetch_bands": ["emad"],
        "manual_merge": True,
        "apply_solar_corrections": False,
    },
    "styling": {
        "default_style": "simple_rgb",
        "styles": styles_s2_geomad_v0,
    },
}
