# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T03:13:42.841841+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50960506379
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a1523b89e4dd65139aeb5f78271e57e5dfc48d3f (atomic ledger/results publication)
**Ledger generation:** 4962 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 625 | 88.580 | 70.627 | +2.59% | +0.59% | 3.97x | 5.0 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 30.061 | 86.579 | 73.091 | +3.27% | -0.30% | 2.59x | 9.7 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15425 | 71.193 | 79.661 | +4.45% | -0.98% | 0.64x | 13.0 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | XBT/USD | 45701.1 | 68.293 | 65.930 | +1.56% | +0.29% | 1.09x | 0.0 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ADA/USD | 0.12674 | 67.638 | 51.542 | +0.70% | +0.22% | 2.70x | 3.6 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.757 | 63.269 | 57.536 | +0.45% | +0.16% | 1.49x | 1.2 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1512.19 | 62.196 | 67.315 | +1.78% | +0.42% | 0.28x | 0.3 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 58.2 | 60.233 | 56.918 | +0.40% | +0.42% | 1.12x | 1.7 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.38 | 58.399 | 56.491 | +0.32% | +0.18% | 1.10x | 1.5 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.562 | 58.202 | 57.616 | +0.50% | +0.30% | 0.91x | 1.8 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0480625 | 57.143 | 45.337 | +0.77% | +0.29% | 2.03x | 1.8 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.09729 | 55.430 | 57.945 | +0.93% | +0.30% | 0.60x | 7.2 | 2026-12-22T03:13:34.887570+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 79.661 | 0.15425 | -0.98% | 0.64x |
| 2 | VVV/USD | 73.091 | 30.061 | -0.30% | 2.59x |
| 3 | ZEC/USD | 70.627 | 625 | +0.59% | 3.97x |
| 4 | ETH/USD | 67.315 | 1512.19 | +0.42% | 0.28x |
| 5 | XBT/USD | 65.930 | 45701.1 | +0.29% | 1.09x |
| 6 | ALGO/USD | 57.945 | 0.09729 | +0.30% | 0.60x |
| 7 | SUI/USD | 57.616 | 0.562 | +0.30% | 0.91x |
| 8 | XRP/USD | 57.536 | 0.757 | +0.16% | 1.49x |
| 9 | SOL/USD | 56.918 | 58.2 | +0.42% | 1.12x |
| 10 | HYPE/USD | 56.491 | 65.38 | +0.18% | 1.10x |
| 11 | ADA/USD | 51.542 | 0.12674 | +0.22% | 2.70x |
| 12 | XDG/USD | 45.337 | 0.0480625 | +0.29% | 2.03x |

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

- Persisted scans: 4962; predictions: 48259; observations: 2998164.
- Matured sampled outcomes across 1/6/24/48h: 141840; gap abstentions: 48583. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50960506379 · **Generation:** 4962 · **Legacy run:** 50960506379
**Main quote time:** 2026-12-22T03:13:42.841841+00:00 · **Legacy report time:** 2026-12-22T03:14:19.575376+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 625 | 88.58 | +0.59% | 3.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 30.061 | 86.58 | -0.30% | 2.59x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | ONDO/USD | 0.15425 | 71.19 | -0.98% | 0.64x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 4 | XBT/USD ⭐ | 45701.1 | 68.29 | +0.29% | 1.09x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | ADA/USD | 0.12674 | 67.64 | +0.22% | 2.70x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.757 | 63.27 | +0.16% | 1.49x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1512.19 | 62.20 | +0.42% | 0.28x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD ⭐ | 58.2 | 60.23 | +0.42% | 1.12x | STRONG 75/100 | HIGH 62/100 | Watch |
| 9 | HYPE/USD | 65.38 | 58.40 | +0.18% | 1.10x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.562 | 58.20 | +0.30% | 0.91x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0480625 | 57.14 | +0.29% | 2.03x | STRONG 84/100 | HIGH 55/100 | Watch |
| 12 | ALGO/USD | 0.09729 | 55.43 | +0.30% | 0.60x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 624.75 | 84.95 | +0.59% | 3.97x | 23024 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 45695 | 71.78 | +0.29% | 1.09x | 156126 | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | XRP/USD ⭐ | 0.75742 | 58.11 | +0.16% | 1.49x | 32767 | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 58.22 | 55.48 | +0.42% | 1.12x | 31122 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, XBT/USD, XRP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
