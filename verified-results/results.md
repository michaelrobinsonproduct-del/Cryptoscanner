# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T16:11:00.579729+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48995265720
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cd642a0ad6754a99328caf55bb4c8c087846d873 (atomic ledger/results publication)
**Ledger generation:** 3916 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 734.98 | 73.683 | 70.981 | +2.52% | -0.08% | 1.31x | 3.3 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 48186.5 | 71.169 | 73.690 | +2.67% | +0.17% | 0.66x | 0.0 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | FLR/USD | 0.004273 | 70.376 | 69.368 | +6.48% | +0.61% | 0.79x | 14.0 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | LTC/USD | 39.45 | 69.342 | 68.036 | +2.04% | +0.10% | 1.08x | 2.5 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78694 | 66.555 | 66.557 | +1.66% | +0.04% | 0.98x | 0.1 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.82706 | 66.481 | 72.647 | +7.69% | -1.16% | 0.96x | 33.8 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1473.51 | 59.542 | 66.905 | +1.71% | +0.03% | 0.25x | 0.1 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 58.12 | 58.138 | 64.281 | +1.45% | +0.10% | 0.33x | 1.7 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.272567 | 57.293 | 49.283 | +1.84% | +0.05% | 1.78x | 2.2 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 7.25072 | 56.775 | 55.595 | +0.32% | +0.11% | 1.06x | 0.4 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5894 | 54.658 | 57.868 | +2.11% | +0.27% | 0.54x | 3.4 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HYPE/USD | 60.22 | 53.992 | 58.137 | +0.69% | -0.08% | 0.63x | 3.3 | 2026-12-12T16:10:52.013616+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 73.690 | 48186.5 | +0.17% | 0.66x |
| 2 | DGAI/USD | 72.647 | 0.82706 | -1.16% | 0.96x |
| 3 | ZEC/USD | 70.981 | 734.98 | -0.08% | 1.31x |
| 4 | FLR/USD | 69.368 | 0.004273 | +0.61% | 0.79x |
| 5 | LTC/USD | 68.036 | 39.45 | +0.10% | 1.08x |
| 6 | ETH/USD | 66.905 | 1473.51 | +0.03% | 0.25x |
| 7 | XRP/USD | 66.557 | 0.78694 | +0.04% | 0.98x |
| 8 | SOL/USD | 64.281 | 58.12 | +0.10% | 0.33x |
| 9 | HYPE/USD | 58.137 | 60.22 | -0.08% | 0.63x |
| 10 | SUI/USD | 57.868 | 0.5894 | +0.27% | 0.54x |
| 11 | LINK/USD | 55.595 | 7.25072 | +0.11% | 1.06x |
| 12 | TRX/USD | 49.283 | 0.272567 | +0.05% | 1.78x |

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

- Persisted scans: 3916; predictions: 37229; observations: 2369801.
- Matured sampled outcomes across 1/6/24/48h: 108042; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 840 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48995265720 · **Generation:** 3916 · **Legacy run:** 48995265720
**Main quote time:** 2026-12-12T16:11:00.579729+00:00 · **Legacy report time:** 2026-12-12T16:11:53.405552+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 734.98 | 73.68 | -0.08% | 1.31x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 48186.5 | 71.17 | +0.17% | 0.66x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 3 | FLR/USD | 0.004273 | 70.38 | +0.61% | 0.79x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 4 | LTC/USD ⭐ | 39.45 | 69.34 | +0.10% | 1.08x | STRONG 70/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD | 0.78694 | 66.56 | +0.04% | 0.98x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 6 | DGAI/USD | 0.82706 | 66.48 | -1.16% | 0.96x | WEAK 28/100 | VERY_HIGH 84/100 | Do nothing |
| 7 | ETH/USD | 1473.51 | 59.54 | +0.03% | 0.25x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 58.12 | 58.14 | +0.10% | 0.33x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD ⭐ | 0.272567 | 57.29 | +0.05% | 1.78x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | LINK/USD | 7.25072 | 56.77 | +0.11% | 1.06x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 11 | SUI/USD | 0.5894 | 54.66 | +0.27% | 0.54x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | HYPE/USD | 60.22 | 53.99 | -0.08% | 0.63x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.45 | 72.07 | +0.10% | 1.08x | 21123 | STRONG 71/100 | HIGH 62/100 | Watch |
| 2 | TRX/USD ⭐ | 0.272571 | 63.31 | +0.05% | 1.78x | 3296 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
