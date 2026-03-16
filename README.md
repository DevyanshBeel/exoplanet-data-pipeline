# JWST/HST Exoplanet Atmosphere Pipeline

## What This Is

A personal research pipeline to automate spectral data ingestion from NASA's MAST archive,
with the eventual goal of doing transit spectroscopy analysis on exoplanet atmospheres.
The idea is to pull JWST and HST observations programmatically instead of clicking through
the MAST portal every time, then build up a workflow to extract transmission spectra.

**Current status:** Establishing the ingestion pipeline and doing a literature review on
baseline atmospheric models. Nothing here is production-ready — this is very much day-one
exploratory code.

---

## Project Layout

```
.
├── requirements.txt
├── README.md
└── src/
    └── fetch_mast_data.py   # starting point, just querying MAST for now
```

---

## Setup

```bash
pip install -r requirements.txt
```

Python 3.10+ should be fine. Haven't tested anything below that.

---

## Running It

```bash
cd src
python fetch_mast_data.py
```

It will query MAST for WASP-39b observations and dump the results table to a CSV.
Expect some noisy output from astroquery — that seems normal.

---

## Current Reading List

Working through these before I start touching the actual spectra. Need to understand
what I'm even looking at before writing reduction code.

---

**Sing et al. (2016)** — *A continuum from clear to cloudy hot-Jupiter exoplanets without
primordial water depletion* — Nature, 529, 59–62

> Reading this first because it's one of the most cited comparative studies using HST/WFC3
> transmission spectra. Need to understand how they handled transit depth variations across
> different instruments before I try to stitch together JWST + HST data myself.

---

**Seager & Sasselov (2000)** — *Theoretical Transmission Spectra during Extrasolar Giant
Planet Transits* — ApJ, 537, 916–921

> This is basically the foundational theory paper for what a transmission spectrum is
> supposed to look like. Feels important to read the original derivation rather than just
> taking the textbook version for granted.

---

**Madhusudhan (2018)** — *Atmospheric Retrieval of Exoplanets* — in *Handbook of Exoplanets*,
Springer

> Need the retrieval framework overview before I start thinking about what atmospheric
> parameters I'd even want to fit for. Madhusudhan seems to be the go-to reference everyone
> cites in the methods sections I've been reading.

---

## Rough Next Steps

- [ ] Get the MAST query actually filtering by instrument (NIRSpec vs WFC3)
- [ ] Figure out which FITS extensions hold the actual 1D spectra
- [ ] Start a separate notebook for exploratory data analysis once downloads work
- [ ] Look into `specutils` for spectrum handling

---

## Notes

This started as a side project alongside my thesis work. The long-term goal is
to have a reproducible pipeline I can point at any target and get a clean transmission
spectrum out the other end — but that's a long way off. Right now I just want to
understand the data format.
