# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T16:23:54.546943+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47865016985
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 31fc01ed5da2f32a0d872f16fedce84fb3e668c6 (atomic ledger/results publication)
**Ledger generation:** 3411 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XPL/USD | 0.02538 | 86.185 | 77.954 | +8.37% | +0.91% | 1.37x | 4.0 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 2 | VVV/USD | 24.448 | 84.973 | 74.552 | +4.18% | -0.92% | 7.32x | 9.8 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FIGHT/USD | 0.02247 | 74.534 | 67.082 | +11.40% | +2.14% | 0.68x | 31.2 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | XMR/USD | 312.35 | 73.531 | 83.662 | +4.73% | -1.06% | 0.52x | 9.0 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | XBT/USD | 47756.3 | 72.781 | 74.823 | +2.95% | +0.21% | 0.69x | 1.7 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.655e-06 | 71.670 | 81.391 | +4.16% | -0.51% | 0.29x | 5.5 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79218 | 67.498 | 75.408 | +2.99% | -0.18% | 0.30x | 1.0 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | CT/USD | 0.1439 | 67.329 | 65.253 | +6.67% | +1.97% | 0.22x | 20.8 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1464.59 | 64.371 | 71.547 | +2.37% | -0.41% | 0.49x | 0.1 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04594 | 63.299 | 50.054 | +1.23% | +0.04% | 2.30x | 2.2 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XLM/USD | 0.122639 | 62.681 | 64.680 | +2.49% | +0.21% | 0.70x | 4.0 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.265371 | 60.983 | 58.595 | +0.59% | -0.09% | 1.28x | 1.1 | 2026-12-07T16:23:46.488679+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 83.662 | 312.35 | -1.06% | 0.52x |
| 2 | PEPE/USD | 81.391 | 3.655e-06 | -0.51% | 0.29x |
| 3 | XPL/USD | 77.954 | 0.02538 | +0.91% | 1.37x |
| 4 | XRP/USD | 75.408 | 0.79218 | -0.18% | 0.30x |
| 5 | XBT/USD | 74.823 | 47756.3 | +0.21% | 0.69x |
| 6 | VVV/USD | 74.552 | 24.448 | -0.92% | 7.32x |
| 7 | ETH/USD | 71.547 | 1464.59 | -0.41% | 0.49x |
| 8 | FIGHT/USD | 67.082 | 0.02247 | +2.14% | 0.68x |
| 9 | CT/USD | 65.253 | 0.1439 | +1.97% | 0.22x |
| 10 | XLM/USD | 64.680 | 0.122639 | +0.21% | 0.70x |
| 11 | TRX/USD | 58.595 | 0.265371 | -0.09% | 1.28x |
| 12 | NIGHT/USD | 50.054 | 0.04594 | +0.04% | 2.30x |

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

- Persisted scans: 3411; predictions: 31856; observations: 2068862.
- Matured sampled outcomes across 1/6/24/48h: 90793; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 624 (sampled only; not a success-rate estimate).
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

**Writer:** 47865016985 · **Generation:** 3411 · **Legacy run:** 47865016985
**Main quote time:** 2026-12-07T16:23:54.546943+00:00 · **Legacy report time:** 2026-12-07T16:24:38.141444+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02538 | 86.18 | +0.91% | 1.37x | STRONG 98/100 | HIGH 60/100 | Watch |
| 2 | VVV/USD | 24.448 | 84.97 | -0.92% | 7.32x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | FIGHT/USD | 0.02247 | 74.53 | +2.14% | 0.68x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 4 | XMR/USD | 312.35 | 73.53 | -1.06% | 0.52x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 5 | XBT/USD | 47756.3 | 72.78 | +0.21% | 0.69x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD | 3.655e-06 | 71.67 | -0.51% | 0.29x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD | 0.79218 | 67.50 | -0.18% | 0.30x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | CT/USD | 0.1439 | 67.33 | +1.97% | 0.22x | MODERATE 54/100 | EXTREME 94/100 | Do nothing |
| 9 | ETH/USD | 1464.59 | 64.37 | -0.41% | 0.49x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | NIGHT/USD | 0.04594 | 63.30 | +0.04% | 2.30x | STRONG 77/100 | HIGH 55/100 | Watch |
| 11 | XLM/USD | 0.122639 | 62.68 | +0.21% | 0.70x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.265371 | 60.98 | -0.09% | 1.28x | WEAK 40/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02538 | 84.26 | +0.91% | 1.37x | 6091 | STRONG 97/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
