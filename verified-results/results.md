# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T03:05:27.003979+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47470692721
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b323488f1f8888be2a67fcfc6e062527062bcbc9 (atomic ledger/results publication)
**Ledger generation:** 3074 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03576 | 95.111 | 87.398 | +11.44% | +2.91% | 0.31x | 25.2 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002221 | 76.483 | 51.142 | +0.86% | +2.07% | 6.46x | 9.0 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 3.7319 | 74.069 | 53.731 | +0.35% | +1.22% | 2.42x | 7.5 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 33.92 | 65.364 | 57.878 | +0.83% | +0.59% | 1.45x | 5.9 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VELO/USD | 0.001973 | 57.360 | 62.075 | +5.51% | +0.00% | 0.53x | 15.2 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | WEAK 44/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | BILL/USD | 0.003207 | 53.365 | 32.369 | +0.85% | +1.20% | 4.75x | 12.5 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 7 | AUD/USD | 0.65792 | 52.310 | 54.327 | +0.26% | +0.02% | 0.79x | 5.0 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 8 | BAT/USD | 0.05909 | 52.289 | 26.696 | +1.41% | +2.12% | 10.46x | 30.5 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2345 | 50.047 | 29.233 | +0.77% | +1.16% | 8.97x | 29.9 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 10 | TON/USD | 0.694 | 45.416 | 39.679 | +1.02% | +1.31% | 0.92x | 14.5 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | FARTCOIN/USD | 0.05862 | 43.126 | 34.512 | +1.81% | +1.81% | 0.96x | 36.0 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | CRV/USD | 0.12973 | 42.362 | 42.726 | +0.64% | +1.85% | 0.04x | 15.5 | 2026-12-05T03:05:18.902234+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 87.398 | 0.03576 | +2.91% | 0.31x |
| 2 | VELO/USD | 62.075 | 0.001973 | +0.00% | 0.53x |
| 3 | LTC/USD | 57.878 | 33.92 | +0.59% | 1.45x |
| 4 | AUD/USD | 54.327 | 0.65792 | +0.02% | 0.79x |
| 5 | UNI/USD | 53.731 | 3.7319 | +1.22% | 2.42x |
| 6 | PUMP/USD | 51.142 | 0.002221 | +2.07% | 6.46x |
| 7 | CRV/USD | 42.726 | 0.12973 | +1.85% | 0.04x |
| 8 | TON/USD | 39.679 | 0.694 | +1.31% | 0.92x |
| 9 | FARTCOIN/USD | 34.512 | 0.05862 | +1.81% | 0.96x |
| 10 | BILL/USD | 32.369 | 0.003207 | +1.20% | 4.75x |
| 11 | TIA/USD | 29.233 | 0.2345 | +1.16% | 8.97x |
| 12 | BAT/USD | 26.696 | 0.05909 | +2.12% | 10.46x |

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

- Persisted scans: 3074; predictions: 27887; observations: 1864306.
- Matured sampled outcomes across 1/6/24/48h: 77238; gap abstentions: 30845. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47470692721 · **Generation:** 3074 · **Legacy run:** 47470692721
**Main quote time:** 2026-12-05T03:05:27.003979+00:00 · **Legacy report time:** 2026-12-05T03:05:58.934539+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03576 | 95.11 | +2.91% | 0.31x | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002221 | 76.48 | +2.07% | 6.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 3.7319 | 74.07 | +1.22% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 33.92 | 65.36 | +0.59% | 1.45x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | VELO/USD | 0.001973 | 57.36 | +0.00% | 0.53x | WEAK 44/100 | EXTREME 88/100 | Do nothing |
| 6 | BILL/USD | 0.003207 | 53.36 | +1.20% | 4.75x | STRONG 77/100 | HIGH 66/100 | Watch |
| 7 | AUD/USD | 0.65792 | 52.31 | +0.02% | 0.79x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 8 | BAT/USD ⭐ | 0.05909 | 52.29 | +2.12% | 10.46x | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 9 | TIA/USD | 0.2345 | 50.05 | +1.16% | 8.97x | STRONG 70/100 | HIGH 67/100 | Watch |
| 10 | TON/USD | 0.694 | 45.42 | +1.31% | 0.92x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | FARTCOIN/USD | 0.05862 | 43.13 | +1.81% | 0.96x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 12 | CRV/USD | 0.12973 | 42.36 | +1.85% | 0.04x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002214 | 54.47 | +2.07% | 6.46x | 9115 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 2 | BAT/USD ⭐ | 0.059 | 52.65 | +2.12% | 10.46x | 3185 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 3 | LTC/USD ⭐ | 33.88 | 52.33 | +0.59% | 1.45x | 26911 | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD ⭐ | 3.7319 | 50.62 | +1.22% | 2.42x | 26243 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 5 | CT/USD | 0.1259 | 45.55 | +0.72% | 1.78x | 2828 | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PUMP/USD, UNI/USD, LTC/USD, BAT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
