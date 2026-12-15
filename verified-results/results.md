# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T15:48:44.131272+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49579898441
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d521ae08e61b76a4618537fe8d5030eb8c12b7ae (atomic ledger/results publication)
**Ledger generation:** 4263 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10064 | 117.388 | 96.519 | +10.59% | +1.55% | 2.31x | 7.0 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00772 | 89.854 | 70.896 | +6.19% | +0.79% | 2.84x | 25.9 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | PEARL/USD | 1.557 | 83.153 | 71.036 | +7.06% | -0.58% | 3.12x | 20.6 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | QNT/USD | 115.02 | 73.918 | 69.135 | +3.44% | +0.02% | 1.47x | 5.2 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ADA/USD | 0.120183 | 70.996 | 58.531 | +2.11% | +0.05% | 2.22x | 7.3 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1427 | 69.784 | 69.046 | +6.41% | +0.14% | 1.00x | 14.0 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | HYPE/USD | 61.47 | 62.016 | 58.880 | +0.90% | +0.47% | 1.08x | 4.9 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SAPIEN/USD | 0.04135 | 61.055 | 69.323 | +7.63% | -1.52% | 0.94x | 14.5 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | WEAK 31/100 | EXTREME 90/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.03464 | 56.585 | 53.313 | +0.67% | -0.40% | 1.53x | 2.9 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CC/USD | 0.07259 | 56.427 | 62.397 | +3.77% | -0.01% | 0.41x | 6.9 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | INJ/USD | 4.751 | 55.212 | 58.298 | +2.77% | +0.15% | 0.62x | 4.2 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 6.94071 | 54.086 | 57.621 | +0.74% | -0.06% | 0.68x | 5.1 | 2026-12-15T15:48:34.834046+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.519 | 0.10064 | +1.55% | 2.31x |
| 2 | PEARL/USD | 71.036 | 1.557 | -0.58% | 3.12x |
| 3 | MON/USD | 70.896 | 0.00772 | +0.79% | 2.84x |
| 4 | SAPIEN/USD | 69.323 | 0.04135 | -1.52% | 0.94x |
| 5 | QNT/USD | 69.135 | 115.02 | +0.02% | 1.47x |
| 6 | PONS/USD | 69.046 | 0.1427 | +0.14% | 1.00x |
| 7 | CC/USD | 62.397 | 0.07259 | -0.01% | 0.41x |
| 8 | HYPE/USD | 58.880 | 61.47 | +0.47% | 1.08x |
| 9 | ADA/USD | 58.531 | 0.120183 | +0.05% | 2.22x |
| 10 | INJ/USD | 58.298 | 4.751 | +0.15% | 0.62x |
| 11 | LINK/USD | 57.621 | 6.94071 | -0.06% | 0.68x |
| 12 | NIGHT/USD | 53.313 | 0.03464 | -0.40% | 1.53x |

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

- Persisted scans: 4263; predictions: 41068; observations: 2578243.
- Matured sampled outcomes across 1/6/24/48h: 121841; gap abstentions: 37787. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49579898441 · **Generation:** 4263 · **Legacy run:** 49579898441
**Main quote time:** 2026-12-15T15:48:44.131272+00:00 · **Legacy report time:** 2026-12-15T15:49:20.166625+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10064 | 117.39 | +1.55% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00772 | 89.85 | +0.79% | 2.84x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | PEARL/USD | 1.557 | 83.15 | -0.58% | 3.12x | MODERATE 62/100 | VERY_HIGH 78/100 | Watch |
| 4 | QNT/USD | 115.02 | 73.92 | +0.02% | 1.47x | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | ADA/USD | 0.120183 | 71.00 | +0.05% | 2.22x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | PONS/USD ⭐ | 0.1427 | 69.78 | +0.14% | 1.00x | MODERATE 65/100 | VERY_HIGH 80/100 | Watch |
| 7 | HYPE/USD | 61.47 | 62.02 | +0.47% | 1.08x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 8 | SAPIEN/USD | 0.04135 | 61.06 | -1.52% | 0.94x | WEAK 31/100 | EXTREME 90/100 | Do nothing |
| 9 | NIGHT/USD | 0.03464 | 56.58 | -0.40% | 1.53x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 10 | CC/USD | 0.07259 | 56.43 | -0.01% | 0.41x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | INJ/USD | 4.751 | 55.21 | +0.15% | 0.62x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 6.94071 | 54.09 | -0.06% | 0.68x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10028 | 94.89 | +1.55% | 2.31x | 12115 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00772 | 86.07 | +0.79% | 2.84x | 7248 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 3 | USELESS/USD | 0.08564 | 81.49 | +0.14% | 6.54x | 3253 | STRONG 81/100 | HIGH 66/100 | Watch |
| 4 | STRK/USD | 0.04346 | 71.31 | +2.31% | 1.28x | 9816 | MODERATE 56/100 | HIGH 67/100 | Watch |
| 5 | PONS/USD ⭐ | 0.1432 | 71.14 | +0.14% | 1.00x | 3696 | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |
| 6 | FHE/USD | 0.01977 | 61.78 | +0.25% | 1.54x | 1206 | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ALGO/USD, MON/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
