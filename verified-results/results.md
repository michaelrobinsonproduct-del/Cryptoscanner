# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T23:31:21.109362+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49039943938
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ad39fed2688517e5be1dbe08f16c338741cc509f (atomic ledger/results publication)
**Ledger generation:** 3947 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 123.29 | 100.305 | 86.034 | +8.27% | -0.15% | 2.82x | 10.5 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | LTC/USD | 39.7 | 88.080 | 71.311 | +2.69% | +0.35% | 6.23x | 5.0 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TNSR/USD | 0.01597 | 84.362 | 69.675 | +7.98% | -0.06% | 10.14x | 12.5 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.82424 | 79.854 | 77.227 | +7.32% | +0.22% | 1.15x | 24.3 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XBT/USD | 47531 | 79.275 | 63.913 | +1.27% | +0.07% | 4.10x | 0.0 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1456.66 | 73.779 | 57.871 | +0.54% | +0.18% | 2.63x | 1.9 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77651 | 73.189 | 57.124 | +0.31% | +0.21% | 2.82x | 0.1 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | FLR/USD | 0.004297 | 70.735 | 70.854 | +7.08% | -0.05% | 1.01x | 11.7 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | AAVE/USD | 89.47 | 58.129 | 43.074 | +1.15% | +0.01% | 5.10x | 6.7 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.714 | 57.963 | 41.823 | +0.60% | +0.23% | 15.11x | 5.3 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 147.179 | 55.657 | 43.958 | +0.31% | +0.23% | 2.06x | 6.5 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0474205 | 53.896 | 38.562 | +0.30% | +0.07% | 4.17x | 2.1 | 2026-12-12T23:31:12.326201+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 86.034 | 123.29 | -0.15% | 2.82x |
| 2 | DGAI/USD | 77.227 | 0.82424 | +0.22% | 1.15x |
| 3 | LTC/USD | 71.311 | 39.7 | +0.35% | 6.23x |
| 4 | FLR/USD | 70.854 | 0.004297 | -0.05% | 1.01x |
| 5 | TNSR/USD | 69.675 | 0.01597 | -0.06% | 10.14x |
| 6 | XBT/USD | 63.913 | 47531 | +0.07% | 4.10x |
| 7 | ETH/USD | 57.871 | 1456.66 | +0.18% | 2.63x |
| 8 | XRP/USD | 57.124 | 0.77651 | +0.21% | 2.82x |
| 9 | TAO/USD | 43.958 | 147.179 | +0.23% | 2.06x |
| 10 | AAVE/USD | 43.074 | 89.47 | +0.01% | 5.10x |
| 11 | AVAX/USD | 41.823 | 5.714 | +0.23% | 15.11x |
| 12 | XDG/USD | 38.562 | 0.0474205 | +0.07% | 4.17x |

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

- Persisted scans: 3947; predictions: 37601; observations: 2388450.
- Matured sampled outcomes across 1/6/24/48h: 109597; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 883 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49039943938 · **Generation:** 3947 · **Legacy run:** 49039943938
**Main quote time:** 2026-12-12T23:31:21.109362+00:00 · **Legacy report time:** 2026-12-12T23:32:02.682890+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 123.29 | 100.30 | -0.15% | 2.82x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | LTC/USD ⭐ | 39.7 | 88.08 | +0.35% | 6.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TNSR/USD | 0.01597 | 84.36 | -0.06% | 10.14x | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.82424 | 79.85 | +0.22% | 1.15x | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 5 | XBT/USD ⭐ | 47531 | 79.28 | +0.07% | 4.10x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1456.66 | 73.78 | +0.18% | 2.63x | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.77651 | 73.19 | +0.21% | 2.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | FLR/USD | 0.004297 | 70.73 | -0.05% | 1.01x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 9 | AAVE/USD | 89.47 | 58.13 | +0.01% | 5.10x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | AVAX/USD | 5.714 | 57.96 | +0.23% | 15.11x | STRONG 84/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 147.179 | 55.66 | +0.23% | 2.06x | STRONG 83/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD | 0.0474205 | 53.90 | +0.07% | 4.17x | STRONG 72/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.61 | 80.44 | +0.35% | 6.23x | 15473 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.82395 | 79.89 | +0.22% | 1.15x | 37548 | STRONG 70/100 | VERY_HIGH 74/100 | Watch |
| 3 | XBT/USD ⭐ | 47514.9 | 75.06 | +0.07% | 4.10x | 118262 | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1455.64 | 64.60 | +0.18% | 2.63x | 25825 | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.77601 | 61.88 | +0.21% | 2.82x | 15506 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD, DGAI/USD, XBT/USD, ETH/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
