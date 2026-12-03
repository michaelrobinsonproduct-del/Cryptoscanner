# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T07:43:44.311458+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47059739189
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** b4526982133f54ebf83d363136ab9e857f0ec59f (atomic ledger/results publication)
**Ledger generation:** 2831 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.0859 | 102.325 | 79.138 | +8.16% | +4.21% | 1.21x | 12.8 | 2026-12-03T07:43:41.993360+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | STRK/USD | 0.02715 | 90.987 | 69.501 | +8.95% | +5.74% | 0.65x | 18.4 | 2026-12-03T07:43:41.993360+00:00 | Not calibrated | STRONG 70/100 | EXTREME 91/100 | Do nothing | WATCH |
| 3 | CT/USD | 0.1393 | 56.717 | 45.254 | +3.57% | +0.87% | 1.71x | 21.6 | 2026-12-03T07:43:41.993360+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | PAXG/USD | 3646.62 | 34.509 | 42.742 | +0.48% | -0.10% | 0.22x | 0.1 | 2026-12-03T07:43:41.993360+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.09831 | 29.818 | 33.260 | +1.49% | +0.84% | 0.24x | 31.8 | 2026-12-03T07:43:41.993360+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | XAUT/USD | 3647.7 | 26.081 | 35.244 | +0.43% | -0.13% | 0.15x | 0.3 | 2026-12-03T07:43:41.993360+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 79.138 | 0.0859 | +4.21% | 1.21x |
| 2 | STRK/USD | 69.501 | 0.02715 | +5.74% | 0.65x |
| 3 | CT/USD | 45.254 | 0.1393 | +0.87% | 1.71x |
| 4 | PAXG/USD | 42.742 | 3646.62 | -0.10% | 0.22x |
| 5 | XAUT/USD | 35.244 | 3647.7 | -0.13% | 0.15x |
| 6 | USELESS/USD | 33.260 | 0.09831 | +0.84% | 0.24x |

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

- Persisted scans: 2831; predictions: 25958; observations: 1716999.
- Matured sampled outcomes across 1/6/24/48h: 72613; gap abstentions: 26181. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47059739189 · **Generation:** 2831 · **Legacy run:** 47059739189
**Main quote time:** 2026-12-03T07:43:44.311458+00:00 · **Legacy report time:** 2026-12-03T07:44:31.626024+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.0859 | 102.33 | +4.21% | 1.21x | STRONG 90/100 | VERY_HIGH 78/100 | Watch |
| 2 | STRK/USD | 0.02715 | 90.99 | +5.74% | 0.65x | STRONG 70/100 | EXTREME 91/100 | Do nothing |
| 3 | CT/USD ⭐ | 0.1393 | 56.72 | +0.87% | 1.71x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 4 | PAXG/USD | 3646.62 | 34.51 | -0.10% | 0.22x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | USELESS/USD | 0.09831 | 29.82 | +0.84% | 0.24x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 6 | XAUT/USD | 3647.7 | 26.08 | -0.13% | 0.15x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08576 | 85.20 | +4.21% | 1.21x | 6344 | STRONG 73/100 | VERY_HIGH 84/100 | Watch |
| 2 | CT/USD ⭐ | 0.1393 | 67.14 | +0.87% | 1.71x | 2187 | STRONG 79/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ALGO/USD, CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
