# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T08:00:29.720828+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48949424031
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f7662f741ed18214cbc5a53d4e889cc754a09e22 (atomic ledger/results publication)
**Ledger generation:** 3880 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 741.15 | 81.170 | 75.260 | +3.38% | -0.44% | 1.81x | 6.8 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1294 | 73.520 | 72.513 | +8.28% | -0.99% | 1.60x | 7.8 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | AVAX/USD | 5.837 | 71.719 | 57.914 | +2.76% | -0.24% | 14.40x | 3.4 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0476304 | 63.827 | 49.433 | +0.74% | -0.12% | 4.46x | 3.7 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 22.174 | 63.022 | 54.215 | +1.40% | -1.24% | 138.29x | 4.1 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | MODERATE 62/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | XRP/USD | 0.77739 | 61.081 | 57.920 | +0.43% | -0.21% | 1.42x | 0.1 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 47433.3 | 59.332 | 62.456 | +1.07% | -0.19% | 0.78x | 0.0 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRX/USD | 0.269822 | 58.733 | 47.915 | +0.81% | +0.07% | 2.04x | 0.0 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SOL/USD | 57.8 | 57.133 | 60.365 | +0.89% | -0.22% | 0.79x | 1.7 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1457.5 | 52.562 | 59.100 | +0.60% | -0.16% | 0.43x | 0.2 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.1255 | 52.308 | 45.617 | +0.32% | -0.05% | 1.69x | 5.9 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 12 | UNI/USD | 3.7975 | 50.341 | 38.287 | +0.69% | -0.22% | 2.31x | 3.4 | 2026-12-12T08:00:21.789375+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.260 | 741.15 | -0.44% | 1.81x |
| 2 | PONS/USD | 72.513 | 0.1294 | -0.99% | 1.60x |
| 3 | XBT/USD | 62.456 | 47433.3 | -0.19% | 0.78x |
| 4 | SOL/USD | 60.365 | 57.8 | -0.22% | 0.79x |
| 5 | ETH/USD | 59.100 | 1457.5 | -0.16% | 0.43x |
| 6 | XRP/USD | 57.920 | 0.77739 | -0.21% | 1.42x |
| 7 | AVAX/USD | 57.914 | 5.837 | -0.24% | 14.40x |
| 8 | VVV/USD | 54.215 | 22.174 | -1.24% | 138.29x |
| 9 | XDG/USD | 49.433 | 0.0476304 | -0.12% | 4.46x |
| 10 | TRX/USD | 47.915 | 0.269822 | +0.07% | 2.04x |
| 11 | ADA/USD | 45.617 | 0.1255 | -0.05% | 1.69x |
| 12 | UNI/USD | 38.287 | 3.7975 | -0.22% | 2.31x |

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

- Persisted scans: 3880; predictions: 36797; observations: 2348165.
- Matured sampled outcomes across 1/6/24/48h: 106354; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 791 (sampled only; not a success-rate estimate).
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

**Writer:** 48949424031 · **Generation:** 3880 · **Legacy run:** 48949424031
**Main quote time:** 2026-12-12T08:00:29.720828+00:00 · **Legacy report time:** 2026-12-12T08:01:12.321064+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 741.15 | 81.17 | -0.44% | 1.81x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | PONS/USD | 0.1294 | 73.52 | -0.99% | 1.60x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 3 | AVAX/USD | 5.837 | 71.72 | -0.24% | 14.40x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.0476304 | 63.83 | -0.12% | 4.46x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 22.174 | 63.02 | -1.24% | 138.29x | MODERATE 62/100 | HIGH 65/100 | Do nothing |
| 6 | XRP/USD | 0.77739 | 61.08 | -0.21% | 1.42x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 47433.3 | 59.33 | -0.19% | 0.78x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | TRX/USD | 0.269822 | 58.73 | +0.07% | 2.04x | STRONG 74/100 | HIGH 55/100 | Watch |
| 9 | SOL/USD | 57.8 | 57.13 | -0.22% | 0.79x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | ETH/USD | 1457.5 | 52.56 | -0.16% | 0.43x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ADA/USD | 0.1255 | 52.31 | -0.05% | 1.69x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 12 | UNI/USD | 3.7975 | 50.34 | -0.22% | 2.31x | MODERATE 55/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
