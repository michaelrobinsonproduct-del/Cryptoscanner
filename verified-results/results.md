# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T15:09:14.772249+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50828383509
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7ecdd6035bdddf8de97d95ecaac5e97fce4ef0c1 (atomic ledger/results publication)
**Ledger generation:** 4893 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.0061 | 59.270 | 41.594 | +3.37% | +1.79% | 1.87x | 26.3 | 2026-12-21T15:09:11.444758+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00808 | 51.011 | 29.754 | +0.75% | +1.25% | 8.21x | 12.4 | 2026-12-21T15:09:11.444758+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ENSO/USD | 0.3217 | 47.813 | 46.817 | +3.14% | +0.72% | 0.74x | 12.4 | 2026-12-21T15:09:11.444758+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | AUD/USD | 0.64827 | 38.299 | 39.975 | +0.29% | +0.00% | 0.83x | 0.9 | 2026-12-21T15:09:11.444758+00:00 | Not calibrated | WEAK 39/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CC/USD | 0.07644 | 35.778 | 32.107 | +0.43% | +0.73% | 1.00x | 6.5 | 2026-12-21T15:09:11.444758+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 6 | OP/USD | 0.06001 | 29.182 | 30.713 | +0.35% | +0.44% | 0.63x | 6.7 | 2026-12-21T15:09:11.444758+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00039903 | 16.465 | 24.651 | +0.77% | +0.04% | 0.16x | 24.0 | 2026-12-21T15:09:11.444758+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 46.817 | 0.3217 | +0.72% | 0.74x |
| 2 | DRIFT/USD | 41.594 | 0.0061 | +1.79% | 1.87x |
| 3 | AUD/USD | 39.975 | 0.64827 | +0.00% | 0.83x |
| 4 | CC/USD | 32.107 | 0.07644 | +0.73% | 1.00x |
| 5 | OP/USD | 30.713 | 0.06001 | +0.44% | 0.63x |
| 6 | FUN/USD | 29.754 | 0.00808 | +1.25% | 8.21x |
| 7 | AKE/USD | 24.651 | 0.00039903 | +0.04% | 0.16x |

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

- Persisted scans: 4893; predictions: 47879; observations: 2956492.
- Matured sampled outcomes across 1/6/24/48h: 141085; gap abstentions: 47641. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50828383509 · **Generation:** 4893 · **Legacy run:** 50828383509
**Main quote time:** 2026-12-21T15:09:14.772249+00:00 · **Legacy report time:** 2026-12-21T15:10:08.568607+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.0061 | 59.27 | +1.79% | 1.87x | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 2 | FUN/USD ⭐ | 0.00808 | 51.01 | +1.25% | 8.21x | STRONG 86/100 | VERY_HIGH 73/100 | Watch |
| 3 | ENSO/USD | 0.3217 | 47.81 | +0.72% | 0.74x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |
| 4 | AUD/USD | 0.64827 | 38.30 | +0.00% | 0.83x | WEAK 39/100 | HIGH 62/100 | Watch |
| 5 | CC/USD | 0.07644 | 35.78 | +0.73% | 1.00x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 6 | OP/USD | 0.06001 | 29.18 | +0.44% | 0.63x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 7 | AKE/USD | 0.00039903 | 16.46 | +0.04% | 0.16x | WEAK 18/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.0061 | 67.73 | +1.51% | 1.01x | 3395 | STRONG 74/100 | VERY_HIGH 80/100 | Watch |
| 2 | TRX/USD | 0.280114 | 47.77 | +0.07% | 1.50x | 4786 | MODERATE 59/100 | HIGH 55/100 | Watch |
| 3 | FUN/USD ⭐ | 0.00808 | 37.91 | +1.00% | 2.66x | 2265 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** DRIFT/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
