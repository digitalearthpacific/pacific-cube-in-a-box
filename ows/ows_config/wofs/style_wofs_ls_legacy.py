# Legacy WOfS styles using the custom rainbow colour scheme
from ows_config.common.ows_legend_cfg import legend_idx_percentage_by_10
from ows_config.wofs.style_wofs_ls import _single_band_style

RAMP_LEGACY_ANNUAL_FREQ = [
    {"value": 0.0, "color": "#000000", "alpha": 0.0},
    {"value": 0.02, "color": "#000000", "alpha": 0.0},
    {"value": 0.05, "color": "#8e0101", "alpha": 0.25},
    {"value": 0.1, "color": "#cf2200", "alpha": 0.75},
    {"value": 0.2, "color": "#e38400"},
    {"value": 0.3, "color": "#e3df00"},
    {"value": 0.4, "color": "#a6e300"},
    {"value": 0.5, "color": "#00e32d"},
    {"value": 0.6, "color": "#00e3c8"},
    {"value": 0.7, "color": "#0097e3"},
    {"value": 0.8, "color": "#005fe3"},
    {"value": 0.9, "color": "#000fe3"},
    {"value": 1.0, "color": "#5700e3"},
]

RAMP_LEGACY_ALLTIME_FREQ = [
    {"value": 0.0, "color": "#000000", "alpha": 0.0},
    {"value": 0.002, "color": "#000000", "alpha": 0.0},
    {"value": 0.005, "color": "#8e0101", "alpha": 0.25},
    {"value": 0.01, "color": "#cf2200", "alpha": 0.75},
    {"value": 0.02, "color": "#e38400"},
    {"value": 0.05, "color": "#e3df00"},
    {"value": 0.1, "color": "#a6e300"},
    {"value": 0.2, "color": "#62e300"},
    {"value": 0.3, "color": "#00e32d"},
    {"value": 0.4, "color": "#00e384"},
    {"value": 0.5, "color": "#00e3c8"},
    {"value": 0.6, "color": "#00c5e3"},
    {"value": 0.7, "color": "#0097e3"},
    {"value": 0.8, "color": "#005fe3"},
    {"value": 0.9, "color": "#000fe3"},
    {"value": 1.0, "color": "#5700e3"},
]

LEGEND_LEGACY_ALLTIME = {
    "show_legend": True,
    "url": {
        "en": "https://deafrica-services.s3.af-south-1.amazonaws.com/wofs_ls_summary_alltime/wofs_full_summary_legend.png",
    },
}

# wofs_ls_summary_annual styles
legacy_style_wofs_summary_annual_frequency_masked = _single_band_style(
    "legacy_wofs_summary_annual_frequency_masked",
    " Water frequency, ocean masked (legacy colourmap)",
    "WOfS summary showing the frequency of water, with oceans masked",
    "frequency_masked",
    RAMP_LEGACY_ANNUAL_FREQ,
    legend_idx_percentage_by_10,
    include_in_feature_info=False,
)

legacy_style_wofs_summary_annual_frequency = _single_band_style(
    "legacy_wofs_summary_annual_frequency",
    " Water frequency (legacy colourmap)",
    "WOfS summary showing the frequency of water",
    "frequency",
    RAMP_LEGACY_ANNUAL_FREQ,
    legend_idx_percentage_by_10,
    include_in_feature_info=False,
)

# wofs_ls_summary_alltime legacy styles
legacy_style_wofs_summary_alltime_frequency_masked = _single_band_style(
    "legacy_wofs_summary_alltime_frequency_masked",
    " Water frequency, ocean masked (legacy colourmap)",
    "WOfS summary showing the frequency of water, with oceans masked",
    "frequency_masked",
    RAMP_LEGACY_ALLTIME_FREQ,
    LEGEND_LEGACY_ALLTIME,
)

legacy_style_wofs_summary_alltime_frequency = _single_band_style(
    "legacy_wofs_summary_alltime_frequency",
    " Water frequency (legacy colourmap)",
    "WOfS summary showing the frequency of water",
    "frequency",
    RAMP_LEGACY_ALLTIME_FREQ,
    LEGEND_LEGACY_ALLTIME,
)
