# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T06:26:09.462197+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51738522331
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 03e539854544b6ec6232db14b6e782db49e10d7b (atomic ledger/results publication)
**Ledger generation:** 5351 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.539 | 90.922 | 75.209 | +8.52% | +0.32% | 2.41x | 5.6 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03839 | 74.921 | 85.688 | +5.73% | -0.65% | 0.25x | 7.8 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5885 | 74.205 | 60.391 | +0.89% | -0.24% | 14.79x | 1.7 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 814.23 | 74.144 | 59.574 | +0.75% | -0.09% | 4.08x | 1.4 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 61.7 | 63.844 | 60.024 | +0.83% | -0.08% | 1.42x | 1.6 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 70.75 | 63.477 | 57.567 | +0.57% | -0.14% | 1.66x | 2.8 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 390.9 | 61.494 | 63.699 | +1.75% | -0.32% | 0.94x | 7.2 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1342 | 60.468 | 65.728 | +2.60% | -0.07% | 0.51x | 14.9 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.81808 | 58.291 | 61.538 | +0.94% | +0.19% | 0.58x | 0.1 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 49744.6 | 58.072 | 62.983 | +1.14% | -0.00% | 0.51x | 0.0 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.120623 | 54.968 | 54.836 | +0.64% | -0.12% | 1.07x | 0.1 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | BAT/USD | 0.06698 | 54.748 | 66.952 | +6.95% | -1.80% | 0.68x | 20.9 | 2026-12-25T06:26:02.980900+00:00 | Not calibrated | WEAK 22/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 85.688 | 0.03839 | -0.65% | 0.25x |
| 2 | ANTS/USD | 75.209 | 0.539 | +0.32% | 2.41x |
| 3 | BAT/USD | 66.952 | 0.06698 | -1.80% | 0.68x |
| 4 | ENA/USD | 65.728 | 0.1342 | -0.07% | 0.51x |
| 5 | XMR/USD | 63.699 | 390.9 | -0.32% | 0.94x |
| 6 | XBT/USD | 62.983 | 49744.6 | -0.00% | 0.51x |
| 7 | XRP/USD | 61.538 | 0.81808 | +0.19% | 0.58x |
| 8 | SUI/USD | 60.391 | 0.5885 | -0.24% | 14.79x |
| 9 | SOL/USD | 60.024 | 61.7 | -0.08% | 1.42x |
| 10 | ZEC/USD | 59.574 | 814.23 | -0.09% | 4.08x |
| 11 | HYPE/USD | 57.567 | 70.75 | -0.14% | 1.66x |
| 12 | XLM/USD | 54.836 | 0.120623 | -0.12% | 1.07x |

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

- Persisted scans: 5351; predictions: 51910; observations: 3231463.
- Matured sampled outcomes across 1/6/24/48h: 154362; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51738522331 · **Generation:** 5351 · **Legacy run:** 51738522331
**Main quote time:** 2026-12-25T06:26:09.462197+00:00 · **Legacy report time:** 2026-12-25T06:26:38.543947+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.539 | 90.92 | +0.32% | 2.41x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03839 | 74.92 | -0.65% | 0.25x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 3 | SUI/USD | 0.5885 | 74.20 | -0.24% | 14.79x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 814.23 | 74.14 | -0.09% | 4.08x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 61.7 | 63.84 | -0.08% | 1.42x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 70.75 | 63.48 | -0.14% | 1.66x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 390.9 | 61.49 | -0.32% | 0.94x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | ENA/USD | 0.1342 | 60.47 | -0.07% | 0.51x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | XRP/USD | 0.81808 | 58.29 | +0.19% | 0.58x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 49744.6 | 58.07 | -0.00% | 0.51x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XLM/USD | 0.120623 | 54.97 | -0.12% | 1.07x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | BAT/USD | 0.06698 | 54.75 | -1.80% | 0.68x | WEAK 22/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.539 | 78.40 | +0.32% | 2.41x | 6546 | STRONG 89/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** ANTS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
