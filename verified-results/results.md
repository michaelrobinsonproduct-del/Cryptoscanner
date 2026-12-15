# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T23:49:18.670368+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49676715145
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 22ddb1918a0fe38c865527e8e97e1ab34c4f34c1 (atomic ledger/results publication)
**Ledger generation:** 4310 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09958 | 111.132 | 95.480 | +9.43% | +0.13% | 2.70x | 9.0 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 40.8 | 96.293 | 73.580 | +3.00% | +1.54% | 8.10x | 4.9 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 22.986 | 89.690 | 90.176 | +6.81% | +0.22% | 0.84x | 7.0 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.09 | 80.629 | 67.639 | +1.92% | -0.40% | 3.07x | 1.6 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.07264 | 77.235 | 63.196 | +3.85% | -0.19% | 3.36x | 6.9 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.5891 | 74.133 | 80.512 | +9.27% | -0.51% | 0.62x | 0.6 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | FARTCOIN/USD | 0.05799 | 71.417 | 76.763 | +6.38% | -0.63% | 0.78x | 13.8 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | LINK/USD | 6.93185 | 69.157 | 57.710 | +0.61% | -0.71% | 8.18x | 1.3 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03472 | 63.666 | 48.810 | +0.90% | -0.03% | 3.06x | 2.9 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ADA/USD | 0.11966 | 60.771 | 52.758 | +1.66% | -0.26% | 1.93x | 5.8 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 11 | QNT/USD | 113.85 | 59.793 | 56.388 | +2.39% | -0.18% | 1.43x | 6.2 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DRV/USD | 0.30765 | 59.458 | 67.409 | +7.91% | -0.30% | 0.36x | 19.2 | 2026-12-15T23:49:10.647012+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.480 | 0.09958 | +0.13% | 2.70x |
| 2 | VVV/USD | 90.176 | 22.986 | +0.22% | 0.84x |
| 3 | PEARL/USD | 80.512 | 1.5891 | -0.51% | 0.62x |
| 4 | FARTCOIN/USD | 76.763 | 0.05799 | -0.63% | 0.78x |
| 5 | LTC/USD | 73.580 | 40.8 | +1.54% | 8.10x |
| 6 | HYPE/USD | 67.639 | 62.09 | -0.40% | 3.07x |
| 7 | DRV/USD | 67.409 | 0.30765 | -0.30% | 0.36x |
| 8 | CC/USD | 63.196 | 0.07264 | -0.19% | 3.36x |
| 9 | LINK/USD | 57.710 | 6.93185 | -0.71% | 8.18x |
| 10 | QNT/USD | 56.388 | 113.85 | -0.18% | 1.43x |
| 11 | ADA/USD | 52.758 | 0.11966 | -0.26% | 1.93x |
| 12 | NIGHT/USD | 48.810 | 0.03472 | -0.03% | 3.06x |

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

- Persisted scans: 4310; predictions: 41632; observations: 2606187.
- Matured sampled outcomes across 1/6/24/48h: 122921; gap abstentions: 38628. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49676715145 · **Generation:** 4310 · **Legacy run:** 49676715145
**Main quote time:** 2026-12-15T23:49:18.670368+00:00 · **Legacy report time:** 2026-12-15T23:49:48.963935+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09958 | 111.13 | +0.13% | 2.70x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 40.8 | 96.29 | +1.54% | 8.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 22.986 | 89.69 | +0.22% | 0.84x | STRONG 75/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD | 62.09 | 80.63 | -0.40% | 3.07x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.07264 | 77.23 | -0.19% | 3.36x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | PEARL/USD | 1.5891 | 74.13 | -0.51% | 0.62x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 7 | FARTCOIN/USD | 0.05799 | 71.42 | -0.63% | 0.78x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 8 | LINK/USD | 6.93185 | 69.16 | -0.71% | 8.18x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | NIGHT/USD | 0.03472 | 63.67 | -0.03% | 3.06x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 10 | ADA/USD | 0.11966 | 60.77 | -0.26% | 1.93x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 11 | QNT/USD | 113.85 | 59.79 | -0.18% | 1.43x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 12 | DRV/USD | 0.30765 | 59.46 | -0.30% | 0.36x | WEAK 30/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09952 | 92.21 | +0.13% | 2.70x | 13545 | STRONG 96/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD ⭐ | 40.8 | 90.87 | +1.54% | 8.10x | 18138 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
