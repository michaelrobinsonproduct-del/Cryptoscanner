# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T19:11:16.082849+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52592371927
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a8a79476cdc33b3dede0bda4259afec86d1a65ad (atomic ledger/results publication)
**Ledger generation:** 5840 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11344 | 90.631 | 95.879 | +6.41% | +0.28% | 0.33x | 7.9 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 852.5 | 87.965 | 85.331 | +4.34% | +1.00% | 0.76x | 0.1 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | STRK/USD | 0.0603 | 79.696 | 84.784 | +10.64% | +0.58% | 0.20x | 11.6 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZRX/USD | 0.0663 | 73.887 | 61.094 | +9.32% | +0.94% | 1.81x | 33.2 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | CC/USD | 0.09046 | 67.411 | 60.233 | +2.21% | +0.28% | 1.58x | 2.2 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2708 | 66.760 | 71.314 | +2.93% | +0.16% | 0.46x | 8.4 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | GENIUS/USD | 0.2047 | 57.344 | 63.665 | +8.14% | -0.15% | 0.44x | 24.4 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | FIGHT/USD | 0.02113 | 46.445 | 60.426 | +9.94% | -1.26% | 0.23x | 37.7 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | WEAK 13/100 | EXTREME 97/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.3947 | 45.161 | 51.417 | +2.70% | +0.06% | 0.34x | 7.9 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003222 | 43.360 | 43.548 | +1.61% | -1.68% | 1.82x | 15.5 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.286483 | 43.307 | 42.093 | +0.77% | +0.01% | 1.12x | 1.2 | 2026-12-29T19:11:07.502071+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.879 | 0.11344 | +0.28% | 0.33x |
| 2 | ZEC/USD | 85.331 | 852.5 | +1.00% | 0.76x |
| 3 | STRK/USD | 84.784 | 0.0603 | +0.58% | 0.20x |
| 4 | NEAR/USD | 71.314 | 2.2708 | +0.16% | 0.46x |
| 5 | GENIUS/USD | 63.665 | 0.2047 | -0.15% | 0.44x |
| 6 | ZRX/USD | 61.094 | 0.0663 | +0.94% | 1.81x |
| 7 | FIGHT/USD | 60.426 | 0.02113 | -1.26% | 0.23x |
| 8 | CC/USD | 60.233 | 0.09046 | +0.28% | 1.58x |
| 9 | PEARL/USD | 51.417 | 1.3947 | +0.06% | 0.34x |
| 10 | PENGU/USD | 43.548 | 0.003222 | -1.68% | 1.82x |
| 11 | TRX/USD | 42.093 | 0.286483 | +0.01% | 1.12x |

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

- Persisted scans: 5840; predictions: 56149; observations: 3526809.
- Matured sampled outcomes across 1/6/24/48h: 170975; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52592371927 · **Generation:** 5840 · **Legacy run:** 52592371927
**Main quote time:** 2026-12-29T19:11:16.082849+00:00 · **Legacy report time:** 2026-12-29T19:11:49.603396+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11344 | 90.63 | +0.28% | 0.33x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 852.5 | 87.96 | +1.00% | 0.76x | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD | 0.0603 | 79.70 | +0.58% | 0.20x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZRX/USD ⭐ | 0.0663 | 73.89 | +0.94% | 1.81x | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 5 | CC/USD ⭐ | 0.09046 | 67.41 | +0.28% | 1.58x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | NEAR/USD | 2.2708 | 66.76 | +0.16% | 0.46x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 7 | GENIUS/USD | 0.2047 | 57.34 | -0.15% | 0.44x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 8 | FIGHT/USD | 0.02113 | 46.44 | -1.26% | 0.23x | WEAK 13/100 | EXTREME 97/100 | Do nothing |
| 9 | PEARL/USD | 1.3947 | 45.16 | +0.06% | 0.34x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 10 | PENGU/USD | 0.003222 | 43.36 | -1.68% | 1.82x | WEAK 37/100 | VERY_HIGH 71/100 | Do nothing |
| 11 | TRX/USD | 0.286483 | 43.31 | +0.01% | 1.12x | MODERATE 47/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD | 0.3361 | 82.30 | +0.51% | 4.96x | 2633 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 2 | ZRX/USD ⭐ | 0.06622 | 77.68 | +0.94% | 1.81x | 4091 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 3 | CC/USD ⭐ | 0.09049 | 67.79 | +0.28% | 1.58x | 13469 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZRX/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
