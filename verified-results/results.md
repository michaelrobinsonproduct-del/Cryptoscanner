# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T16:55:52.459488+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48999912210
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c734e1038666700f60dc8cf603359ea76c612340 (atomic ledger/results publication)
**Ledger generation:** 3920 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.83569 | 82.826 | 74.052 | +8.81% | +1.66% | 1.05x | 31.2 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ENA/USD | 0.0994 | 78.436 | 61.416 | +3.22% | +0.40% | 13.61x | 10.1 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1466.2 | 77.002 | 63.373 | +1.20% | -0.27% | 3.22x | 0.1 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 57.9 | 76.935 | 61.590 | +1.06% | +0.07% | 3.46x | 1.7 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 39.58 | 75.240 | 69.133 | +2.38% | +0.56% | 1.33x | 5.0 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 47969.3 | 75.016 | 70.450 | +2.21% | -0.41% | 1.66x | 0.0 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | FLR/USD | 0.004284 | 72.375 | 64.775 | +6.75% | +0.02% | 1.75x | 23.3 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 1.991 | 69.564 | 63.125 | +6.02% | +1.37% | 0.96x | 20.1 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 732.94 | 68.679 | 68.985 | +2.23% | +0.21% | 0.87x | 3.3 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.782 | 66.025 | 51.285 | +1.80% | -0.05% | 4.73x | 1.7 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.047943 | 60.910 | 46.968 | +1.40% | -0.21% | 15.29x | 0.5 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78546 | 59.664 | 64.900 | +1.47% | -0.05% | 0.50x | 0.8 | 2026-12-12T16:55:44.194931+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 74.052 | 0.83569 | +1.66% | 1.05x |
| 2 | XBT/USD | 70.450 | 47969.3 | -0.41% | 1.66x |
| 3 | LTC/USD | 69.133 | 39.58 | +0.56% | 1.33x |
| 4 | ZEC/USD | 68.985 | 732.94 | +0.21% | 0.87x |
| 5 | XRP/USD | 64.900 | 0.78546 | -0.05% | 0.50x |
| 6 | FLR/USD | 64.775 | 0.004284 | +0.02% | 1.75x |
| 7 | ETH/USD | 63.373 | 1466.2 | -0.27% | 3.22x |
| 8 | LIGHTER/USD | 63.125 | 1.991 | +1.37% | 0.96x |
| 9 | SOL/USD | 61.590 | 57.9 | +0.07% | 3.46x |
| 10 | ENA/USD | 61.416 | 0.0994 | +0.40% | 13.61x |
| 11 | AVAX/USD | 51.285 | 5.782 | -0.05% | 4.73x |
| 12 | XDG/USD | 46.968 | 0.047943 | -0.21% | 15.29x |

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

- Persisted scans: 3920; predictions: 37277; observations: 2372205.
- Matured sampled outcomes across 1/6/24/48h: 108185; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 843 (sampled only; not a success-rate estimate).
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

**Writer:** 48999912210 · **Generation:** 3920 · **Legacy run:** 48999912210
**Main quote time:** 2026-12-12T16:55:52.459488+00:00 · **Legacy report time:** 2026-12-12T16:56:31.599395+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.83569 | 82.83 | +1.66% | 1.05x | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 2 | ENA/USD ⭐ | 0.0994 | 78.44 | +0.40% | 13.61x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD | 1466.2 | 77.00 | -0.27% | 3.22x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD ⭐ | 57.9 | 76.94 | +0.07% | 3.46x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD ⭐ | 39.58 | 75.24 | +0.56% | 1.33x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 47969.3 | 75.02 | -0.41% | 1.66x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | FLR/USD | 0.004284 | 72.37 | +0.02% | 1.75x | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |
| 8 | LIGHTER/USD | 1.991 | 69.56 | +1.37% | 0.96x | MODERATE 55/100 | EXTREME 86/100 | Do nothing |
| 9 | ZEC/USD | 732.94 | 68.68 | +0.21% | 0.87x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 10 | AVAX/USD | 5.782 | 66.03 | -0.05% | 4.73x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.047943 | 60.91 | -0.21% | 15.29x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 12 | XRP/USD | 0.78546 | 59.66 | -0.05% | 0.50x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.83679 | 83.98 | +1.66% | 1.05x | 37181 | STRONG 77/100 | VERY_HIGH 74/100 | Watch |
| 2 | ENA/USD ⭐ | 0.0994 | 78.19 | +0.40% | 13.61x | 3606 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 39.6 | 74.08 | +0.56% | 1.33x | 20391 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 57.9 | 69.53 | +0.07% | 3.46x | 29125 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DGAI/USD, ENA/USD, SOL/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
