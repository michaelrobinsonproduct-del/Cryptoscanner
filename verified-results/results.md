# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T21:02:23.886736+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53198260234
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9f3ab5f18835811fd2b4edce8bf2b2139b6f9f62 (atomic ledger/results publication)
**Ledger generation:** 6185 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.822 | 96.135 | 95.637 | +8.88% | -0.91% | 1.50x | 8.7 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1292 | 94.578 | 81.503 | +5.73% | -0.38% | 4.53x | 7.7 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.6362 | 94.070 | 92.419 | +5.56% | -0.35% | 1.34x | 3.0 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 72.45 | 78.241 | 77.638 | +3.53% | +0.10% | 1.01x | 4.1 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.10358 | 73.826 | 80.687 | +6.66% | -0.61% | 0.62x | 7.7 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.76634 | 73.585 | 73.155 | +5.06% | +0.04% | 1.02x | 14.0 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XRP/USD | 0.74637 | 68.532 | 61.464 | +1.03% | -0.14% | 1.78x | 1.5 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ADA/USD | 0.126474 | 64.678 | 62.339 | +1.51% | +0.11% | 1.18x | 6.4 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 9 | STRK/USD | 0.0788 | 63.498 | 63.738 | +2.15% | +0.08% | 0.94x | 3.8 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ZEC/USD | 1019.31 | 60.989 | 59.493 | +0.81% | -0.16% | 1.23x | 2.4 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 60.36 | 59.054 | 61.555 | +1.05% | -0.03% | 0.77x | 1.7 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04235 | 56.016 | 65.121 | +4.39% | -0.12% | 0.15x | 2.4 | 2027-01-01T21:02:15.928145+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.637 | 37.822 | -0.91% | 1.50x |
| 2 | NEAR/USD | 92.419 | 2.6362 | -0.35% | 1.34x |
| 3 | ENA/USD | 81.503 | 0.1292 | -0.38% | 4.53x |
| 4 | USELESS/USD | 80.687 | 0.10358 | -0.61% | 0.62x |
| 5 | HYPE/USD | 77.638 | 72.45 | +0.10% | 1.01x |
| 6 | DGAI/USD | 73.155 | 0.76634 | +0.04% | 1.02x |
| 7 | NIGHT/USD | 65.121 | 0.04235 | -0.12% | 0.15x |
| 8 | STRK/USD | 63.738 | 0.0788 | +0.08% | 0.94x |
| 9 | ADA/USD | 62.339 | 0.126474 | +0.11% | 1.18x |
| 10 | SOL/USD | 61.555 | 60.36 | -0.03% | 0.77x |
| 11 | XRP/USD | 61.464 | 0.74637 | -0.14% | 1.78x |
| 12 | ZEC/USD | 59.493 | 1019.31 | -0.16% | 1.23x |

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

- Persisted scans: 6185; predictions: 60111; observations: 3735549.
- Matured sampled outcomes across 1/6/24/48h: 187140; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1407 (sampled only; not a success-rate estimate).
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

**Writer:** 53198260234 · **Generation:** 6185 · **Legacy run:** 53198260234
**Main quote time:** 2027-01-01T21:02:23.886736+00:00 · **Legacy report time:** 2027-01-01T21:03:10.949728+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 37.822 | 96.13 | -0.91% | 1.50x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD | 0.1292 | 94.58 | -0.38% | 4.53x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 2.6362 | 94.07 | -0.35% | 1.34x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD ⭐ | 72.45 | 78.24 | +0.10% | 1.01x | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | USELESS/USD | 0.10358 | 73.83 | -0.61% | 0.62x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | DGAI/USD | 0.76634 | 73.59 | +0.04% | 1.02x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 7 | XRP/USD | 0.74637 | 68.53 | -0.14% | 1.78x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | ADA/USD | 0.126474 | 64.68 | +0.11% | 1.18x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 9 | STRK/USD | 0.0788 | 63.50 | +0.08% | 0.94x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 10 | ZEC/USD | 1019.31 | 60.99 | -0.16% | 1.23x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 60.36 | 59.05 | -0.03% | 0.77x | WEAK 35/100 | HIGH 68/100 | Watch |
| 12 | NIGHT/USD | 0.04235 | 56.02 | -0.12% | 0.15x | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 72.54 | 90.72 | +0.10% | 1.01x | 11177 | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | QNT/USD | 129.38 | 86.35 | +1.03% | 1.21x | 7190 | STRONG 73/100 | HIGH 68/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
