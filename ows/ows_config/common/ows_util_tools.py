import numpy  # pylint: disable=import-error
from datacube_ows.band_utils import band_modulator, scalable


def mask_by_nan(data, band):
    return ~numpy.isnan(data[band])


def mask_by_emad_nan(data, band):
    return ~numpy.isnan(data["emad"])


@band_modulator
@scalable
def single_band_arcsec_scaled(data, band, scale=1.0, band_mapper=None):
    if band_mapper:
        band = band_mapper(band)
    d = data[band] * scale
    return numpy.arccos(1 / (d + 1))
