# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T12:04:02.980863+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48296968933
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f53e5a8afefd232054778ced825d467d8ac9a742 (atomic ledger/results publication)
**Ledger generation:** 3541 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BLESS/USD | 0.017177 | 72.460 | 58.891 | +8.32% | +2.17% | 1.27x | 40.2 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ETH/USD | 1441.44 | 71.217 | 61.366 | +0.91% | -0.16% | 2.06x | 0.1 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 48588.2 | 70.785 | 73.922 | +2.74% | +0.04% | 0.66x | 0.5 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.4 | 70.711 | 77.917 | +3.51% | +0.23% | 0.17x | 3.3 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.07852 | 68.743 | 78.448 | +11.61% | -1.24% | 0.65x | 30.6 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | WEAK 29/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | ANTS/USD | 0.324 | 67.101 | 75.123 | +7.50% | -0.37% | 0.38x | 9.3 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0486828 | 66.331 | 51.902 | +0.33% | -0.11% | 2.52x | 4.8 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 35.54 | 64.898 | 64.205 | +1.72% | -0.06% | 1.10x | 5.6 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ADA/USD | 0.128314 | 59.110 | 53.555 | +0.62% | -0.27% | 1.69x | 5.8 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 60.68 | 57.966 | 65.905 | +1.68% | -0.13% | 0.27x | 1.6 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.79563 | 56.665 | 60.567 | +0.90% | -0.17% | 0.69x | 1.5 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XMR/USD | 351.16 | 56.439 | 59.816 | +1.25% | +0.27% | 0.53x | 7.7 | 2026-12-09T12:03:55.790828+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 78.448 | 0.07852 | -1.24% | 0.65x |
| 2 | HYPE/USD | 77.917 | 61.4 | +0.23% | 0.17x |
| 3 | ANTS/USD | 75.123 | 0.324 | -0.37% | 0.38x |
| 4 | XBT/USD | 73.922 | 48588.2 | +0.04% | 0.66x |
| 5 | SOL/USD | 65.905 | 60.68 | -0.13% | 0.27x |
| 6 | LTC/USD | 64.205 | 35.54 | -0.06% | 1.10x |
| 7 | ETH/USD | 61.366 | 1441.44 | -0.16% | 2.06x |
| 8 | XRP/USD | 60.567 | 0.79563 | -0.17% | 0.69x |
| 9 | XMR/USD | 59.816 | 351.16 | +0.27% | 0.53x |
| 10 | BLESS/USD | 58.891 | 0.017177 | +2.17% | 1.27x |
| 11 | ADA/USD | 53.555 | 0.128314 | -0.27% | 1.69x |
| 12 | XDG/USD | 51.902 | 0.0486828 | -0.11% | 2.52x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 3541; predictions: 33220; observations: 2146116.
- Matured sampled outcomes across 1/6/24/48h: 93505; gap abstentions: 35953. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48296968933 · **Generation:** 3541 · **Legacy run:** 48296968933
**Main quote time:** 2026-12-09T12:04:02.980863+00:00 · **Legacy report time:** 2026-12-09T12:04:32.854377+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD ⭐ | 0.017177 | 72.46 | +2.17% | 1.27x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 2 | ETH/USD | 1441.44 | 71.22 | -0.16% | 2.06x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 48588.2 | 70.78 | +0.04% | 0.66x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD | 61.4 | 70.71 | +0.23% | 0.17x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRUST/USD | 0.07852 | 68.74 | -1.24% | 0.65x | WEAK 29/100 | EXTREME 92/100 | Do nothing |
| 6 | ANTS/USD | 0.324 | 67.10 | -0.37% | 0.38x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 7 | XDG/USD | 0.0486828 | 66.33 | -0.11% | 2.52x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD | 35.54 | 64.90 | -0.06% | 1.10x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | ADA/USD | 0.128314 | 59.11 | -0.27% | 1.69x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 60.68 | 57.97 | -0.13% | 0.27x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XRP/USD | 0.79563 | 56.67 | -0.17% | 0.69x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XMR/USD | 351.16 | 56.44 | +0.27% | 0.53x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD ⭐ | 0.017201 | 74.20 | +2.17% | 1.27x | 1944 | MODERATE 67/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** BLESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
