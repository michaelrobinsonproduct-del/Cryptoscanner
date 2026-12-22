# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T03:22:34.744277+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50962041588
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b3f4dffdda58fd5b83e351647a87d5af21db106 (atomic ledger/results publication)
**Ledger generation:** 4963 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09741 | 72.991 | 57.786 | +1.06% | +0.04% | 5.31x | 9.2 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.08233 | 69.911 | 49.694 | +2.58% | +1.04% | 6.45x | 7.3 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15425 | 67.844 | 79.335 | +4.45% | -1.42% | 0.56x | 13.6 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | VVV/USD | 30 | 66.292 | 71.950 | +3.06% | -0.22% | 0.55x | 9.0 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XBT/USD | 45569.9 | 65.287 | 63.889 | +1.27% | +0.08% | 1.10x | 0.0 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ZEC/USD | 619.66 | 63.513 | 64.715 | +1.71% | -0.26% | 1.01x | 4.5 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | BCH/USD | 184.12 | 60.508 | 63.343 | +4.35% | +1.20% | 0.12x | 8.1 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0479317 | 59.831 | 43.981 | +0.50% | +0.17% | 3.53x | 0.6 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1504.89 | 57.004 | 63.975 | +1.29% | -0.10% | 0.35x | 0.1 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.11185 | 55.260 | 50.924 | +0.41% | +0.07% | 1.40x | 0.1 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 167.9982 | 55.118 | 51.255 | +0.73% | -0.18% | 1.48x | 6.1 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 12 | LTC/USD | 41.89 | 52.097 | 55.333 | +0.55% | -0.21% | 0.78x | 2.4 | 2026-12-22T03:22:28.096193+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 79.335 | 0.15425 | -1.42% | 0.56x |
| 2 | VVV/USD | 71.950 | 30 | -0.22% | 0.55x |
| 3 | ZEC/USD | 64.715 | 619.66 | -0.26% | 1.01x |
| 4 | ETH/USD | 63.975 | 1504.89 | -0.10% | 0.35x |
| 5 | XBT/USD | 63.889 | 45569.9 | +0.08% | 1.10x |
| 6 | BCH/USD | 63.343 | 184.12 | +1.20% | 0.12x |
| 7 | ALGO/USD | 57.786 | 0.09741 | +0.04% | 5.31x |
| 8 | LTC/USD | 55.333 | 41.89 | -0.21% | 0.78x |
| 9 | TAO/USD | 51.255 | 167.9982 | -0.18% | 1.48x |
| 10 | XLM/USD | 50.924 | 0.11185 | +0.07% | 1.40x |
| 11 | CC/USD | 49.694 | 0.08233 | +1.04% | 6.45x |
| 12 | XDG/USD | 43.981 | 0.0479317 | +0.17% | 3.53x |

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

- Persisted scans: 4963; predictions: 48271; observations: 2998768.
- Matured sampled outcomes across 1/6/24/48h: 141843; gap abstentions: 48587. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50962041588 · **Generation:** 4963 · **Legacy run:** 50962041588
**Main quote time:** 2026-12-22T03:22:34.744277+00:00 · **Legacy report time:** 2026-12-22T03:23:18.210247+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09741 | 72.99 | +0.04% | 5.31x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.08233 | 69.91 | +1.04% | 6.45x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ONDO/USD | 0.15425 | 67.84 | -1.42% | 0.56x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 4 | VVV/USD | 30 | 66.29 | -0.22% | 0.55x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | XBT/USD ⭐ | 45569.9 | 65.29 | +0.08% | 1.10x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | ZEC/USD | 619.66 | 63.51 | -0.26% | 1.01x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | BCH/USD | 184.12 | 60.51 | +1.20% | 0.12x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.0479317 | 59.83 | +0.17% | 3.53x | STRONG 75/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1504.89 | 57.00 | -0.10% | 0.35x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XLM/USD | 0.11185 | 55.26 | +0.07% | 1.40x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 167.9982 | 55.12 | -0.18% | 1.48x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 12 | LTC/USD | 41.89 | 52.10 | -0.21% | 0.78x | WEAK 31/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08237 | 75.55 | +1.04% | 6.45x | 4267 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 45576.8 | 68.04 | +0.08% | 1.10x | 156552 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | XRP/USD | 0.75568 | 57.37 | +0.08% | 1.93x | 32765 | MODERATE 64/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
