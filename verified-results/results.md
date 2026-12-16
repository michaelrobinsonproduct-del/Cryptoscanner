# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T06:49:53.831494+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49737505019
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3749c0df363c1fe5e5c4bb260d06b1993a25dfb7 (atomic ledger/results publication)
**Ledger generation:** 4349 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.2304 | 95.263 | 79.441 | +4.03% | +0.16% | 3.49x | 7.5 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.87 | 78.050 | 63.684 | +1.35% | -0.13% | 3.39x | 1.6 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 42.03 | 75.892 | 78.287 | +3.50% | -0.61% | 1.07x | 2.4 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1389.38 | 74.001 | 60.151 | +0.74% | -0.23% | 2.69x | 0.1 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.513e-06 | 67.509 | 52.225 | +1.62% | +0.06% | 2.54x | 2.9 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8152 | 67.271 | 62.291 | +7.55% | -1.28% | 2.14x | 31.9 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | XMR/USD | 356.78 | 63.328 | 67.025 | +2.14% | -0.14% | 0.70x | 5.9 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ZEC/USD | 626.91 | 59.418 | 64.406 | +1.61% | -0.25% | 0.63x | 3.7 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1473 | 57.449 | 66.313 | +7.28% | -0.81% | 0.52x | 20.4 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | SOL/USD | 55.22 | 53.772 | 59.202 | +0.73% | -0.25% | 0.58x | 1.8 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.120128 | 52.714 | 44.919 | +0.56% | -0.13% | 1.85x | 3.1 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 12 | LINK/USD | 6.95281 | 49.798 | 50.150 | +0.43% | -0.13% | 1.03x | 4.5 | 2026-12-16T06:49:44.885811+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 79.441 | 150.2304 | +0.16% | 3.49x |
| 2 | LTC/USD | 78.287 | 42.03 | -0.61% | 1.07x |
| 3 | XMR/USD | 67.025 | 356.78 | -0.14% | 0.70x |
| 4 | PONS/USD | 66.313 | 0.1473 | -0.81% | 0.52x |
| 5 | ZEC/USD | 64.406 | 626.91 | -0.25% | 0.63x |
| 6 | HYPE/USD | 63.684 | 62.87 | -0.13% | 3.39x |
| 7 | TRUMP/USD | 62.291 | 0.8152 | -1.28% | 2.14x |
| 8 | ETH/USD | 60.151 | 1389.38 | -0.23% | 2.69x |
| 9 | SOL/USD | 59.202 | 55.22 | -0.25% | 0.58x |
| 10 | PEPE/USD | 52.225 | 3.513e-06 | +0.06% | 2.54x |
| 11 | LINK/USD | 50.150 | 6.95281 | -0.13% | 1.03x |
| 12 | ADA/USD | 44.919 | 0.120128 | -0.13% | 1.85x |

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

- Persisted scans: 4349; predictions: 42082; observations: 2629458.
- Matured sampled outcomes across 1/6/24/48h: 123875; gap abstentions: 39332. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49737505019 · **Generation:** 4349 · **Legacy run:** 49737505019
**Main quote time:** 2026-12-16T06:49:53.831494+00:00 · **Legacy report time:** 2026-12-16T06:50:29.494085+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 150.2304 | 95.26 | +0.16% | 3.49x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 62.87 | 78.05 | -0.13% | 3.39x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 42.03 | 75.89 | -0.61% | 1.07x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1389.38 | 74.00 | -0.23% | 2.69x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | PEPE/USD | 3.513e-06 | 67.51 | +0.06% | 2.54x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | TRUMP/USD | 0.8152 | 67.27 | -1.28% | 2.14x | MODERATE 54/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | XMR/USD | 356.78 | 63.33 | -0.14% | 0.70x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | ZEC/USD | 626.91 | 59.42 | -0.25% | 0.63x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | PONS/USD | 0.1473 | 57.45 | -0.81% | 0.52x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 10 | SOL/USD | 55.22 | 53.77 | -0.25% | 0.58x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ADA/USD | 0.120128 | 52.71 | -0.13% | 1.85x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 12 | LINK/USD | 6.95281 | 49.80 | -0.13% | 1.03x | WEAK 35/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD | 0.00154 | 88.03 | +2.74% | 7.65x | 6980 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | CFX/USD | 0.03185 | 68.90 | +0.39% | 4.61x | 1297 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
