# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T13:36:05.153785+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51792534355
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c99a591bf05dca35083da9c35b27e85aaccb23cd (atomic ledger/results publication)
**Ledger generation:** 5381 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03845 | 88.296 | 80.251 | +5.89% | -0.21% | 1.91x | 2.6 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.70785 | 82.507 | 80.202 | +7.54% | +0.10% | 1.18x | 16.5 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ETH/USD | 1586.21 | 76.559 | 65.344 | +1.65% | +0.00% | 2.12x | 2.5 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 49616.3 | 70.252 | 61.157 | +0.88% | +0.23% | 1.80x | 0.0 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 61.42 | 67.753 | 56.817 | +0.38% | +0.00% | 2.09x | 1.6 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5894 | 66.808 | 61.472 | +1.05% | +0.08% | 1.49x | 1.7 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.02325 | 66.780 | 58.023 | +6.46% | +0.82% | 1.46x | 38.8 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81688 | 63.467 | 60.501 | +0.79% | +0.05% | 1.27x | 0.1 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XMR/USD | 388.75 | 59.942 | 62.463 | +1.19% | +0.29% | 0.60x | 1.8 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BAT/USD | 0.06832 | 59.845 | 66.145 | +9.09% | -0.78% | 0.76x | 24.9 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5683 | 59.364 | 46.939 | +1.66% | +0.16% | 2.16x | 1.8 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.923e-06 | 56.617 | 42.462 | +0.33% | +0.08% | 2.38x | 5.1 | 2026-12-25T13:35:57.555797+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 80.251 | 0.03845 | -0.21% | 1.91x |
| 2 | DGAI/USD | 80.202 | 0.70785 | +0.10% | 1.18x |
| 3 | BAT/USD | 66.145 | 0.06832 | -0.78% | 0.76x |
| 4 | ETH/USD | 65.344 | 1586.21 | +0.00% | 2.12x |
| 5 | XMR/USD | 62.463 | 388.75 | +0.29% | 0.60x |
| 6 | SUI/USD | 61.472 | 0.5894 | +0.08% | 1.49x |
| 7 | XBT/USD | 61.157 | 49616.3 | +0.23% | 1.80x |
| 8 | XRP/USD | 60.501 | 0.81688 | +0.05% | 1.27x |
| 9 | FIGHT/USD | 58.023 | 0.02325 | +0.82% | 1.46x |
| 10 | SOL/USD | 56.817 | 61.42 | +0.00% | 2.09x |
| 11 | DOT/USD | 46.939 | 0.5683 | +0.16% | 2.16x |
| 12 | PEPE/USD | 42.462 | 3.923e-06 | +0.08% | 2.38x |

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

- Persisted scans: 5381; predictions: 52270; observations: 3249553.
- Matured sampled outcomes across 1/6/24/48h: 155600; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51792534355 · **Generation:** 5381 · **Legacy run:** 51792534355
**Main quote time:** 2026-12-25T13:36:05.153785+00:00 · **Legacy report time:** 2026-12-25T13:36:30.436278+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03845 | 88.30 | -0.21% | 1.91x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.70785 | 82.51 | +0.10% | 1.18x | STRONG 71/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD | 1586.21 | 76.56 | +0.00% | 2.12x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 49616.3 | 70.25 | +0.23% | 1.80x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD | 61.42 | 67.75 | +0.00% | 2.09x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD ⭐ | 0.5894 | 66.81 | +0.08% | 1.49x | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | FIGHT/USD ⭐ | 0.02325 | 66.78 | +0.82% | 1.46x | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 8 | XRP/USD ⭐ | 0.81688 | 63.47 | +0.05% | 1.27x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 9 | XMR/USD | 388.75 | 59.94 | +0.29% | 0.60x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | BAT/USD | 0.06832 | 59.84 | -0.78% | 0.76x | WEAK 25/100 | EXTREME 85/100 | Do nothing |
| 11 | DOT/USD | 0.5683 | 59.36 | +0.16% | 2.16x | STRONG 75/100 | HIGH 60/100 | Watch |
| 12 | PEPE/USD | 3.923e-06 | 56.62 | +0.08% | 2.38x | STRONG 73/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.70737 | 79.11 | +0.10% | 1.18x | 42984 | STRONG 70/100 | HIGH 68/100 | Watch |
| 2 | FIGHT/USD ⭐ | 0.02325 | 68.57 | +0.82% | 1.46x | 1775 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 3 | XBT/USD ⭐ | 49583.4 | 65.59 | +0.23% | 1.80x | 192290 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5894 | 63.38 | +0.08% | 1.49x | 8625 | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.8159 | 59.12 | +0.05% | 1.27x | 52841 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DGAI/USD, XBT/USD, SUI/USD, FIGHT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
