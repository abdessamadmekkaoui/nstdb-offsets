# nstdb-offsets

Code and results for the paper **"Constant offsets in the MIT-BIH Noise Stress Test records inflate ECG denoising gains by up to 11 dB: origin, measurement and correction"** (A. Mekkaoui, M. H. El Yousfi Alaoui, A. Makhir).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24399494.svg)](https://doi.org/10.5281/zenodo.24399494)

## The finding in one paragraph

The WFDB program `nst` makes the noise stress test records of the MIT-BIH Noise Stress Test Database (NSTDB): it adds
a noise record to a clean ECG in 2-minute segments, switched on and off from minute 5. To keep its output free of
jumps at each switch, nst adds a continuity term and **holds it constant for the whole next segment**. The records it
makes therefore carry a constant offset in every segment. On the first ECG channel, these offsets account for **85-92 % of the added noise variance**.
Any denoising method that removes the band below 0.5 Hz removes them at no cost, and its SNR improvement rises by **about 8 dB (em) to 11 dB (ma)**. On the second channel the effect is smaller (about 5 to 7 dB). On the 12 published records (118e24 ... 119e_6), a band-pass filter gains +10.0 dB on average as published and +1.9 dB once the offsets are removed.

## Repository layout

| Path | Content |
|---|---|
| `scripts/common.py` | data paths, independent WFDB format 212/16 reader, nst noise model, offset fit, metric, methods |
| `scripts/download_data.py` | downloads NSTDB and the MIT-BIH Arrhythmia Database from PhysioNet into `data/` |
| `scripts/s01_published_records.py` | step 1: the offsets in the 12 published records (two independent readers) |
| `scripts/s02_nst_replay.py` | step 2: nst re-implemented from `app/nst.c`; with the gains printed by nst it reproduces every sample of the 12 records in both channels, except the very last one |
| `scripts/s02b_nst_official.py` | step 2b: runs the **official** nst program (not included) with the commands of the original script `nstdbgen-` and compares the 12 records byte for byte |
| `scripts/s03_inflation_48_records.py` | step 3: inflation of the SNR improvement, 48 records x em/ma/bw x 24/12/0 dB, 4 methods |
| `scripts/s04_published_bandpass_gain.py` | step 4: band-pass gain on the published records, with and without offsets |
| `scripts/s05_sensors2026_reproduction.py` | step 5: re-run of the study of Hanzala et al., *Sensors* 2026: evaluation protocol, pre-filter alone and complete wavelet chain, with the settings of their supplementary file S1 |
| `scripts/s06_second_channel.py` | step 6: offsets and inflation on the second ECG channel of the 48 records |
| `scripts/remove_offsets.py` | **tool**: removes the per-segment offsets from a record made by nst |
| `scripts/make_figures.py` | figures 1-3 of the paper |
| `results/` | outputs of steps 1-6 (Markdown and CSV) and the literature survey |
| `figures/` | figures 1-3 (`p5_fig*.pdf` and `.png`) |

## How to reproduce

Python 3.10 or newer.

```bash
pip install -r requirements.txt
cd scripts
python download_data.py                 # about 110 MB from PhysioNet into ../data
python s01_published_records.py         # seconds
python s02_nst_replay.py                # about 1 minute
python s02b_nst_official.py --nst /path/to/nst   # needs nst and sigamp of the WFDB Software Package 10.7.0

python s03_inflation_48_records.py 8    # 8 processes; tens of minutes
python s04_published_bandpass_gain.py
python s05_sensors2026_reproduction.py
python s06_second_channel.py 8          # 8 processes; tens of minutes
python make_figures.py
```

If you already have the databases, point to them instead of downloading:
`NSTDB_DIR=/path/to/nstdb MITDB_DIR=/path/to/mitdb python s01_published_records.py`
(on Windows PowerShell: `$env:NSTDB_DIR='...'; $env:MITDB_DIR='...'`).

## Removing the offsets from your own test data

```bash
cd scripts
python remove_offsets.py --all-published --out ../results/offsets_removed          # the 12 published records
python remove_offsets.py --noisy ../data/nstdb/118e06 --clean ../data/mitdb/118 --noise ../data/nstdb/em --out out_dir
```

For each 2-minute segment from 5:00 the tool fits `(noisy - clean) = a * noise + c` by least squares and subtracts
`c`. The output is a WFDB record (`<name>_nooff`) written with ADC zero 0, which also undoes the constant -5.12 mV
header shift of the published records. Use `--start` and `--seg` if your nst protocol differs from the default.

**Recommendation for benchmarks:** add the NSTDB noise records directly (continuous, or random segments scaled by a
constant). When the published records or nst must be used, remove one constant per segment and report results both
with and without the offsets.

## Methods scored (step 3)

| Key | Method |
|---|---|
| KA | linear-phase FIR band-pass 0.5-150 Hz, Kaiser window (beta for 50 dB), 1057 taps, delay compensated |
| HP | causal 2nd-order Butterworth high-pass, 0.5 Hz |
| MED | two-stage median baseline removal (200 ms, then 600 ms) |
| DWT | db4 wavelet, 4 levels, soft SURE threshold per band in blocks of 2048 samples; keeps the approximation band |

Score = SNR improvement against the clean reference (MIT-BIH record with two-stage median baseline removed and 60 /
120 Hz notches), means removed, from 5:00 to 10 s before the end. The noise gain follows a simplified form of nst's SNR
rule (median QRS amplitude and mean 1-s noise variance, where nst uses 5 % trimmed means); for the three baseline-removal methods, the inflation does not depend on the level for em and ma, and for bw it varies by less than 0.7 dB. The two-stage median filter also builds the clean reference, so its absolute score is favoured.

## Changes

- **1.2.0**: exact replay with the printed gains (step 2), official rebuild script (step 2b), second ECG channel
  (step 6), complete re-run of a published study (step 5), two studies added to the survey (47 classified), vector figures, corrected text.
- **1.1.0**: version of 21 November 2026.

## Data and licences

- Data are **not** included. They come from PhysioNet: MIT-BIH Noise Stress Test Database 1.0.0
  (doi:10.13026/C2HS3T) and MIT-BIH Arrhythmia Database 1.0.0 (doi:10.13026/C2F305), Open Data Commons Attribution
  License v1.0. Please cite Moody, Muldrow and Mark (1984) and Goldberger et al. (2000) as PhysioNet asks.
- Code: MIT licence. Results and figures: CC BY 4.0. See `LICENSE`.

## How to cite

See `CITATION.cff` (GitHub shows a "Cite this repository" button). Please cite the paper and the Zenodo archive:

Mekkaoui A, El Yousfi Alaoui MH, Makhir A. nstdb-offsets: per-segment offsets in MIT-BIH Noise Stress Test records and their
effect on ECG denoising scores. Zenodo, 2026. doi:[10.5281/zenodo.24399494](https://doi.org/10.5281/zenodo.24399494)
(all versions; v1.0.0 = doi:10.5281/zenodo.24399495).
