# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T09:16:30.652971+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47632050213
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f34c602e6ea83d058169ec0bcb8c9633747f23d0 (atomic ledger/results publication)
**Ledger generation:** 3224 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.152 | 95.817 | 93.198 | +5.60% | +1.46% | 0.53x | 1.9 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | DRV/USD | 0.35004 | 93.755 | 75.085 | +6.21% | +0.73% | 4.36x | 9.4 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | BNB/USD | 439.18 | 87.979 | 73.150 | +3.40% | -0.03% | 3.01x | 2.0 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1396.56 | 85.353 | 90.913 | +5.17% | +0.02% | 0.43x | 0.6 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 149.748 | 83.803 | 77.332 | +3.90% | +0.51% | 1.39x | 9.9 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 6 | BCH/USD | 168.44 | 83.503 | 86.821 | +6.70% | +0.24% | 0.55x | 9.5 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 59.13 | 83.278 | 86.091 | +4.56% | +0.22% | 0.61x | 1.7 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.144e-06 | 79.941 | 78.649 | +4.59% | +1.03% | 0.62x | 9.5 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0459375 | 78.741 | 77.348 | +3.25% | +0.19% | 1.05x | 0.8 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 10 | UNI/USD | 3.8454 | 75.677 | 71.334 | +2.69% | -0.12% | 1.49x | 4.9 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.258599 | 74.051 | 58.476 | +1.52% | +0.12% | 3.53x | 1.2 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 44010.1 | 73.760 | 70.969 | +2.28% | +0.05% | 1.25x | 0.0 | 2026-12-06T09:16:24.827377+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 93.198 | 5.152 | +1.46% | 0.53x |
| 2 | ETH/USD | 90.913 | 1396.56 | +0.02% | 0.43x |
| 3 | BCH/USD | 86.821 | 168.44 | +0.24% | 0.55x |
| 4 | SOL/USD | 86.091 | 59.13 | +0.22% | 0.61x |
| 5 | PEPE/USD | 78.649 | 3.144e-06 | +1.03% | 0.62x |
| 6 | XDG/USD | 77.348 | 0.0459375 | +0.19% | 1.05x |
| 7 | TAO/USD | 77.332 | 149.748 | +0.51% | 1.39x |
| 8 | DRV/USD | 75.085 | 0.35004 | +0.73% | 4.36x |
| 9 | BNB/USD | 73.150 | 439.18 | -0.03% | 3.01x |
| 10 | UNI/USD | 71.334 | 3.8454 | -0.12% | 1.49x |
| 11 | XBT/USD | 70.969 | 44010.1 | +0.05% | 1.25x |
| 12 | TRX/USD | 58.476 | 0.258599 | +0.12% | 3.53x |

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

- Persisted scans: 3224; predictions: 29649; observations: 1955314.
- Matured sampled outcomes across 1/6/24/48h: 83073; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 508 (sampled only; not a success-rate estimate).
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

**Writer:** 47632050213 · **Generation:** 3224 · **Legacy run:** 47632050213
**Main quote time:** 2026-12-06T09:16:30.652971+00:00 · **Legacy report time:** 2026-12-06T09:16:56.557768+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD | 5.152 | 95.82 | +1.46% | 0.53x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | DRV/USD ⭐ | 0.35004 | 93.75 | +0.73% | 4.36x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | BNB/USD | 439.18 | 87.98 | -0.03% | 3.01x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1396.56 | 85.35 | +0.02% | 0.43x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD ⭐ | 149.748 | 83.80 | +0.51% | 1.39x | STRONG 97/100 | HIGH 55/100 | Watch |
| 6 | BCH/USD | 168.44 | 83.50 | +0.24% | 0.55x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 59.13 | 83.28 | +0.22% | 0.61x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD | 3.144e-06 | 79.94 | +1.03% | 0.62x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD ⭐ | 0.0459375 | 78.74 | +0.19% | 1.05x | STRONG 74/100 | HIGH 62/100 | Watch |
| 10 | UNI/USD | 3.8454 | 75.68 | -0.12% | 1.49x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.258599 | 74.05 | +0.12% | 3.53x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 44010.1 | 73.76 | +0.05% | 1.25x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0459436 | 89.88 | +0.19% | 1.05x | 25122 | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | TAO/USD ⭐ | 149.8832 | 88.02 | +0.51% | 1.39x | 18732 | STRONG 94/100 | HIGH 61/100 | Watch |
| 3 | DRV/USD ⭐ | 0.35004 | 84.01 | +0.73% | 4.36x | 6040 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | LIGHTER/USD | 2.183 | 75.20 | +0.60% | 1.11x | 3761 | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** DRV/USD, TAO/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
