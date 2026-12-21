# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T17:17:37.800735+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50855466444
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 02f1a50cecb7089d82bd9012ab4e04485f3105c4 (atomic ledger/results publication)
**Ledger generation:** 4903 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CFG/USD | 0.05466 | 81.524 | 74.966 | +7.18% | -0.53% | 1.92x | 1.8 | 2026-12-21T17:17:33.779750+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | SAPIEN/USD | 0.0405 | 66.888 | 74.670 | +11.97% | -0.68% | 0.56x | 2.5 | 2026-12-21T17:17:33.779750+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | AUD/USD | 0.64817 | 54.164 | 39.403 | +0.28% | -0.05% | 5.23x | 1.4 | 2026-12-21T17:17:33.779750+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | GEN/USD | 0.02746 | 47.858 | 56.502 | +8.03% | -1.09% | 0.68x | 43.9 | 2026-12-21T17:17:33.779750+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | FUN/USD | 0.00836 | 46.899 | 48.488 | +4.24% | -0.48% | 1.08x | 24.0 | 2026-12-21T17:17:33.779750+00:00 | Not calibrated | WEAK 23/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | ENSO/USD | 0.323 | 44.653 | 48.276 | +3.56% | +0.09% | 0.59x | 15.5 | 2026-12-21T17:17:33.779750+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.092643 | 16.141 | 27.568 | +0.98% | -0.65% | 0.18x | 20.5 | 2026-12-21T17:17:33.779750+00:00 | Not calibrated | WEAK 3/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | AKE/USD | 0.00039825 | 15.366 | 22.682 | +0.57% | -0.82% | 0.68x | 24.8 | 2026-12-21T17:17:33.779750+00:00 | Not calibrated | WEAK 3/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CFG/USD | 74.966 | 0.05466 | -0.53% | 1.92x |
| 2 | SAPIEN/USD | 74.670 | 0.0405 | -0.68% | 0.56x |
| 3 | GEN/USD | 56.502 | 0.02746 | -1.09% | 0.68x |
| 4 | FUN/USD | 48.488 | 0.00836 | -0.48% | 1.08x |
| 5 | ENSO/USD | 48.276 | 0.323 | +0.09% | 0.59x |
| 6 | AUD/USD | 39.403 | 0.64817 | -0.05% | 5.23x |
| 7 | CAP/USD | 27.568 | 0.092643 | -0.65% | 0.18x |
| 8 | AKE/USD | 22.682 | 0.00039825 | -0.82% | 0.68x |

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

- Persisted scans: 4903; predictions: 47930; observations: 2962532.
- Matured sampled outcomes across 1/6/24/48h: 141219; gap abstentions: 47807. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50855466444 · **Generation:** 4903 · **Legacy run:** 50855466444
**Main quote time:** 2026-12-21T17:17:37.800735+00:00 · **Legacy report time:** 2026-12-21T17:18:15.563163+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CFG/USD | 0.05466 | 81.52 | -0.53% | 1.92x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 2 | SAPIEN/USD | 0.0405 | 66.89 | -0.68% | 0.56x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 3 | AUD/USD | 0.64817 | 54.16 | -0.05% | 5.23x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | GEN/USD | 0.02746 | 47.86 | -1.09% | 0.68x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 5 | FUN/USD | 0.00836 | 46.90 | -0.48% | 1.08x | WEAK 23/100 | EXTREME 92/100 | Do nothing |
| 6 | ENSO/USD | 0.323 | 44.65 | +0.09% | 0.59x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 7 | CAP/USD | 0.092643 | 16.14 | -0.65% | 0.18x | WEAK 3/100 | EXTREME 100/100 | Do nothing |
| 8 | AKE/USD | 0.00039825 | 15.37 | -0.82% | 0.68x | WEAK 3/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.04468 | 29.01 | +0.07% | 1.69x | 3439 | MODERATE 50/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
