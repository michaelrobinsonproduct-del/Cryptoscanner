# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T19:30:51.301280+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48857859991
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a49871e4ee05fbb27cb8eb8ffa21b58d802dcd8a (atomic ledger/results publication)
**Ledger generation:** 3824 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.89 | 95.624 | 97.492 | +10.71% | -0.92% | 1.27x | 5.0 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.1011 | 87.739 | 82.962 | +4.70% | +0.20% | 1.38x | 9.9 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.577 | 67.613 | 61.615 | +1.19% | -0.57% | 1.88x | 3.5 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XLM/USD | 0.121508 | 65.614 | 74.470 | +3.59% | -0.61% | 0.42x | 2.5 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PAXG/USD | 3696.56 | 64.927 | 50.548 | +1.31% | -0.12% | 102.20x | 0.1 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SENT/USD | 0.025362 | 62.251 | 72.539 | +9.27% | -1.53% | 0.74x | 7.1 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | WEAK 36/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | APE/USD | 0.05281 | 62.116 | 55.379 | +3.61% | +0.74% | 1.30x | 1.9 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 8 | FIGHT/USD | 0.03329 | 58.382 | 60.244 | +6.22% | +0.06% | 0.78x | 36.1 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0470717 | 50.273 | 52.906 | +0.38% | -0.46% | 0.96x | 0.6 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | BNB/USD | 443.74 | 50.243 | 40.500 | +0.77% | -0.30% | 2.13x | 4.1 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TAO/USD | 145.2933 | 44.757 | 51.413 | +0.43% | -0.56% | 0.61x | 8.4 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.124793 | 42.649 | 46.648 | +0.41% | -0.51% | 0.85x | 5.0 | 2026-12-11T19:30:44.328659+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.492 | 39.89 | -0.92% | 1.27x |
| 2 | ALGO/USD | 82.962 | 0.1011 | +0.20% | 1.38x |
| 3 | XLM/USD | 74.470 | 0.121508 | -0.61% | 0.42x |
| 4 | SENT/USD | 72.539 | 0.025362 | -1.53% | 0.74x |
| 5 | SUI/USD | 61.615 | 0.577 | -0.57% | 1.88x |
| 6 | FIGHT/USD | 60.244 | 0.03329 | +0.06% | 0.78x |
| 7 | APE/USD | 55.379 | 0.05281 | +0.74% | 1.30x |
| 8 | XDG/USD | 52.906 | 0.0470717 | -0.46% | 0.96x |
| 9 | TAO/USD | 51.413 | 145.2933 | -0.56% | 0.61x |
| 10 | PAXG/USD | 50.548 | 3696.56 | -0.12% | 102.20x |
| 11 | ADA/USD | 46.648 | 0.124793 | -0.51% | 0.85x |
| 12 | BNB/USD | 40.500 | 443.74 | -0.30% | 2.13x |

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

- Persisted scans: 3824; predictions: 36139; observations: 2314530.
- Matured sampled outcomes across 1/6/24/48h: 103758; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 727 (sampled only; not a success-rate estimate).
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

**Writer:** 48857859991 · **Generation:** 3824 · **Legacy run:** 48857859991
**Main quote time:** 2026-12-11T19:30:51.301280+00:00 · **Legacy report time:** 2026-12-11T19:31:43.569555+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.89 | 95.62 | -0.92% | 1.27x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.1011 | 87.74 | +0.20% | 1.38x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.577 | 67.61 | -0.57% | 1.88x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | XLM/USD | 0.121508 | 65.61 | -0.61% | 0.42x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | PAXG/USD | 3696.56 | 64.93 | -0.12% | 102.20x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | SENT/USD | 0.025362 | 62.25 | -1.53% | 0.74x | WEAK 36/100 | EXTREME 92/100 | Do nothing |
| 7 | APE/USD ⭐ | 0.05281 | 62.12 | +0.74% | 1.30x | STRONG 86/100 | HIGH 67/100 | Watch |
| 8 | FIGHT/USD | 0.03329 | 58.38 | +0.06% | 0.78x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | XDG/USD | 0.0470717 | 50.27 | -0.46% | 0.96x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 10 | BNB/USD | 443.74 | 50.24 | -0.30% | 2.13x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | TAO/USD | 145.2933 | 44.76 | -0.56% | 0.61x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.124793 | 42.65 | -0.51% | 0.85x | WEAK 26/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10091 | 87.11 | +0.20% | 1.38x | 18250 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | PEARL/USD | 1.5259 | 80.02 | +1.13% | 1.87x | 7378 | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 3 | APE/USD ⭐ | 0.05281 | 69.39 | +0.74% | 1.30x | 3680 | STRONG 80/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ALGO/USD, APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
