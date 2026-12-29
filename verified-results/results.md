# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T07:23:14.257444+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52471772027
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 572bcfc7987653d38891d51ca5dd2d474b1c7a9a (atomic ledger/results publication)
**Ledger generation:** 5771 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10923 | 72.715 | 57.761 | +2.46% | -0.01% | 5.56x | 9.2 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.09759 | 72.459 | 49.589 | +3.07% | +1.57% | 2.57x | 10.3 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | STRONG 86/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 38.09 | 72.279 | 76.464 | +3.74% | -0.14% | 0.65x | 9.5 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ADA/USD | 0.123969 | 59.193 | 42.246 | +0.40% | +0.39% | 2.52x | 3.2 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2245 | 52.968 | 58.705 | +0.83% | +0.03% | 0.41x | 3.6 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZAMA/USD | 0.02986 | 44.750 | 51.399 | +3.18% | +0.40% | 0.13x | 3.3 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.04613 | 41.820 | 49.071 | +1.52% | +0.22% | 0.17x | 4.3 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TEL/USD | 0.001277 | 40.201 | 49.483 | +5.45% | -0.24% | 0.19x | 39.4 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.63285 | 39.913 | 47.748 | +0.68% | +0.07% | 0.18x | 2.1 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BCH/USD | 185.12 | 34.492 | 41.705 | +0.74% | +0.21% | 0.17x | 4.3 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.285987 | 32.382 | 41.023 | +0.60% | -0.02% | 0.15x | 1.3 | 2026-12-29T07:23:07.503996+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 76.464 | 38.09 | -0.14% | 0.65x |
| 2 | NEAR/USD | 58.705 | 2.2245 | +0.03% | 0.41x |
| 3 | ALGO/USD | 57.761 | 0.10923 | -0.01% | 5.56x |
| 4 | ZAMA/USD | 51.399 | 0.02986 | +0.40% | 0.13x |
| 5 | TRUST/USD | 49.589 | 0.09759 | +1.57% | 2.57x |
| 6 | TEL/USD | 49.483 | 0.001277 | -0.24% | 0.19x |
| 7 | HBAR/USD | 49.071 | 0.04613 | +0.22% | 0.17x |
| 8 | LINK/USD | 47.748 | 7.63285 | +0.07% | 0.18x |
| 9 | ADA/USD | 42.246 | 0.123969 | +0.39% | 2.52x |
| 10 | BCH/USD | 41.705 | 185.12 | +0.21% | 0.17x |
| 11 | TRX/USD | 41.023 | 0.285987 | -0.02% | 0.15x |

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

- Persisted scans: 5771; predictions: 55359; observations: 3485075.
- Matured sampled outcomes across 1/6/24/48h: 168554; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52471772027 · **Generation:** 5771 · **Legacy run:** 52471772027
**Main quote time:** 2026-12-29T07:23:14.257444+00:00 · **Legacy report time:** 2026-12-29T07:23:54.496428+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10923 | 72.72 | -0.01% | 5.56x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | TRUST/USD ⭐ | 0.09759 | 72.46 | +1.57% | 2.57x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 3 | VVV/USD | 38.09 | 72.28 | -0.14% | 0.65x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 4 | ADA/USD | 0.123969 | 59.19 | +0.39% | 2.52x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD | 2.2245 | 52.97 | +0.03% | 0.41x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZAMA/USD | 0.02986 | 44.75 | +0.40% | 0.13x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 7 | HBAR/USD | 0.04613 | 41.82 | +0.22% | 0.17x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | TEL/USD | 0.001277 | 40.20 | -0.24% | 0.19x | WEAK 10/100 | EXTREME 100/100 | Do nothing |
| 9 | LINK/USD | 7.63285 | 39.91 | +0.07% | 0.18x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 10 | BCH/USD | 185.12 | 34.49 | +0.21% | 0.17x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.285987 | 32.38 | -0.02% | 0.15x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.09762 | 74.88 | +1.57% | 2.57x | 5871 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
