# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T20:53:59.339451+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52610907815
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2c0adb21ea15078e056cabaaa76a7bf87b67559a (atomic ledger/results publication)
**Ledger generation:** 5850 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 852.54 | 102.230 | 83.135 | +4.35% | +0.82% | 2.57x | 4.6 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.11222 | 88.588 | 90.053 | +5.26% | -0.56% | 1.13x | 3.6 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2525 | 83.628 | 67.471 | +2.10% | +0.23% | 4.67x | 4.4 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.05776 | 74.909 | 83.719 | +5.98% | -0.94% | 0.59x | 8.7 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4469 | 74.302 | 78.738 | +6.55% | +0.06% | 0.53x | 6.2 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | GENIUS/USD | 0.2108 | 69.197 | 66.586 | +11.36% | +1.79% | 0.37x | 19.0 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | WIF/USD | 0.1136 | 61.596 | 53.415 | +3.84% | +0.09% | 1.77x | 8.8 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 8 | TRX/USD | 0.286585 | 56.730 | 41.669 | +0.81% | +0.01% | 2.74x | 2.0 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CAP/USD | 0.103687 | 51.096 | 60.221 | +3.91% | -0.24% | 0.21x | 0.1 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | ANTS/USD | 0.4557 | 43.204 | 29.736 | +0.46% | -0.31% | 4.81x | 8.8 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ZAMA/USD | 0.02973 | 39.286 | 48.633 | +2.73% | +0.00% | 0.07x | 3.4 | 2026-12-29T20:53:53.285441+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.053 | 0.11222 | -0.56% | 1.13x |
| 2 | STRK/USD | 83.719 | 0.05776 | -0.94% | 0.59x |
| 3 | ZEC/USD | 83.135 | 852.54 | +0.82% | 2.57x |
| 4 | PEARL/USD | 78.738 | 1.4469 | +0.06% | 0.53x |
| 5 | NEAR/USD | 67.471 | 2.2525 | +0.23% | 4.67x |
| 6 | GENIUS/USD | 66.586 | 0.2108 | +1.79% | 0.37x |
| 7 | CAP/USD | 60.221 | 0.103687 | -0.24% | 0.21x |
| 8 | WIF/USD | 53.415 | 0.1136 | +0.09% | 1.77x |
| 9 | ZAMA/USD | 48.633 | 0.02973 | +0.00% | 0.07x |
| 10 | TRX/USD | 41.669 | 0.286585 | +0.01% | 2.74x |
| 11 | ANTS/USD | 29.736 | 0.4557 | -0.31% | 4.81x |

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

- Persisted scans: 5850; predictions: 56266; observations: 3532851.
- Matured sampled outcomes across 1/6/24/48h: 171328; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1152 (sampled only; not a success-rate estimate).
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

**Writer:** 52610907815 · **Generation:** 5850 · **Legacy run:** 52610907815
**Main quote time:** 2026-12-29T20:53:59.339451+00:00 · **Legacy report time:** 2026-12-29T20:54:42.544969+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 852.54 | 102.23 | +0.82% | 2.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.11222 | 88.59 | -0.56% | 1.13x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2525 | 83.63 | +0.23% | 4.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD | 0.05776 | 74.91 | -0.94% | 0.59x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | PEARL/USD | 1.4469 | 74.30 | +0.06% | 0.53x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | GENIUS/USD | 0.2108 | 69.20 | +1.79% | 0.37x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 7 | WIF/USD | 0.1136 | 61.60 | +0.09% | 1.77x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 8 | TRX/USD | 0.286585 | 56.73 | +0.01% | 2.74x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | CAP/USD | 0.103687 | 51.10 | -0.24% | 0.21x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | ANTS/USD | 0.4557 | 43.20 | -0.31% | 4.81x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 11 | ZAMA/USD | 0.02973 | 39.29 | +0.00% | 0.07x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 853.29 | 100.00 | +0.82% | 2.57x | 44517 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2525 | 74.34 | +0.23% | 4.67x | 14692 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
