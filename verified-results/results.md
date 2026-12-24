# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T18:42:06.466475+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51644867797
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da70e7f791027433ad154c3ff915b310ef8316e7 (atomic ledger/results publication)
**Ledger generation:** 5301 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 757.72 | 85.621 | 98.615 | +6.46% | -1.29% | 0.34x | 2.8 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | XRP/USD | 0.80398 | 81.097 | 81.798 | +3.84% | -0.32% | 1.09x | 0.1 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 48682.1 | 80.136 | 79.971 | +3.57% | -0.37% | 1.20x | 0.0 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.11131 | 77.505 | 64.878 | +2.27% | -0.47% | 8.02x | 3.6 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002993 | 75.410 | 86.823 | +7.20% | -0.93% | 0.32x | 10.0 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | LIGHTER/USD | 2.44 | 72.662 | 71.444 | +5.77% | +0.29% | 0.98x | 8.2 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 7 | GBP/USD | 1.27968 | 72.471 | 57.596 | +0.38% | -0.03% | 3.94x | 0.2 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1546.68 | 68.163 | 64.644 | +1.45% | -0.51% | 1.60x | 1.0 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VIRTUAL/USD | 0.3289 | 62.896 | 68.316 | +6.10% | +0.49% | 0.21x | 18.2 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | VVV/USD | 33.269 | 61.337 | 70.464 | +2.68% | -0.55% | 0.36x | 6.6 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 60.26 | 61.240 | 67.186 | +1.86% | -0.50% | 0.65x | 1.7 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5752 | 59.376 | 56.697 | +0.37% | -0.57% | 1.55x | 1.7 | 2026-12-24T18:41:57.562823+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.615 | 757.72 | -1.29% | 0.34x |
| 2 | PUMP/USD | 86.823 | 0.002993 | -0.93% | 0.32x |
| 3 | XRP/USD | 81.798 | 0.80398 | -0.32% | 1.09x |
| 4 | XBT/USD | 79.971 | 48682.1 | -0.37% | 1.20x |
| 5 | LIGHTER/USD | 71.444 | 2.44 | +0.29% | 0.98x |
| 6 | VVV/USD | 70.464 | 33.269 | -0.55% | 0.36x |
| 7 | VIRTUAL/USD | 68.316 | 0.3289 | +0.49% | 0.21x |
| 8 | SOL/USD | 67.186 | 60.26 | -0.50% | 0.65x |
| 9 | ALGO/USD | 64.878 | 0.11131 | -0.47% | 8.02x |
| 10 | ETH/USD | 64.644 | 1546.68 | -0.51% | 1.60x |
| 11 | GBP/USD | 57.596 | 1.27968 | -0.03% | 3.94x |
| 12 | SUI/USD | 56.697 | 0.5752 | -0.57% | 1.55x |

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

- Persisted scans: 5301; predictions: 51354; observations: 3201315.
- Matured sampled outcomes across 1/6/24/48h: 152062; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1122 (sampled only; not a success-rate estimate).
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

**Writer:** 51644867797 · **Generation:** 5301 · **Legacy run:** 51644867797
**Main quote time:** 2026-12-24T18:42:06.466475+00:00 · **Legacy report time:** 2026-12-24T18:42:36.380093+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 757.72 | 85.62 | -1.29% | 0.34x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | XRP/USD | 0.80398 | 81.10 | -0.32% | 1.09x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 48682.1 | 80.14 | -0.37% | 1.20x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 4 | ALGO/USD | 0.11131 | 77.50 | -0.47% | 8.02x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | PUMP/USD | 0.002993 | 75.41 | -0.93% | 0.32x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 6 | LIGHTER/USD | 2.44 | 72.66 | +0.29% | 0.98x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 7 | GBP/USD | 1.27968 | 72.47 | -0.03% | 3.94x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1546.68 | 68.16 | -0.51% | 1.60x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 9 | VIRTUAL/USD | 0.3289 | 62.90 | +0.49% | 0.21x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 10 | VVV/USD | 33.269 | 61.34 | -0.55% | 0.36x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 60.26 | 61.24 | -0.50% | 0.65x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | SUI/USD | 0.5752 | 59.38 | -0.57% | 1.55x | MODERATE 50/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
