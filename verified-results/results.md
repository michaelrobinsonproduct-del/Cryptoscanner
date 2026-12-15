# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T02:07:23.129876+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49443673979
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 99f16a0e96834b57976da29357ea94da9f8ce679 (atomic ledger/results publication)
**Ledger generation:** 4189 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 112.58 | 72.168 | 48.300 | +1.25% | +1.77% | 33.04x | 6.2 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MANTRA/USD | 0.001602 | 71.433 | 60.267 | +6.52% | -0.77% | 3.52x | 31.2 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | FIGHT/USD | 0.04283 | 63.558 | 53.744 | +4.11% | +0.68% | 1.64x | 18.7 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 4 | XRP/USD | 0.74968 | 61.382 | 58.971 | +0.58% | +0.08% | 1.20x | 0.1 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1392.56 | 54.501 | 59.518 | +0.65% | +0.01% | 0.49x | 0.1 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XAUT/USD | 3658.8 | 49.304 | 34.864 | +0.32% | -0.11% | 6.01x | 0.3 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09228 | 43.055 | 48.233 | +1.41% | -0.07% | 0.51x | 14.1 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.129315 | 33.418 | 41.062 | +0.69% | +0.19% | 0.14x | 3.0 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | MON/USD | 0.00735 | 31.214 | 35.383 | +1.10% | -0.54% | 0.85x | 27.2 | 2026-12-15T02:07:16.760108+00:00 | Not calibrated | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MANTRA/USD | 60.267 | 0.001602 | -0.77% | 3.52x |
| 2 | ETH/USD | 59.518 | 1392.56 | +0.01% | 0.49x |
| 3 | XRP/USD | 58.971 | 0.74968 | +0.08% | 1.20x |
| 4 | FIGHT/USD | 53.744 | 0.04283 | +0.68% | 1.64x |
| 5 | QNT/USD | 48.300 | 112.58 | +1.77% | 33.04x |
| 6 | ALGO/USD | 48.233 | 0.09228 | -0.07% | 0.51x |
| 7 | CAP/USD | 41.062 | 0.129315 | +0.19% | 0.14x |
| 8 | MON/USD | 35.383 | 0.00735 | -0.54% | 0.85x |
| 9 | XAUT/USD | 34.864 | 3658.8 | -0.11% | 6.01x |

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

- Persisted scans: 4189; predictions: 40235; observations: 2534124.
- Matured sampled outcomes across 1/6/24/48h: 120105; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49443673979 · **Generation:** 4189 · **Legacy run:** 49443673979
**Main quote time:** 2026-12-15T02:07:23.129876+00:00 · **Legacy report time:** 2026-12-15T02:07:45.705183+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 112.58 | 72.17 | +1.77% | 33.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MANTRA/USD | 0.001602 | 71.43 | -0.77% | 3.52x | MODERATE 56/100 | EXTREME 85/100 | Do nothing |
| 3 | FIGHT/USD ⭐ | 0.04283 | 63.56 | +0.68% | 1.64x | STRONG 82/100 | HIGH 66/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.74968 | 61.38 | +0.08% | 1.20x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1392.56 | 54.50 | +0.01% | 0.49x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | XAUT/USD | 3658.8 | 49.30 | -0.11% | 6.01x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 7 | ALGO/USD | 0.09228 | 43.06 | -0.07% | 0.51x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | CAP/USD | 0.129315 | 33.42 | +0.19% | 0.14x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 9 | MON/USD | 0.00735 | 31.21 | -0.54% | 0.85x | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.04229 | 62.75 | +0.68% | 1.64x | 2660 | STRONG 71/100 | VERY_HIGH 82/100 | Watch |
| 2 | QNT/USD ⭐ | 112.66 | 58.79 | +1.77% | 33.04x | 5599 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.74972 | 55.76 | +0.08% | 1.20x | 23758 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** QNT/USD, FIGHT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
