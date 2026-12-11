# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T15:26:05.195194+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48812222693
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2361efc9b72dfc97c6ad71790c35b472a3110b4a (atomic ledger/results publication)
**Ledger generation:** 3806 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10175 | 109.331 | 86.721 | +5.37% | +1.52% | 5.02x | 11.8 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 37.56 | 82.824 | 82.059 | +4.25% | +0.91% | 0.62x | 5.3 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.332 | 80.355 | 73.690 | +9.25% | +3.15% | 0.09x | 24.2 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 92/100 | Do nothing | WATCH |
| 4 | PONS/USD | 0.116 | 72.431 | 68.078 | +9.85% | +0.95% | 0.96x | 17.3 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025285 | 69.754 | 62.657 | +8.94% | +1.58% | 0.92x | 26.5 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | DOT/USD | 0.5462 | 68.812 | 49.157 | +2.46% | +1.03% | 2.45x | 3.7 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 7 | XLM/USD | 0.118847 | 59.032 | 53.547 | +1.32% | -0.45% | 1.77x | 6.1 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ATOM/USD | 1.0159 | 56.458 | 44.734 | +2.26% | +0.96% | 1.69x | 3.9 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0956 | 56.458 | 56.212 | +2.91% | +0.84% | 0.60x | 10.5 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TRX/USD | 0.269505 | 55.778 | 43.097 | +0.45% | +0.54% | 2.00x | 2.6 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XAUT/USD | 3675.8 | 53.501 | 37.711 | +0.51% | +0.16% | 7.41x | 0.5 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 12 | FHE/USD | 0.01923 | 53.314 | 57.618 | +7.31% | -0.21% | 0.67x | 36.6 | 2026-12-11T15:25:58.742959+00:00 | Not calibrated | WEAK 17/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.721 | 0.10175 | +1.52% | 5.02x |
| 2 | LTC/USD | 82.059 | 37.56 | +0.91% | 0.62x |
| 3 | GRASS/USD | 73.690 | 0.332 | +3.15% | 0.09x |
| 4 | PONS/USD | 68.078 | 0.116 | +0.95% | 0.96x |
| 5 | SENT/USD | 62.657 | 0.025285 | +1.58% | 0.92x |
| 6 | FHE/USD | 57.618 | 0.01923 | -0.21% | 0.67x |
| 7 | ENA/USD | 56.212 | 0.0956 | +0.84% | 0.60x |
| 8 | XLM/USD | 53.547 | 0.118847 | -0.45% | 1.77x |
| 9 | DOT/USD | 49.157 | 0.5462 | +1.03% | 2.45x |
| 10 | ATOM/USD | 44.734 | 1.0159 | +0.96% | 1.69x |
| 11 | TRX/USD | 43.097 | 0.269505 | +0.54% | 2.00x |
| 12 | XAUT/USD | 37.711 | 3675.8 | +0.16% | 7.41x |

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

- Persisted scans: 3806; predictions: 35923; observations: 2303740.
- Matured sampled outcomes across 1/6/24/48h: 102835; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 704 (sampled only; not a success-rate estimate).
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

**Writer:** 48812222693 · **Generation:** 3806 · **Legacy run:** 48812222693
**Main quote time:** 2026-12-11T15:26:05.195194+00:00 · **Legacy report time:** 2026-12-11T15:26:42.913459+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10175 | 109.33 | +1.52% | 5.02x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | LTC/USD | 37.56 | 82.82 | +0.91% | 0.62x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 3 | GRASS/USD | 0.332 | 80.36 | +3.15% | 0.09x | MODERATE 60/100 | EXTREME 92/100 | Do nothing |
| 4 | PONS/USD | 0.116 | 72.43 | +0.95% | 0.96x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 5 | SENT/USD | 0.025285 | 69.75 | +1.58% | 0.92x | MODERATE 55/100 | EXTREME 86/100 | Do nothing |
| 6 | DOT/USD ⭐ | 0.5462 | 68.81 | +1.03% | 2.45x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 7 | XLM/USD | 0.118847 | 59.03 | -0.45% | 1.77x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 8 | ATOM/USD | 1.0159 | 56.46 | +0.96% | 1.69x | STRONG 73/100 | HIGH 67/100 | Watch |
| 9 | ENA/USD | 0.0956 | 56.46 | +0.84% | 0.60x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 10 | TRX/USD | 0.269505 | 55.78 | +0.54% | 2.00x | STRONG 73/100 | HIGH 55/100 | Watch |
| 11 | XAUT/USD | 3675.8 | 53.50 | +0.16% | 7.41x | STRONG 72/100 | HIGH 60/100 | Watch |
| 12 | FHE/USD | 0.01923 | 53.31 | -0.21% | 0.67x | WEAK 17/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10175 | 97.57 | +1.52% | 5.02x | 16783 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5472 | 76.30 | +1.03% | 2.45x | 12146 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | TON/USD | 0.773 | 72.29 | +1.04% | 1.28x | 2230 | MODERATE 61/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ALGO/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
