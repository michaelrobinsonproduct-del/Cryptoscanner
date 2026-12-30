# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T00:58:10.598561+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52649898601
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 667c98bbe62d2b55ea83f4b3076820b0c87f00cd (atomic ledger/results publication)
**Ledger generation:** 5875 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 180.4906 | 79.137 | 64.058 | +1.89% | +0.02% | 3.83x | 8.4 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 65.01 | 69.260 | 56.716 | +0.35% | +0.19% | 2.16x | 1.5 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05951 | 69.141 | 45.423 | +1.41% | +1.74% | 3.56x | 20.2 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CC/USD | 0.09186 | 65.564 | 67.370 | +2.55% | +0.26% | 0.69x | 1.1 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 36.062 | 63.609 | 58.707 | +1.14% | +0.09% | 1.45x | 8.6 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 4.5562 | 63.344 | 52.223 | +0.95% | -0.07% | 2.15x | 6.4 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.3317 | 58.559 | 67.814 | +2.29% | -0.78% | 0.47x | 6.4 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.04134 | 55.883 | 47.916 | +1.30% | +0.63% | 1.48x | 14.5 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.123063 | 53.407 | 39.032 | +0.36% | -0.12% | 7.78x | 7.2 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | QNT/USD | 113.99 | 52.881 | 36.163 | +0.37% | +0.34% | 5.66x | 7.9 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ZEC/USD | 869.73 | 50.322 | 57.693 | +0.57% | +0.01% | 0.26x | 2.5 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XMR/USD | 398.19 | 46.054 | 44.889 | +0.52% | -0.05% | 1.14x | 6.5 | 2026-12-30T00:58:02.693380+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 67.814 | 2.3317 | -0.78% | 0.47x |
| 2 | CC/USD | 67.370 | 0.09186 | +0.26% | 0.69x |
| 3 | TAO/USD | 64.058 | 180.4906 | +0.02% | 3.83x |
| 4 | VVV/USD | 58.707 | 36.062 | +0.09% | 1.45x |
| 5 | ZEC/USD | 57.693 | 869.73 | +0.01% | 0.26x |
| 6 | HYPE/USD | 56.716 | 65.01 | +0.19% | 2.16x |
| 7 | UNI/USD | 52.223 | 4.5562 | -0.07% | 2.15x |
| 8 | NIGHT/USD | 47.916 | 0.04134 | +0.63% | 1.48x |
| 9 | STRK/USD | 45.423 | 0.05951 | +1.74% | 3.56x |
| 10 | XMR/USD | 44.889 | 398.19 | -0.05% | 1.14x |
| 11 | ADA/USD | 39.032 | 0.123063 | -0.12% | 7.78x |
| 12 | QNT/USD | 36.163 | 113.99 | +0.34% | 5.66x |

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

- Persisted scans: 5875; predictions: 56534; observations: 3547963.
- Matured sampled outcomes across 1/6/24/48h: 172236; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52649898601 · **Generation:** 5875 · **Legacy run:** 52649898601
**Main quote time:** 2026-12-30T00:58:10.598561+00:00 · **Legacy report time:** 2026-12-30T00:58:41.606520+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 180.4906 | 79.14 | +0.02% | 3.83x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 65.01 | 69.26 | +0.19% | 2.16x | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD ⭐ | 0.05951 | 69.14 | +1.74% | 3.56x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 4 | CC/USD | 0.09186 | 65.56 | +0.26% | 0.69x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD ⭐ | 36.062 | 63.61 | +0.09% | 1.45x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 4.5562 | 63.34 | -0.07% | 2.15x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.3317 | 58.56 | -0.78% | 0.47x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | NIGHT/USD ⭐ | 0.04134 | 55.88 | +0.63% | 1.48x | STRONG 78/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD | 0.123063 | 53.41 | -0.12% | 7.78x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | QNT/USD | 113.99 | 52.88 | +0.34% | 5.66x | STRONG 81/100 | HIGH 55/100 | Watch |
| 11 | ZEC/USD | 869.73 | 50.32 | +0.01% | 0.26x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | XMR/USD | 398.19 | 46.05 | -0.05% | 1.14x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05951 | 61.57 | +1.74% | 3.56x | 10149 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 65.01 | 58.39 | +0.19% | 2.16x | 19036 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04143 | 53.72 | +0.63% | 1.48x | 25206 | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD ⭐ | 36.062 | 52.78 | +0.09% | 1.45x | 15156 | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | PONS/USD | 0.1239 | 43.43 | +0.24% | 1.10x | 2768 | MODERATE 52/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** HYPE/USD, STRK/USD, VVV/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
