# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T18:42:58.812358+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51990661607
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 20f703ed8fc4824c46ced6be35bb141fafa9c793 (atomic ledger/results publication)
**Ledger generation:** 5499 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 181.1806 | 101.960 | 82.010 | +4.29% | +0.99% | 14.26x | 6.0 | 2026-12-26T18:42:53.775130+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.108067 | 68.826 | 53.835 | +3.14% | -0.00% | 3.21x | 9.1 | 2026-12-26T18:42:53.775130+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 3 | UNI/USD | 4.4985 | 53.742 | 38.453 | +0.62% | +0.06% | 83.15x | 6.5 | 2026-12-26T18:42:53.775130+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.08948 | 52.679 | 39.279 | +0.87% | +0.34% | 2.17x | 7.8 | 2026-12-26T18:42:53.775130+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VVV/USD | 33.341 | 45.885 | 54.030 | +2.76% | -0.67% | 0.52x | 5.4 | 2026-12-26T18:42:53.775130+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | FUN/USD | 0.00899 | 45.558 | 51.736 | +4.53% | -0.22% | 0.49x | 22.2 | 2026-12-26T18:42:53.775130+00:00 | Not calibrated | WEAK 18/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | TON/USD | 0.738 | 13.649 | 21.514 | +0.55% | +0.00% | 0.21x | 27.1 | 2026-12-26T18:42:53.775130+00:00 | Not calibrated | WEAK 17/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 82.010 | 181.1806 | +0.99% | 14.26x |
| 2 | VVV/USD | 54.030 | 33.341 | -0.67% | 0.52x |
| 3 | CAP/USD | 53.835 | 0.108067 | -0.00% | 3.21x |
| 4 | FUN/USD | 51.736 | 0.00899 | -0.22% | 0.49x |
| 5 | CC/USD | 39.279 | 0.08948 | +0.34% | 2.17x |
| 6 | UNI/USD | 38.453 | 4.4985 | +0.06% | 83.15x |
| 7 | TON/USD | 21.514 | 0.738 | +0.00% | 0.21x |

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

- Persisted scans: 5499; predictions: 53212; observations: 3320705.
- Matured sampled outcomes across 1/6/24/48h: 160550; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51990661607 · **Generation:** 5499 · **Legacy run:** 51990661607
**Main quote time:** 2026-12-26T18:42:58.812358+00:00 · **Legacy report time:** 2026-12-26T18:43:31.780774+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 181.1806 | 101.96 | +0.99% | 14.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD | 0.108067 | 68.83 | -0.00% | 3.21x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 3 | UNI/USD ⭐ | 4.4985 | 53.74 | +0.06% | 83.15x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.08948 | 52.68 | +0.34% | 2.17x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD | 33.341 | 45.89 | -0.67% | 0.52x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | FUN/USD | 0.00899 | 45.56 | -0.22% | 0.49x | WEAK 18/100 | EXTREME 100/100 | Do nothing |
| 7 | TON/USD | 0.738 | 13.65 | +0.00% | 0.21x | WEAK 17/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 181.2402 | 96.34 | +0.99% | 14.26x | 12193 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.4985 | 44.53 | +0.06% | 83.15x | 3268 | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.08936 | 40.75 | +0.34% | 2.17x | 9255 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, UNI/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
