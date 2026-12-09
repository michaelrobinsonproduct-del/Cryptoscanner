# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T11:54:41.232833+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48295311907
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** af41ae9a2bb020c534e2f225a296bd178aa2531f (atomic ledger/results publication)
**Ledger generation:** 3540 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48533.6 | 70.829 | 73.340 | +2.62% | -0.38% | 0.94x | 0.0 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.327 | 70.093 | 75.167 | +8.49% | -0.40% | 0.69x | 9.2 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.48 | 69.745 | 78.861 | +3.64% | -0.29% | 0.23x | 3.3 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SOL/USD | 60.77 | 67.099 | 66.139 | +1.83% | -0.21% | 1.20x | 3.3 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0487255 | 65.589 | 52.152 | +0.41% | -0.31% | 16.29x | 3.5 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 35.52 | 64.154 | 65.212 | +1.66% | -0.23% | 1.01x | 2.8 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XMR/USD | 351.87 | 62.830 | 60.189 | +1.45% | -0.54% | 1.53x | 10.0 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1442.95 | 61.242 | 62.106 | +1.02% | -0.32% | 1.07x | 0.1 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79583 | 56.150 | 60.996 | +0.93% | -0.18% | 0.61x | 1.0 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 449.96 | 55.882 | 40.982 | +0.90% | -0.02% | 3.32x | 4.2 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ADA/USD | 0.128314 | 50.771 | 54.601 | +0.62% | -0.25% | 0.74x | 3.7 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3756.6 | 50.740 | 35.993 | +0.69% | -0.05% | 3.57x | 0.5 | 2026-12-09T11:54:32.944771+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.861 | 61.48 | -0.29% | 0.23x |
| 2 | ANTS/USD | 75.167 | 0.327 | -0.40% | 0.69x |
| 3 | XBT/USD | 73.340 | 48533.6 | -0.38% | 0.94x |
| 4 | SOL/USD | 66.139 | 60.77 | -0.21% | 1.20x |
| 5 | LTC/USD | 65.212 | 35.52 | -0.23% | 1.01x |
| 6 | ETH/USD | 62.106 | 1442.95 | -0.32% | 1.07x |
| 7 | XRP/USD | 60.996 | 0.79583 | -0.18% | 0.61x |
| 8 | XMR/USD | 60.189 | 351.87 | -0.54% | 1.53x |
| 9 | ADA/USD | 54.601 | 0.128314 | -0.25% | 0.74x |
| 10 | XDG/USD | 52.152 | 0.0487255 | -0.31% | 16.29x |
| 11 | BNB/USD | 40.982 | 449.96 | -0.02% | 3.32x |
| 12 | XAUT/USD | 35.993 | 3756.6 | -0.05% | 3.57x |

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

- Persisted scans: 3540; predictions: 33208; observations: 2145519.
- Matured sampled outcomes across 1/6/24/48h: 93486; gap abstentions: 35953. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48295311907 · **Generation:** 3540 · **Legacy run:** 48295311907
**Main quote time:** 2026-12-09T11:54:41.232833+00:00 · **Legacy report time:** 2026-12-09T11:55:19.500948+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48533.6 | 70.83 | -0.38% | 0.94x | WEAK 40/100 | HIGH 68/100 | Watch |
| 2 | ANTS/USD | 0.327 | 70.09 | -0.40% | 0.69x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 3 | HYPE/USD | 61.48 | 69.75 | -0.29% | 0.23x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | SOL/USD | 60.77 | 67.10 | -0.21% | 1.20x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | XDG/USD | 0.0487255 | 65.59 | -0.31% | 16.29x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 35.52 | 64.15 | -0.23% | 1.01x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | XMR/USD ⭐ | 351.87 | 62.83 | -0.54% | 1.53x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1442.95 | 61.24 | -0.32% | 1.07x | WEAK 41/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.79583 | 56.15 | -0.18% | 0.61x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD | 449.96 | 55.88 | -0.02% | 3.32x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | ADA/USD | 0.128314 | 50.77 | -0.25% | 0.74x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XAUT/USD | 3756.6 | 50.74 | -0.05% | 3.57x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 352.09 | 58.02 | +0.33% | 1.45x | 8765 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
