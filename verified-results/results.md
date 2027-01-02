# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T08:52:45.452555+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53273936646
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 40519997f5bb02f382960801fa0105fb7ef8bd22 (atomic ledger/results publication)
**Ledger generation:** 6233 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3527 | 66.302 | 51.586 | +3.55% | -0.06% | 8.00x | 11.3 | 2027-01-02T08:52:43.313171+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | CAP/USD | 0.091822 | 59.473 | 40.136 | +3.76% | +0.87% | 9.06x | 42.2 | 2027-01-02T08:52:43.313171+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | CRV/USD | 0.12292 | 54.078 | 35.099 | +1.02% | +0.80% | 4.44x | 13.0 | 2027-01-02T08:52:43.313171+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.7612 | 48.908 | 49.705 | +1.44% | +0.38% | 0.73x | 10.6 | 2027-01-02T08:52:43.313171+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | MON/USD | 0.00893 | 26.405 | 33.691 | +1.36% | -1.10% | 0.82x | 22.4 | 2027-01-02T08:52:43.313171+00:00 | Not calibrated | WEAK 8/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 51.586 | 0.3527 | -0.06% | 8.00x |
| 2 | DGAI/USD | 49.705 | 0.7612 | +0.38% | 0.73x |
| 3 | CAP/USD | 40.136 | 0.091822 | +0.87% | 9.06x |
| 4 | CRV/USD | 35.099 | 0.12292 | +0.80% | 4.44x |
| 5 | MON/USD | 33.691 | 0.00893 | -1.10% | 0.82x |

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

- Persisted scans: 6233; predictions: 60382; observations: 3764637.
- Matured sampled outcomes across 1/6/24/48h: 189078; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53273936646 · **Generation:** 6233 · **Legacy run:** 53273936646
**Main quote time:** 2027-01-02T08:52:45.452555+00:00 · **Legacy report time:** 2027-01-02T08:53:31.596113+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD | 0.3527 | 66.30 | -0.06% | 8.00x | MODERATE 58/100 | VERY_HIGH 72/100 | Watch |
| 2 | CAP/USD ⭐ | 0.091822 | 59.47 | +0.87% | 9.06x | STRONG 80/100 | VERY_HIGH 82/100 | Watch |
| 3 | CRV/USD ⭐ | 0.12292 | 54.08 | +0.80% | 4.44x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 4 | DGAI/USD | 0.7612 | 48.91 | +0.38% | 0.73x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | MON/USD | 0.00893 | 26.41 | -1.10% | 0.82x | WEAK 8/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.09105 | 70.21 | +0.87% | 9.06x | 10818 | STRONG 90/100 | VERY_HIGH 72/100 | Watch |
| 2 | CRV/USD ⭐ | 0.12292 | 60.68 | +0.80% | 4.44x | 3091 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 3 | PUMP/USD | 0.003529 | 37.37 | +0.17% | 1.50x | 8152 | MODERATE 54/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CAP/USD, CRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
