# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T16:31:57.254440+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52137232871
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 83801600e09d83d90d340f33be234a6cf3784099 (atomic ledger/results publication)
**Ledger generation:** 5588 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003276 | 73.567 | 62.805 | +4.70% | -0.85% | 7.43x | 9.2 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0393 | 71.199 | 57.721 | +2.50% | -0.30% | 6.30x | 2.5 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 49855.7 | 61.861 | 62.907 | +1.13% | -0.31% | 1.05x | 0.0 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1595.04 | 59.953 | 62.474 | +1.07% | -0.32% | 0.91x | 0.1 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ZEC/USD | 808.75 | 59.153 | 57.039 | +0.64% | -0.66% | 1.54x | 4.8 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 60.59 | 58.479 | 62.002 | +1.12% | -0.43% | 0.86x | 1.7 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | LTC/USD | 42.59 | 57.949 | 51.520 | +0.97% | -0.02% | 1.65x | 2.4 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XMR/USD | 392.04 | 56.205 | 56.313 | +0.75% | -0.40% | 1.19x | 7.9 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | CC/USD | 0.09119 | 54.330 | 36.961 | +1.01% | +0.47% | 11.21x | 8.8 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 10 | LINK/USD | 7.84554 | 45.938 | 38.563 | +0.37% | -0.49% | 1.98x | 4.5 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 11 | UNI/USD | 4.5858 | 40.633 | 49.179 | +0.92% | -0.98% | 0.64x | 3.5 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HBAR/USD | 0.04731 | 37.949 | 42.027 | +1.65% | -0.13% | 0.66x | 4.2 | 2026-12-27T16:31:49.953156+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 62.907 | 49855.7 | -0.31% | 1.05x |
| 2 | PUMP/USD | 62.805 | 0.003276 | -0.85% | 7.43x |
| 3 | ETH/USD | 62.474 | 1595.04 | -0.32% | 0.91x |
| 4 | SOL/USD | 62.002 | 60.59 | -0.43% | 0.86x |
| 5 | NIGHT/USD | 57.721 | 0.0393 | -0.30% | 6.30x |
| 6 | ZEC/USD | 57.039 | 808.75 | -0.66% | 1.54x |
| 7 | XMR/USD | 56.313 | 392.04 | -0.40% | 1.19x |
| 8 | LTC/USD | 51.520 | 42.59 | -0.02% | 1.65x |
| 9 | UNI/USD | 49.179 | 4.5858 | -0.98% | 0.64x |
| 10 | HBAR/USD | 42.027 | 0.04731 | -0.13% | 0.66x |
| 11 | LINK/USD | 38.563 | 7.84554 | -0.49% | 1.98x |
| 12 | CC/USD | 36.961 | 0.09119 | +0.47% | 11.21x |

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

- Persisted scans: 5588; predictions: 53928; observations: 3374447.
- Matured sampled outcomes across 1/6/24/48h: 163547; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52137232871 · **Generation:** 5588 · **Legacy run:** 52137232871
**Main quote time:** 2026-12-27T16:31:57.254440+00:00 · **Legacy report time:** 2026-12-27T16:32:27.914484+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003276 | 73.57 | -0.85% | 7.43x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 2 | NIGHT/USD | 0.0393 | 71.20 | -0.30% | 6.30x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 49855.7 | 61.86 | -0.31% | 1.05x | WEAK 41/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1595.04 | 59.95 | -0.32% | 0.91x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | ZEC/USD | 808.75 | 59.15 | -0.66% | 1.54x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 60.59 | 58.48 | -0.43% | 0.86x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | LTC/USD | 42.59 | 57.95 | -0.02% | 1.65x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 8 | XMR/USD | 392.04 | 56.21 | -0.40% | 1.19x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | CC/USD | 0.09119 | 54.33 | +0.47% | 11.21x | STRONG 82/100 | HIGH 60/100 | Watch |
| 10 | LINK/USD | 7.84554 | 45.94 | -0.49% | 1.98x | WEAK 43/100 | HIGH 61/100 | Watch |
| 11 | UNI/USD | 4.5858 | 40.63 | -0.98% | 0.64x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HBAR/USD | 0.04731 | 37.95 | -0.13% | 0.66x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |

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
