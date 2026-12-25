# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T14:16:41.646955+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51797399038
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f91885492b72dc04f240ca032f91a0c6553c3616 (atomic ledger/results publication)
**Ledger generation:** 5384 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03823 | 83.212 | 75.240 | +5.29% | -0.13% | 1.86x | 2.6 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 61.69 | 75.802 | 59.909 | +0.82% | +0.18% | 4.10x | 1.6 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71202 | 73.389 | 72.982 | +8.17% | -0.09% | 1.09x | 31.1 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5922 | 68.035 | 63.145 | +1.53% | -0.07% | 1.52x | 5.1 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1590.49 | 62.602 | 68.463 | +1.93% | +0.22% | 0.31x | 0.1 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CC/USD | 0.08472 | 61.341 | 56.849 | +2.69% | +0.46% | 1.22x | 1.2 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XRP/USD | 0.8221 | 60.675 | 65.010 | +1.44% | +0.44% | 0.35x | 0.1 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 812.89 | 57.012 | 57.548 | +0.58% | +0.80% | 0.55x | 3.1 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 49776.5 | 56.865 | 63.437 | +1.21% | +0.12% | 0.28x | 0.0 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5741 | 54.333 | 53.851 | +2.70% | +0.58% | 0.76x | 3.5 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0505315 | 54.166 | 58.093 | +0.71% | +0.29% | 0.46x | 3.8 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.4941 | 51.819 | 43.946 | +1.01% | +0.14% | 1.72x | 4.7 | 2026-12-25T14:16:34.692194+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 75.240 | 0.03823 | -0.13% | 1.86x |
| 2 | DGAI/USD | 72.982 | 0.71202 | -0.09% | 1.09x |
| 3 | ETH/USD | 68.463 | 1590.49 | +0.22% | 0.31x |
| 4 | XRP/USD | 65.010 | 0.8221 | +0.44% | 0.35x |
| 5 | XBT/USD | 63.437 | 49776.5 | +0.12% | 0.28x |
| 6 | SUI/USD | 63.145 | 0.5922 | -0.07% | 1.52x |
| 7 | SOL/USD | 59.909 | 61.69 | +0.18% | 4.10x |
| 8 | XDG/USD | 58.093 | 0.0505315 | +0.29% | 0.46x |
| 9 | ZEC/USD | 57.548 | 812.89 | +0.80% | 0.55x |
| 10 | CC/USD | 56.849 | 0.08472 | +0.46% | 1.22x |
| 11 | DOT/USD | 53.851 | 0.5741 | +0.58% | 0.76x |
| 12 | UNI/USD | 43.946 | 4.4941 | +0.14% | 1.72x |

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

- Persisted scans: 5384; predictions: 52306; observations: 3251362.
- Matured sampled outcomes across 1/6/24/48h: 155730; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51797399038 · **Generation:** 5384 · **Legacy run:** 51797399038
**Main quote time:** 2026-12-25T14:16:41.646955+00:00 · **Legacy report time:** 2026-12-25T14:17:11.796750+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03823 | 83.21 | -0.13% | 1.86x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 61.69 | 75.80 | +0.18% | 4.10x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD | 0.71202 | 73.39 | -0.09% | 1.09x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 4 | SUI/USD | 0.5922 | 68.03 | -0.07% | 1.52x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1590.49 | 62.60 | +0.22% | 0.31x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | CC/USD ⭐ | 0.08472 | 61.34 | +0.46% | 1.22x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | XRP/USD | 0.8221 | 60.68 | +0.44% | 0.35x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 812.89 | 57.01 | +0.80% | 0.55x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 49776.5 | 56.87 | +0.12% | 0.28x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5741 | 54.33 | +0.58% | 0.76x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0505315 | 54.17 | +0.29% | 0.46x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.4941 | 51.82 | +0.14% | 1.72x | MODERATE 61/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0847 | 74.06 | +0.46% | 1.22x | 8098 | STRONG 82/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
