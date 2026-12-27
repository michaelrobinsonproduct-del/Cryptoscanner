# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T08:21:02.273674+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52079958255
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cdb4f86deb0c0e385d40b9c97d08734ef3c3ef98 (atomic ledger/results publication)
**Ledger generation:** 5554 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.26 | 73.558 | 58.142 | +0.57% | +0.08% | 5.70x | 1.7 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06416 | 69.133 | 67.285 | +5.16% | -0.42% | 1.39x | 15.6 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ZEC/USD | 808.65 | 61.359 | 57.880 | +0.62% | -0.02% | 1.36x | 3.0 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 49622.1 | 57.708 | 59.590 | +0.66% | +0.24% | 0.69x | 0.0 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.09153 | 55.120 | 41.210 | +1.38% | -0.22% | 2.81x | 5.5 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ETH/USD | 1591.86 | 54.517 | 61.063 | +0.87% | +0.21% | 0.24x | 0.1 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.0389 | 47.450 | 48.517 | +1.46% | +0.00% | 0.89x | 2.6 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.69509 | 42.736 | 46.244 | +0.87% | -0.76% | 1.03x | 6.0 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | SUI/USD | 0.5737 | 41.230 | 47.719 | +0.61% | +0.09% | 0.31x | 1.7 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BNB/USD | 469.97 | 36.248 | 36.879 | +0.72% | +0.08% | 0.90x | 1.7 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 11 | XLM/USD | 0.115863 | 35.810 | 42.360 | +0.32% | +0.15% | 0.27x | 0.9 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.10701 | 32.849 | 43.965 | +0.80% | -0.41% | 0.09x | 4.7 | 2026-12-27T08:20:54.788231+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 67.285 | 0.06416 | -0.42% | 1.39x |
| 2 | ETH/USD | 61.063 | 1591.86 | +0.21% | 0.24x |
| 3 | XBT/USD | 59.590 | 49622.1 | +0.24% | 0.69x |
| 4 | SOL/USD | 58.142 | 60.26 | +0.08% | 5.70x |
| 5 | ZEC/USD | 57.880 | 808.65 | -0.02% | 1.36x |
| 6 | NIGHT/USD | 48.517 | 0.0389 | +0.00% | 0.89x |
| 7 | SUI/USD | 47.719 | 0.5737 | +0.09% | 0.31x |
| 8 | DGAI/USD | 46.244 | 0.69509 | -0.76% | 1.03x |
| 9 | ALGO/USD | 43.965 | 0.10701 | -0.41% | 0.09x |
| 10 | XLM/USD | 42.360 | 0.115863 | +0.15% | 0.27x |
| 11 | CC/USD | 41.210 | 0.09153 | -0.22% | 2.81x |
| 12 | BNB/USD | 36.879 | 469.97 | +0.08% | 0.90x |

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

- Persisted scans: 5554; predictions: 53524; observations: 3353911.
- Matured sampled outcomes across 1/6/24/48h: 162271; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52079958255 · **Generation:** 5554 · **Legacy run:** 52079958255
**Main quote time:** 2026-12-27T08:21:02.273674+00:00 · **Legacy report time:** 2026-12-27T08:21:27.733829+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.26 | 73.56 | +0.08% | 5.70x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD | 0.06416 | 69.13 | -0.42% | 1.39x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 3 | ZEC/USD | 808.65 | 61.36 | -0.02% | 1.36x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 49622.1 | 57.71 | +0.24% | 0.69x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.09153 | 55.12 | -0.22% | 2.81x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 6 | ETH/USD | 1591.86 | 54.52 | +0.21% | 0.24x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD | 0.0389 | 47.45 | +0.00% | 0.89x | WEAK 44/100 | HIGH 62/100 | Watch |
| 8 | DGAI/USD | 0.69509 | 42.74 | -0.76% | 1.03x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 9 | SUI/USD | 0.5737 | 41.23 | +0.09% | 0.31x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 10 | BNB/USD | 469.97 | 36.25 | +0.08% | 0.90x | WEAK 38/100 | HIGH 67/100 | Watch |
| 11 | XLM/USD | 0.115863 | 35.81 | +0.15% | 0.27x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 12 | ALGO/USD | 0.10701 | 32.85 | -0.41% | 0.09x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.25 | 63.54 | +0.08% | 5.70x | 22503 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | BLESS/USD | 0.011116 | 60.42 | +1.39% | 1.46x | 706 | MODERATE 60/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
