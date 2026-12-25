# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T08:20:57.442530+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51753529926
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9bdf33992958721e522410d00fce201114085a4a (atomic ledger/results publication)
**Ledger generation:** 5359 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03857 | 90.073 | 89.137 | +6.22% | -0.70% | 1.44x | 5.2 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.592 | 77.908 | 63.751 | +1.49% | -0.17% | 12.47x | 3.4 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BAT/USD | 0.06793 | 75.754 | 66.865 | +8.46% | -0.16% | 1.97x | 22.0 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | XBT/USD | 49639.1 | 73.836 | 61.481 | +0.93% | -0.53% | 2.84x | 0.0 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 815.57 | 73.215 | 60.367 | +0.92% | -0.43% | 3.39x | 2.1 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 61.59 | 71.984 | 58.764 | +0.65% | -0.36% | 4.55x | 1.6 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.81585 | 69.798 | 59.121 | +0.67% | -0.41% | 2.28x | 1.1 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1575.93 | 69.198 | 61.931 | +0.99% | -0.16% | 1.81x | 0.1 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0504435 | 68.737 | 58.299 | +0.53% | -0.38% | 2.24x | 0.9 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TAO/USD | 170.9938 | 58.565 | 53.817 | +1.41% | +0.07% | 1.44x | 2.7 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.2764 | 56.178 | 61.590 | +1.41% | -0.17% | 0.54x | 6.6 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.988 | 52.431 | 39.675 | +0.32% | -0.45% | 11.61x | 3.3 | 2026-12-25T08:20:49.802180+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 89.137 | 0.03857 | -0.70% | 1.44x |
| 2 | BAT/USD | 66.865 | 0.06793 | -0.16% | 1.97x |
| 3 | SUI/USD | 63.751 | 0.592 | -0.17% | 12.47x |
| 4 | ETH/USD | 61.931 | 1575.93 | -0.16% | 1.81x |
| 5 | NEAR/USD | 61.590 | 2.2764 | -0.17% | 0.54x |
| 6 | XBT/USD | 61.481 | 49639.1 | -0.53% | 2.84x |
| 7 | ZEC/USD | 60.367 | 815.57 | -0.43% | 3.39x |
| 8 | XRP/USD | 59.121 | 0.81585 | -0.41% | 2.28x |
| 9 | SOL/USD | 58.764 | 61.59 | -0.36% | 4.55x |
| 10 | XDG/USD | 58.299 | 0.0504435 | -0.38% | 2.24x |
| 11 | TAO/USD | 53.817 | 170.9938 | +0.07% | 1.44x |
| 12 | AVAX/USD | 39.675 | 5.988 | -0.45% | 11.61x |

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

- Persisted scans: 5359; predictions: 52006; observations: 3236287.
- Matured sampled outcomes across 1/6/24/48h: 154681; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51753529926 · **Generation:** 5359 · **Legacy run:** 51753529926
**Main quote time:** 2026-12-25T08:20:57.442530+00:00 · **Legacy report time:** 2026-12-25T08:21:20.447416+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03857 | 90.07 | -0.70% | 1.44x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.592 | 77.91 | -0.17% | 12.47x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | BAT/USD | 0.06793 | 75.75 | -0.16% | 1.97x | MODERATE 48/100 | VERY_HIGH 78/100 | Watch |
| 4 | XBT/USD | 49639.1 | 73.84 | -0.53% | 2.84x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 815.57 | 73.21 | -0.43% | 3.39x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 61.59 | 71.98 | -0.36% | 4.55x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.81585 | 69.80 | -0.41% | 2.28x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1575.93 | 69.20 | -0.16% | 1.81x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0504435 | 68.74 | -0.38% | 2.24x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 10 | TAO/USD | 170.9938 | 58.56 | +0.07% | 1.44x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 11 | NEAR/USD | 2.2764 | 56.18 | -0.17% | 0.54x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 5.988 | 52.43 | -0.45% | 11.61x | MODERATE 56/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
