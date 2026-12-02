# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T11:43:18.983576+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46873370324
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ae2ecccb91a234c9caec3a427dd7efd8a5e91045 (atomic ledger/results publication)
**Ledger generation:** 2723 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.07747 | 81.890 | 55.256 | +3.28% | +2.33% | 11.04x | 5.2 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | STRONG 96/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | QNT/USD | 149.02 | 73.304 | 64.447 | +3.92% | -0.01% | 1.89x | 3.4 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0589414 | 67.480 | 54.908 | +0.44% | -0.09% | 2.30x | 0.2 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRX/USD | 0.293868 | 64.281 | 52.532 | +1.94% | +0.12% | 2.11x | 0.0 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | MON/USD | 0.0094 | 62.285 | 77.330 | +9.05% | -1.98% | 0.49x | 21.3 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | WEAK 26/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | PIEVERSE/USD | 2.9971 | 62.140 | 63.118 | +5.59% | -3.20% | 15.46x | 35.0 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 7 | SUI/USD | 0.6701 | 60.292 | 54.726 | +0.42% | -0.09% | 1.60x | 1.5 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1675.23 | 58.510 | 60.691 | +0.82% | -0.03% | 0.79x | 0.1 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | LINK/USD | 8.95893 | 56.511 | 55.928 | +0.60% | +0.06% | 1.03x | 2.9 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XAUT/USD | 3625.4 | 54.580 | 39.539 | +1.01% | +0.01% | 5.46x | 0.6 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XBT/USD | 59815.6 | 53.304 | 57.096 | +0.30% | +0.00% | 0.62x | 0.0 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SPX/USD | 0.2777 | 26.960 | 28.772 | +0.43% | +0.04% | 0.80x | 10.8 | 2026-12-02T11:43:12.539018+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.330 | 0.0094 | -1.98% | 0.49x |
| 2 | QNT/USD | 64.447 | 149.02 | -0.01% | 1.89x |
| 3 | PIEVERSE/USD | 63.118 | 2.9971 | -3.20% | 15.46x |
| 4 | ETH/USD | 60.691 | 1675.23 | -0.03% | 0.79x |
| 5 | XBT/USD | 57.096 | 59815.6 | +0.00% | 0.62x |
| 6 | LINK/USD | 55.928 | 8.95893 | +0.06% | 1.03x |
| 7 | CC/USD | 55.256 | 0.07747 | +2.33% | 11.04x |
| 8 | XDG/USD | 54.908 | 0.0589414 | -0.09% | 2.30x |
| 9 | SUI/USD | 54.726 | 0.6701 | -0.09% | 1.60x |
| 10 | TRX/USD | 52.532 | 0.293868 | +0.12% | 2.11x |
| 11 | XAUT/USD | 39.539 | 3625.4 | +0.01% | 5.46x |
| 12 | SPX/USD | 28.772 | 0.2777 | +0.04% | 0.80x |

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

- Persisted scans: 2723; predictions: 24742; observations: 1651089.
- Matured sampled outcomes across 1/6/24/48h: 67662; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 305 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46873370324 · **Generation:** 2723 · **Legacy run:** 46873370324
**Main quote time:** 2026-12-02T11:43:18.983576+00:00 · **Legacy report time:** 2026-12-02T11:44:31.459843+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07747 | 81.89 | +2.33% | 11.04x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | QNT/USD | 149.02 | 73.30 | -0.01% | 1.89x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0589414 | 67.48 | -0.09% | 2.30x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | TRX/USD ⭐ | 0.293868 | 64.28 | +0.12% | 2.11x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | MON/USD | 0.0094 | 62.29 | -1.98% | 0.49x | WEAK 26/100 | EXTREME 92/100 | Do nothing |
| 6 | PIEVERSE/USD | 2.9971 | 62.14 | -3.20% | 15.46x | MODERATE 46/100 | VERY_HIGH 77/100 | Do nothing |
| 7 | SUI/USD | 0.6701 | 60.29 | -0.09% | 1.60x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1675.23 | 58.51 | -0.03% | 0.79x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | LINK/USD ⭐ | 8.95893 | 56.51 | +0.06% | 1.03x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | XAUT/USD | 3625.4 | 54.58 | +0.01% | 5.46x | STRONG 72/100 | HIGH 60/100 | Watch |
| 11 | XBT/USD | 59815.6 | 53.30 | +0.00% | 0.62x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | SPX/USD | 0.2777 | 26.96 | +0.04% | 0.80x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07754 | 92.81 | +2.33% | 11.04x | 4626 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | TRX/USD ⭐ | 0.293868 | 70.40 | +0.12% | 2.11x | 4884 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD ⭐ | 8.95864 | 52.76 | +0.06% | 1.03x | 6255 | MODERATE 61/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD, TRX/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
