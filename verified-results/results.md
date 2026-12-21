# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T10:47:50.554188+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50782361542
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0aa7925110798eb6ef5b5c77e74386c1f580b5a2 (atomic ledger/results publication)
**Ledger generation:** 4874 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08632 | 77.792 | 70.111 | +8.02% | -0.36% | 1.95x | 18.5 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.006377 | 57.808 | 65.079 | +8.07% | -1.38% | 0.96x | 22.0 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | WEAK 24/100 | EXTREME 96/100 | Do nothing | WATCH |
| 3 | SKY/USD | 0.04578 | 55.302 | 48.000 | +2.69% | +0.26% | 1.60x | 4.4 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.9249 | 50.082 | 54.190 | +4.17% | -0.21% | 0.70x | 17.1 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | WEAK 25/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | AUD/USD | 0.64855 | 43.833 | 38.653 | +0.34% | +0.03% | 1.50x | 1.5 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 6 | INJ/USD | 4.974 | 41.958 | 42.376 | +1.51% | -0.06% | 0.99x | 8.1 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07639 | 29.411 | 33.498 | +0.37% | +0.59% | 0.29x | 2.6 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | PROS/USD | 0.6847 | 23.694 | 38.658 | +2.59% | -2.13% | 0.57x | 23.5 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | WEAK 7/100 | EXTREME 97/100 | Do nothing | WATCH |
| 9 | AKE/USD | 0.00039968 | 22.783 | 27.797 | +0.93% | +0.58% | 0.21x | 21.3 | 2026-12-21T10:47:47.103284+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 70.111 | 0.08632 | -0.36% | 1.95x |
| 2 | DRIFT/USD | 65.079 | 0.006377 | -1.38% | 0.96x |
| 3 | PIEVERSE/USD | 54.190 | 3.9249 | -0.21% | 0.70x |
| 4 | SKY/USD | 48.000 | 0.04578 | +0.26% | 1.60x |
| 5 | INJ/USD | 42.376 | 4.974 | -0.06% | 0.99x |
| 6 | PROS/USD | 38.658 | 0.6847 | -2.13% | 0.57x |
| 7 | AUD/USD | 38.653 | 0.64855 | +0.03% | 1.50x |
| 8 | CC/USD | 33.498 | 0.07639 | +0.59% | 0.29x |
| 9 | AKE/USD | 27.797 | 0.00039968 | +0.58% | 0.21x |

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

- Persisted scans: 4874; predictions: 47762; observations: 2945016.
- Matured sampled outcomes across 1/6/24/48h: 140853; gap abstentions: 47229. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50782361542 · **Generation:** 4874 · **Legacy run:** 50782361542
**Main quote time:** 2026-12-21T10:47:50.554188+00:00 · **Legacy report time:** 2026-12-21T10:48:33.822902+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.08632 | 77.79 | -0.36% | 1.95x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 2 | DRIFT/USD | 0.006377 | 57.81 | -1.38% | 0.96x | WEAK 24/100 | EXTREME 96/100 | Do nothing |
| 3 | SKY/USD ⭐ | 0.04578 | 55.30 | +0.26% | 1.60x | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 4 | PIEVERSE/USD | 3.9249 | 50.08 | -0.21% | 0.70x | WEAK 25/100 | EXTREME 87/100 | Do nothing |
| 5 | AUD/USD | 0.64855 | 43.83 | +0.03% | 1.50x | MODERATE 57/100 | HIGH 55/100 | Watch |
| 6 | INJ/USD | 4.974 | 41.96 | -0.06% | 0.99x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | CC/USD | 0.07639 | 29.41 | +0.59% | 0.29x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 8 | PROS/USD | 0.6847 | 23.69 | -2.13% | 0.57x | WEAK 7/100 | EXTREME 97/100 | Do nothing |
| 9 | AKE/USD | 0.00039968 | 22.78 | +0.58% | 0.21x | WEAK 31/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04576 | 60.52 | +0.26% | 1.60x | 2220 | STRONG 85/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
