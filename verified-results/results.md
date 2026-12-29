# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T13:24:29.872465+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52529253768
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b1585e1598da7f70aba53efb2f3df6b59b48bedf (atomic ledger/results publication)
**Ledger generation:** 5807 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09427 | 102.645 | 88.386 | +6.52% | -0.15% | 3.47x | 5.3 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 38.735 | 87.589 | 89.746 | +5.50% | -0.26% | 0.92x | 7.5 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | AKE/USD | 0.00039894 | 78.805 | 65.529 | +7.30% | -0.34% | 3.74x | 22.8 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2363 | 72.478 | 62.539 | +1.36% | -0.42% | 2.20x | 4.0 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10828 | 68.517 | 50.863 | +1.57% | +0.53% | 9.67x | 10.2 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 39.97 | 63.888 | 56.386 | +0.38% | +0.18% | 1.66x | 2.5 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.779e-06 | 52.989 | 38.518 | +0.67% | -0.11% | 4.52x | 5.3 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ZEC/USD | 821.62 | 52.595 | 57.959 | +0.56% | +0.08% | 0.42x | 1.9 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.285944 | 49.921 | 41.156 | +0.58% | +0.12% | 1.82x | 1.1 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ANTS/USD | 0.4812 | 47.387 | 58.073 | +6.08% | -1.62% | 0.74x | 31.3 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | WEAK 19/100 | EXTREME 100/100 | Do nothing | WATCH |
| 11 | ZAMA/USD | 0.02958 | 45.285 | 43.292 | +2.21% | +0.48% | 0.96x | 6.8 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2382 | 38.730 | 31.954 | +0.46% | +0.25% | 1.55x | 4.2 | 2026-12-29T13:24:20.771727+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.746 | 38.735 | -0.26% | 0.92x |
| 2 | CC/USD | 88.386 | 0.09427 | -0.15% | 3.47x |
| 3 | AKE/USD | 65.529 | 0.00039894 | -0.34% | 3.74x |
| 4 | NEAR/USD | 62.539 | 2.2363 | -0.42% | 2.20x |
| 5 | ANTS/USD | 58.073 | 0.4812 | -1.62% | 0.74x |
| 6 | ZEC/USD | 57.959 | 821.62 | +0.08% | 0.42x |
| 7 | LTC/USD | 56.386 | 39.97 | +0.18% | 1.66x |
| 8 | ALGO/USD | 50.863 | 0.10828 | +0.53% | 9.67x |
| 9 | ZAMA/USD | 43.292 | 0.02958 | +0.48% | 0.96x |
| 10 | TRX/USD | 41.156 | 0.285944 | +0.12% | 1.82x |
| 11 | PEPE/USD | 38.518 | 3.779e-06 | -0.11% | 4.52x |
| 12 | TIA/USD | 31.954 | 0.2382 | +0.25% | 1.55x |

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

- Persisted scans: 5807; predictions: 55766; observations: 3506852.
- Matured sampled outcomes across 1/6/24/48h: 169726; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52529253768 · **Generation:** 5807 · **Legacy run:** 52529253768
**Main quote time:** 2026-12-29T13:24:29.872465+00:00 · **Legacy report time:** 2026-12-29T13:25:10.852525+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09427 | 102.64 | -0.15% | 3.47x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 38.735 | 87.59 | -0.26% | 0.92x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | AKE/USD | 0.00039894 | 78.81 | -0.34% | 3.74x | MODERATE 59/100 | VERY_HIGH 78/100 | Watch |
| 4 | NEAR/USD | 2.2363 | 72.48 | -0.42% | 2.20x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.10828 | 68.52 | +0.53% | 9.67x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 6 | LTC/USD | 39.97 | 63.89 | +0.18% | 1.66x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | PEPE/USD | 3.779e-06 | 52.99 | -0.11% | 4.52x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 8 | ZEC/USD | 821.62 | 52.59 | +0.08% | 0.42x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.285944 | 49.92 | +0.12% | 1.82x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 10 | ANTS/USD | 0.4812 | 47.39 | -1.62% | 0.74x | WEAK 19/100 | EXTREME 100/100 | Do nothing |
| 11 | ZAMA/USD | 0.02958 | 45.28 | +0.48% | 0.96x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 12 | TIA/USD | 0.2382 | 38.73 | +0.25% | 1.55x | MODERATE 64/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.05606 | 74.60 | +1.54% | 7.80x | 6867 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10833 | 53.63 | +0.44% | 1.49x | 7465 | STRONG 77/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
