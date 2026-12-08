# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T20:03:43.779608+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48148527361
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9f4e7b19ac29b4ce139f972740650d6c92d680f (atomic ledger/results publication)
**Ledger generation:** 3447 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 340.53 | 89.399 | 95.886 | +7.82% | +0.04% | 0.33x | 8.2 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.745e-06 | 75.114 | 74.715 | +4.32% | -0.61% | 1.35x | 5.4 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0490088 | 75.024 | 61.546 | +0.97% | -0.30% | 3.02x | 0.4 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SENT/USD | 0.024226 | 75.008 | 71.746 | +8.70% | +0.16% | 1.24x | 7.8 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | AAVE/USD | 90.66 | 71.879 | 81.884 | +6.81% | -0.24% | 0.12x | 6.6 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | HYPE/USD | 59.54 | 71.632 | 75.481 | +3.05% | -0.23% | 0.73x | 1.7 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 59.96 | 67.590 | 64.352 | +1.46% | -0.55% | 1.60x | 1.7 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5912 | 67.171 | 53.099 | +0.42% | -0.19% | 2.56x | 3.4 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ZEC/USD | 760.72 | 67.053 | 71.408 | +2.85% | -0.21% | 0.67x | 7.1 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | STBL/USD | 0.015457 | 61.562 | 65.669 | +11.12% | +0.20% | 0.49x | 21.4 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | XBT/USD | 47631.3 | 60.894 | 58.405 | +0.49% | +0.07% | 1.22x | 0.0 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | AKE/USD | 0.00061452 | 54.450 | 63.836 | +11.51% | -2.15% | 1.14x | 27.8 | 2026-12-08T20:03:35.427003+00:00 | Not calibrated | WEAK 27/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.886 | 340.53 | +0.04% | 0.33x |
| 2 | AAVE/USD | 81.884 | 90.66 | -0.24% | 0.12x |
| 3 | HYPE/USD | 75.481 | 59.54 | -0.23% | 0.73x |
| 4 | PEPE/USD | 74.715 | 3.745e-06 | -0.61% | 1.35x |
| 5 | SENT/USD | 71.746 | 0.024226 | +0.16% | 1.24x |
| 6 | ZEC/USD | 71.408 | 760.72 | -0.21% | 0.67x |
| 7 | STBL/USD | 65.669 | 0.015457 | +0.20% | 0.49x |
| 8 | SOL/USD | 64.352 | 59.96 | -0.55% | 1.60x |
| 9 | AKE/USD | 63.836 | 0.00061452 | -2.15% | 1.14x |
| 10 | XDG/USD | 61.546 | 0.0490088 | -0.30% | 3.02x |
| 11 | XBT/USD | 58.405 | 47631.3 | +0.07% | 1.22x |
| 12 | SUI/USD | 53.099 | 0.5912 | -0.19% | 2.56x |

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

- Persisted scans: 3447; predictions: 32284; observations: 2090228.
- Matured sampled outcomes across 1/6/24/48h: 91831; gap abstentions: 34842. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48148527361 · **Generation:** 3447 · **Legacy run:** 48148527361
**Main quote time:** 2026-12-08T20:03:43.779608+00:00 · **Legacy report time:** 2026-12-08T20:04:14.819484+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 340.53 | 89.40 | +0.04% | 0.33x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 2 | PEPE/USD | 3.745e-06 | 75.11 | -0.61% | 1.35x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0490088 | 75.02 | -0.30% | 3.02x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | SENT/USD ⭐ | 0.024226 | 75.01 | +0.16% | 1.24x | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 5 | AAVE/USD | 90.66 | 71.88 | -0.24% | 0.12x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | HYPE/USD | 59.54 | 71.63 | -0.23% | 0.73x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 59.96 | 67.59 | -0.55% | 1.60x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.5912 | 67.17 | -0.19% | 2.56x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | ZEC/USD | 760.72 | 67.05 | -0.21% | 0.67x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 10 | STBL/USD | 0.015457 | 61.56 | +0.20% | 0.49x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 11 | XBT/USD | 47631.3 | 60.89 | +0.07% | 1.22x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 12 | AKE/USD | 0.00061452 | 54.45 | -2.15% | 1.14x | WEAK 27/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02575 | 81.38 | +0.23% | 2.70x | 4379 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.024226 | 73.65 | +0.16% | 1.24x | 3648 | STRONG 72/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
