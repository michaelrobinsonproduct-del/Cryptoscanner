# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T21:29:08.651015+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48164844275
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7357e17484e455f0830d4e3277b237de8b98bb3d (atomic ledger/results publication)
**Ledger generation:** 3455 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 339.98 | 98.740 | 95.004 | +7.64% | -0.21% | 1.48x | 10.0 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.77e-06 | 86.770 | 79.397 | +5.01% | +0.00% | 1.74x | 5.3 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 59.72 | 78.211 | 77.666 | +3.36% | +0.25% | 0.93x | 1.7 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 59.94 | 74.803 | 64.115 | +1.42% | +0.12% | 2.01x | 1.7 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 764.34 | 72.671 | 75.444 | +3.34% | +0.21% | 0.62x | 5.9 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 35.35 | 62.865 | 59.979 | +0.91% | +0.06% | 1.26x | 2.8 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TRX/USD | 0.268929 | 58.017 | 43.941 | +1.15% | +0.10% | 2.36x | 1.8 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79099 | 53.575 | 58.538 | +0.53% | +0.21% | 0.40x | 0.4 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0488596 | 51.493 | 59.599 | +0.66% | -0.23% | 0.31x | 0.0 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ONDO/USD | 0.22636 | 31.932 | 35.306 | +0.38% | +0.37% | 0.48x | 5.7 | 2026-12-08T21:29:02.151606+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.004 | 339.98 | -0.21% | 1.48x |
| 2 | PEPE/USD | 79.397 | 3.77e-06 | +0.00% | 1.74x |
| 3 | HYPE/USD | 77.666 | 59.72 | +0.25% | 0.93x |
| 4 | ZEC/USD | 75.444 | 764.34 | +0.21% | 0.62x |
| 5 | SOL/USD | 64.115 | 59.94 | +0.12% | 2.01x |
| 6 | LTC/USD | 59.979 | 35.35 | +0.06% | 1.26x |
| 7 | XDG/USD | 59.599 | 0.0488596 | -0.23% | 0.31x |
| 8 | XRP/USD | 58.538 | 0.79099 | +0.21% | 0.40x |
| 9 | TRX/USD | 43.941 | 0.268929 | +0.10% | 2.36x |
| 10 | ONDO/USD | 35.306 | 0.22636 | +0.37% | 0.48x |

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

- Persisted scans: 3455; predictions: 32375; observations: 2094961.
- Matured sampled outcomes across 1/6/24/48h: 91939; gap abstentions: 34938. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48164844275 · **Generation:** 3455 · **Legacy run:** 48164844275
**Main quote time:** 2026-12-08T21:29:08.651015+00:00 · **Legacy report time:** 2026-12-08T21:29:43.270744+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 339.98 | 98.74 | -0.21% | 1.48x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.77e-06 | 86.77 | +0.00% | 1.74x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 59.72 | 78.21 | +0.25% | 0.93x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 59.94 | 74.80 | +0.12% | 2.01x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 764.34 | 72.67 | +0.21% | 0.62x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 35.35 | 62.86 | +0.06% | 1.26x | MODERATE 56/100 | HIGH 55/100 | Watch |
| 7 | TRX/USD | 0.268929 | 58.02 | +0.10% | 2.36x | STRONG 74/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.79099 | 53.58 | +0.21% | 0.40x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0488596 | 51.49 | -0.23% | 0.31x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ONDO/USD | 0.22636 | 31.93 | +0.37% | 0.48x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.9 | 69.30 | +0.12% | 2.01x | 40844 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
