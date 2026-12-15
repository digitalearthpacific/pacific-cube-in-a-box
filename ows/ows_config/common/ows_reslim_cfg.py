# Defines cache control on GetMap requests
dataset_cache_rules = [
    {"min_datasets": 1, "max_age": 60 * 60 * 8},
    {"min_datasets": 5, "max_age": 60 * 60 * 24},
    {"min_datasets": 9, "max_age": 60 * 60 * 24 * 7},
    {"min_datasets": 17, "max_age": 60 * 60 * 24 * 30},
    {"min_datasets": 65, "max_age": 60 * 60 * 24 * 120},
]


def _reslim(min_zoom_factor, *, fill_colour=None, max_datasets_wcs=None, max_datasets_wms=None):
    wms = {
        "zoomed_out_fill_colour": fill_colour or [150, 180, 200, 160],
        "min_zoom_factor": min_zoom_factor,
        "dataset_cache_rules": dataset_cache_rules,
    }
    if max_datasets_wms is not None:
        wms["max_datasets_wms"] = max_datasets_wms
    wcs = {}
    if max_datasets_wcs is not None:
        wcs["max_datasets"] = max_datasets_wcs
    return {"wms": wms, "wcs": wcs}


reslim_landsat = _reslim(80.0)
reslim_sentinel2 = _reslim(80.0, max_datasets_wcs=64)
# min_zoom_factor=80.0 shows blue extent polygons at Web Mercator z <= 6 and renders imagery from z >= 7 across the Pacific (zoom_factor ~ 45-49 at z=6, 91-98 at z=7).
reslim_geomad = _reslim(80.0, max_datasets_wcs=32)
reslim_wms_min_zoom_15 = _reslim(15.0, max_datasets_wcs=32)
reslim_nasadem = _reslim(10.0)
reslim_continental = _reslim(10.0, max_datasets_wcs=32)
reslim_wofs = _reslim(0.0, max_datasets_wcs=32)
reslim_wofs_daily = _reslim(
    35.0, fill_colour=[200, 180, 180, 160], max_datasets_wcs=32, max_datasets_wms=6
)
