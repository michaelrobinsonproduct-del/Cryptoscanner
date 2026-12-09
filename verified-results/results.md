# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T02:05:44.238806+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48209381322
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f76f20058ba698ab7fec59366afdd41b62b5ebcd (atomic ledger/results publication)
**Ledger generation:** 3483 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAT/USD | 0.002456 | 74.917 | 61.443 | +9.69% | +1.23% | 1.73x | 28.5 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | SOL/USD | 60.01 | 70.084 | 58.037 | +0.55% | +0.27% | 2.07x | 1.7 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 47670.4 | 66.818 | 60.564 | +0.80% | +0.32% | 1.47x | 0.0 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1435.2 | 64.267 | 58.307 | +0.48% | +0.35% | 1.42x | 0.1 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79237 | 58.670 | 58.237 | +0.49% | +0.33% | 0.88x | 0.4 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04461 | 51.566 | 44.554 | +0.47% | +0.65% | 1.37x | 2.2 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0486721 | 51.054 | 53.009 | +0.30% | +0.38% | 0.61x | 0.7 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XLM/USD | 0.121966 | 50.927 | 50.575 | +0.57% | +0.39% | 0.84x | 2.2 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | APE/USD | 0.04182 | 44.588 | 49.267 | +3.85% | +0.14% | 0.46x | 21.5 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | CRV/USD | 0.12944 | 44.138 | 37.730 | +0.45% | +0.24% | 1.52x | 9.3 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BNB/USD | 447.7 | 40.298 | 38.883 | +0.39% | +0.35% | 0.97x | 2.2 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | AUD/USD | 0.65925 | 40.266 | 49.409 | +0.29% | +0.08% | 0.05x | 1.4 | 2026-12-09T02:05:36.285766+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAT/USD | 61.443 | 0.002456 | +1.23% | 1.73x |
| 2 | XBT/USD | 60.564 | 47670.4 | +0.32% | 1.47x |
| 3 | ETH/USD | 58.307 | 1435.2 | +0.35% | 1.42x |
| 4 | XRP/USD | 58.237 | 0.79237 | +0.33% | 0.88x |
| 5 | SOL/USD | 58.037 | 60.01 | +0.27% | 2.07x |
| 6 | XDG/USD | 53.009 | 0.0486721 | +0.38% | 0.61x |
| 7 | XLM/USD | 50.575 | 0.121966 | +0.39% | 0.84x |
| 8 | AUD/USD | 49.409 | 0.65925 | +0.08% | 0.05x |
| 9 | APE/USD | 49.267 | 0.04182 | +0.14% | 0.46x |
| 10 | NIGHT/USD | 44.554 | 0.04461 | +0.65% | 1.37x |
| 11 | BNB/USD | 38.883 | 447.7 | +0.35% | 0.97x |
| 12 | CRV/USD | 37.730 | 0.12944 | +0.24% | 1.52x |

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

- Persisted scans: 3483; predictions: 32680; observations: 2111558.
- Matured sampled outcomes across 1/6/24/48h: 92398; gap abstentions: 35251. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48209381322 · **Generation:** 3483 · **Legacy run:** 48209381322
**Main quote time:** 2026-12-09T02:05:44.238806+00:00 · **Legacy report time:** 2026-12-09T02:06:21.151717+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAT/USD | 0.002456 | 74.92 | +1.23% | 1.73x | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 2 | SOL/USD ⭐ | 60.01 | 70.08 | +0.27% | 2.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47670.4 | 66.82 | +0.32% | 1.47x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1435.2 | 64.27 | +0.35% | 1.42x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD | 0.79237 | 58.67 | +0.33% | 0.88x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.04461 | 51.57 | +0.65% | 1.37x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD | 0.0486721 | 51.05 | +0.38% | 0.61x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | XLM/USD | 0.121966 | 50.93 | +0.39% | 0.84x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | APE/USD | 0.04182 | 44.59 | +0.14% | 0.46x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 10 | CRV/USD | 0.12944 | 44.14 | +0.24% | 1.52x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 11 | BNB/USD | 447.7 | 40.30 | +0.35% | 0.97x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | AUD/USD | 0.65925 | 40.27 | +0.08% | 0.05x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47627.6 | 63.25 | +0.32% | 1.47x | 134276 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 59.97 | 59.58 | +0.27% | 2.07x | 39406 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1433.44 | 58.84 | +0.35% | 1.42x | 45950 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 59.47 | 49.29 | +0.05% | 1.21x | 13088 | MODERATE 50/100 | HIGH 62/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04458 | 48.25 | +0.65% | 1.37x | 26926 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, XBT/USD, ETH/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
