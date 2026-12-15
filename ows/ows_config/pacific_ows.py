def _build_ows_cfg(s2_geomad_include: str, include_agc: bool) -> dict:
    """Build an OWS config dict parameterized by GeoMAD version and AGC visibility."""
    vegetation_layers = [
        {
            "title": "Mangroves",
            "abstract": """Mangrove cover""",
            "layers": [
                {
                    "include": "ows_config.vegetation.mangroves.layer",
                    "type": "python",
                },
            ],
        },
        {
            "title": "Mangroves (AMMI)",
            "abstract": """Mangrove cover (AMMI)""",
            "layers": [
                {
                    "include": "ows_config.vegetation.mangroves.layer_ammi",
                    "type": "python",
                },
            ],
        },
        {
            "title": "Seagrass",
            "abstract": """Seagrass extent""",
            "layers": [
                {
                    "include": "ows_config.land_cover.seagrass.layer",
                    "type": "python",
                },
            ],
        },
        {
            "title": "Vegetation Height",
            "abstract": """Vegetation height""",
            "layers": [
                {
                    "include": "ows_config.vegetation.vegheight.layer",
                    "type": "python",
                },
            ],
        },
    ]
    if include_agc:
        vegetation_layers.append(
            {
                "title": "Aboveground Carbon",
                "abstract": """Aboveground carbon density""",
                "layers": [
                    {
                        "include": "ows_config.vegetation.agc.layer",
                        "type": "python",
                    },
                ],
            }
        )
    vegetation_layers.extend(
        [
            {
                "title": "Daily Fractional Cover",
                "abstract": """Daily Fractional Cover""",
                "layers": [
                    {
                        "include": "ows_config.fractional_cover.ows_fc_ls_cfg.layer",
                        "type": "python",
                    }
                ],
            },
            {
                "title": "Annual Fractional Cover",
                "abstract": """Annual Fractional Cover""",
                "layers": [
                    {
                        "include": "ows_config.fractional_cover.ows_fc_ls_summary_annual_cfg.layer",
                        "type": "python",
                    }
                ],
            },
        ]
    )

    return {
        "global": {
        # Master config for all services and products.
        "response_headers": {
            "Access-Control-Allow-Origin": "*",  # CORS header
        },
        "services": {
            "wms": True,
            "wcs": True,
            "wmts": True,
        },
        "published_CRSs": {
            "EPSG:3857": {  # Web Mercator
                "geographic": False,
                "horizontal_coord": "x",
                "vertical_coord": "y",
            },
            "EPSG:3577": {  # GDA-94, Australian Albers. Not sure why, but it's required!
                "geographic": False,
                "horizontal_coord": "x",
                "vertical_coord": "y",
            },
            "EPSG:4326": {"geographic": True, "vertical_coord_first": True},  # WGS-84
            "EPSG:3832": {  # Some Pacific projection
                "geographic": False,
                "horizontal_coord": "x",
                "vertical_coord": "y",
            },
        },
        "allowed_urls": [
            "http://localhost:8000",
            "https://ows.staging.digitalearthpacific.io",
            "https://ows-uncached.staging.digitalearthpacific.io",
            "https://ows.prod.digitalearthpacific.io",
            "https://ows-uncached.prod.digitalearthpacific.io",
            "https://ows.digitalearthpacific.org",
        ],
        # Metadata to go straight into GetCapabilities documents
        "title": "Digital Earth Pacific Web Services",
        "abstract": (
            "Digital Earth Pacific (DE Pacific) is a free and open Earth observation "
            "platform hosted by the Pacific Community (SPC) for Pacific Island Countries "
            "and Territories. Using decades of satellite data, these web services provide "
            "decision-ready maps and environmental monitoring products—from cloud-free "
            "imagery and surface water to mangroves, seagrass, coastal elevation, and "
            "vegetation—to support climate resilience, food security, disaster response, "
            "and a safe, prosperous Blue Pacific Continent."
        ),
        "info_url": "https://digitalearthpacific.org",
        "keywords": [
            "Digital Earth Pacific",
            "Pacific Community",
            "SPC",
            "Earth Observation",
            "Open Data",
            "Pacific Islands",
        ],
        "contact_info": {
            "person": "Digital Earth Pacific Team",
            "organisation": "Digital Earth Pacific, Pacific Community (SPC)",
            "position": "",
            "address": {
                "type": "postal",
                "address": "BP D5",
                "city": "Nouméa Cedex",
                "state": "South Province",
                "postcode": "98848",
                "country": "New Caledonia",
            },
            "telephone": "+687 26 20 00",
            "fax": "",
            "email": "dep@spc.int",
        },
        "fees": "None",
        "access_constraints": (
            "Digital Earth Pacific products are freely available as open data under a "
            "Creative Commons Attribution 4.0 International (CC BY 4.0) licence, with "
            "attribution to Digital Earth Pacific / Pacific Community (SPC). Upstream "
            "Copernicus Sentinel and USGS Landsat imagery remains subject to its "
            "original open data terms. Note that alpha and beta products are still "
            "undergoing validation with member countries."
        ),
    },  # END OF global SECTION
    "wms": {
        # Config for WMS service, for all products/layers
        # "s3_aws_zone": "us-west-2",
        "max_width": 512,
        "max_height": 512,
        # Allow the WMS/WMTS GetCapabilities responses to be cached for 1 hour
        "caps_cache_maxage": 60 * 60,
    },  # END OF wms SECTION
    "wcs": {
        # Config for WCS service, for all products/coverages
        "default_geographic_CRS": "EPSG:4326",
        "formats": {
            "GeoTIFF": {
                # "renderer": "datacube_ows.wcs_utils.get_tiff",
                "renderers": {
                    "1": "datacube_ows.wcs1_utils.get_tiff",
                    "2": "datacube_ows.wcs2_utils.get_tiff",
                },
                "mime": "image/geotiff",
                "extension": "tif",
                "multi-time": False,
            },
            "netCDF": {
                # "renderer": "datacube_ows.wcs_utils.get_netcdf",
                "renderers": {
                    "1": "datacube_ows.wcs1_utils.get_netcdf",
                    "2": "datacube_ows.wcs2_utils.get_netcdf",
                },
                "mime": "application/x-netcdf",
                "extension": "nc",
                "multi-time": True,
            },
        },
        "native_format": "GeoTIFF",
    },  # END OF wcs SECTION
    "layers": [
        {
            "title": "Digital Earth Pacific OWS",
            "abstract": (
                "Satellite imagery and environmental monitoring layers produced by "
                "Digital Earth Pacific to help Pacific Island communities, researchers, "
                "and decision-makers track land, coastal, and marine change over time."
            ),
            "layers": [
                # Hierarchical list of layers
                {
                    "title": "Earth Observation",
                    "abstract": """Earth Observation""",
                    "layers": [
                        {
                            "title": "Surface Reflectance",
                            "abstract": """Surface Reflectance""",
                            "layers": [
                                {
                                    "include": "ows_config.surface_reflectance.ows_s2_cfg.layer",
                                    "type": "python",
                                },
                                {
                                    "include": "ows_config.surface_reflectance.ows_landsat_cfg.layer_ls5",
                                    "type": "python",
                                },
                                {
                                    "include": "ows_config.surface_reflectance.ows_landsat_cfg.layer_ls7",
                                    "type": "python",
                                },
                                {
                                    "include": "ows_config.surface_reflectance.ows_landsat_cfg.layer_ls8",
                                    "type": "python",
                                },
                                {
                                    "include": "ows_config.surface_reflectance.ows_landsat_cfg.layer_ls9",
                                    "type": "python",
                                },
                                {
                                    "include": "ows_config.surface_reflectance.ows_landsat_cfg.combined_layer",
                                    "type": "python",
                                },
                            ],
                        },
                        {
                            "title": "Annual Summary Products",
                            "abstract": """Annual Summary Products""",
                            "layers": [
                                {
                                    "include": "ows_config.surface_reflectance.ows_landsat_cfg.dep_ls_geomad",
                                    "type": "python",
                                },
                                {
                                    "include": s2_geomad_include,
                                    "type": "python",
                                },
                                {
                                    "include": "ows_config.radar_backscatter.ows_s1_geomad_cfg.layer",
                                    "type": "python",
                                },
                            ],
                        },
                    ],
                },
                {
                    "title": "Elevation",
                    "abstract": """Elevation Models""",
                    "layers": [
                        {
                            "include": "ows_config.elevation.ows_sdb.layer",
                            "type": "python",
                        },
                        {
                            "include": "ows_config.elevation.ows_intertidal.layer",
                            "type": "python",
                        },
                    ],
                },
                {
                    "title": "Land Cover",
                    "abstract": """Land Cover""",
                    "layers": [
                        {
                            "include": "ows_config.land_cover.ows_landcover.dep_s2s1_mrd_layer",
                            "type": "python",
                        },
                    ],
                },
                {
                    "title": "Surface water",
                    "abstract": """Surface water as measured by the Water Observations from Space (WOfS) algorithm.""",
                    "layers": [
                        {
                            "title": "Surface water",
                            "abstract": """All-time surface water""",
                            "layers": [
                                {
                                    "include": "ows_config.wofs.ows_wofs_alltime_cfg.layer",
                                    "type": "python",
                                },
                            ],
                        },
                        {
                            "title": "Annual surface water",
                            "abstract": """Annual surface water""",
                            "layers": [
                                {
                                    "include": "ows_config.wofs.ows_wofs_annual_cfg.layer",
                                    "type": "python",
                                },
                            ],
                        },
                        {
                            "title": "Daily surface water",
                            "abstract": """Daily surface water""",
                            "layers": [
                                {
                                    "include": "ows_config.wofs.ows_wofl_ls_cfg.layer",
                                    "type": "python",
                                },
                            ],
                        },
                    ],
                },
                {
                    "title": "Vegetation",
                    "abstract": """Vegetation""",
                    "layers": vegetation_layers,
                },
            ],
        },
    ],
}


ows_cfg = _build_ows_cfg(
    s2_geomad_include="ows_config.surface_reflectance.ows_s2_cfg.dep_s2_geomad",
    include_agc=True,
)

ows_cfg_prod = _build_ows_cfg(
    s2_geomad_include="ows_config.surface_reflectance.ows_s2_cfg.dep_s2_geomad_v0",
    include_agc=False,
)
