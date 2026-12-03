# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T14:09:13.343336+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47122559550
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** e359e8c9f4dfe5d274749b651e14689fa1203177 (atomic ledger/results publication)
**Ledger generation:** 2869 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 804.01 | 110.733 | 76.653 | +4.43% | +3.82% | 2.55x | 18.7 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8347 | 101.966 | 78.739 | +7.62% | +3.05% | 1.80x | 12.0 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.3459 | 85.883 | 94.317 | +6.51% | -0.64% | 0.48x | 11.4 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | BAT/USD | 0.07504 | 84.006 | 63.056 | +5.94% | +1.19% | 2.66x | 21.4 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | CT/USD | 0.1445 | 73.156 | 69.700 | +7.43% | +0.62% | 1.03x | 13.8 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | INJ/USD | 6.302 | 68.660 | 74.093 | +4.61% | +0.50% | 0.20x | 6.4 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PAXG/USD | 3730.26 | 66.978 | 73.750 | +2.78% | -0.12% | 0.39x | 1.4 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | CLOUD/USD | 0.0547 | 55.536 | 56.633 | +4.99% | +0.18% | 0.80x | 18.3 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04794 | 55.367 | 47.197 | +0.55% | +1.54% | 1.05x | 8.4 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XPL/USD | 0.04701 | 54.332 | 53.958 | +3.43% | +0.30% | 0.89x | 6.4 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 11 | SHX/USD | 0.003301 | 52.482 | 35.657 | +3.16% | +0.36% | 4.41x | 36.4 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | XAUT/USD | 3727.5 | 52.011 | 55.813 | +2.63% | -0.14% | 0.69x | 1.6 | 2026-12-03T14:09:06.473908+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 94.317 | 3.3459 | -0.64% | 0.48x |
| 2 | TRUMP/USD | 78.739 | 0.8347 | +3.05% | 1.80x |
| 3 | ZEC/USD | 76.653 | 804.01 | +3.82% | 2.55x |
| 4 | INJ/USD | 74.093 | 6.302 | +0.50% | 0.20x |
| 5 | PAXG/USD | 73.750 | 3730.26 | -0.12% | 0.39x |
| 6 | CT/USD | 69.700 | 0.1445 | +0.62% | 1.03x |
| 7 | BAT/USD | 63.056 | 0.07504 | +1.19% | 2.66x |
| 8 | CLOUD/USD | 56.633 | 0.0547 | +0.18% | 0.80x |
| 9 | XAUT/USD | 55.813 | 3727.5 | -0.14% | 0.69x |
| 10 | XPL/USD | 53.958 | 0.04701 | +0.30% | 0.89x |
| 11 | NIGHT/USD | 47.197 | 0.04794 | +1.54% | 1.05x |
| 12 | SHX/USD | 35.657 | 0.003301 | +0.36% | 4.41x |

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

- Persisted scans: 2869; predictions: 26131; observations: 1740177.
- Matured sampled outcomes across 1/6/24/48h: 72770; gap abstentions: 27375. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 395 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47122559550 · **Generation:** 2869 · **Legacy run:** 47122559550
**Main quote time:** 2026-12-03T14:09:13.343336+00:00 · **Legacy report time:** 2026-12-03T14:10:09.318187+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 804.01 | 110.73 | +3.82% | 2.55x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8347 | 101.97 | +3.05% | 1.80x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 3 | NEAR/USD | 3.3459 | 85.88 | -0.64% | 0.48x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 4 | BAT/USD ⭐ | 0.07504 | 84.01 | +1.19% | 2.66x | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 5 | CT/USD ⭐ | 0.1445 | 73.16 | +0.62% | 1.03x | STRONG 77/100 | VERY_HIGH 80/100 | Watch |
| 6 | INJ/USD | 6.302 | 68.66 | +0.50% | 0.20x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | PAXG/USD | 3730.26 | 66.98 | -0.12% | 0.39x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | CLOUD/USD | 0.0547 | 55.54 | +0.18% | 0.80x | WEAK 43/100 | VERY_HIGH 80/100 | Watch |
| 9 | NIGHT/USD | 0.04794 | 55.37 | +1.54% | 1.05x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | XPL/USD ⭐ | 0.04701 | 54.33 | +0.30% | 0.89x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 11 | SHX/USD | 0.003301 | 52.48 | +0.36% | 4.41x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 12 | XAUT/USD | 3727.5 | 52.01 | -0.14% | 0.69x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 818.41 | 100.00 | +8.41% | 3.08x | 56191 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8327 | 87.68 | +5.29% | 1.96x | 7011 | STRONG 94/100 | VERY_HIGH 71/100 | Watch |
| 3 | BAT/USD ⭐ | 0.07488 | 87.28 | +2.84% | 3.09x | 2686 | STRONG 99/100 | VERY_HIGH 72/100 | Watch |
| 4 | CT/USD ⭐ | 0.145 | 80.21 | +0.42% | 4.06x | 2778 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 5 | XPL/USD ⭐ | 0.0469 | 79.97 | +1.10% | 6.66x | 4534 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | OP/USD | 0.07325 | 62.81 | +1.78% | 1.16x | 2627 | MODERATE 66/100 | HIGH 67/100 | Watch |
| 7 | ZBCN/USD | 0.001596 | 59.53 | +1.72% | 1.59x | 4537 | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ZEC/USD, TRUMP/USD, BAT/USD, CT/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
