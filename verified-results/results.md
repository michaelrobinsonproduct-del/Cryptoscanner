# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T20:12:58.374386+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46184898494
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e120407acd45ab5c6d629af2d27a2bb50978a77c (atomic ledger/results publication)
**Ledger generation:** 2201 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0525 | 92.129 | 83.983 | +4.50% | -0.08% | 1.85x | 1.9 | 2026-11-28T20:12:54.479140+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MNT/USD | 0.3923 | 69.146 | 73.410 | +6.55% | +0.08% | 0.54x | 5.1 | 2026-11-28T20:12:54.479140+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XMR/USD | 419.13 | 68.967 | 70.965 | +2.91% | -0.57% | 1.08x | 8.8 | 2026-11-28T20:12:54.479140+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 4 | VVV/USD | 26.52 | 62.685 | 57.305 | +2.99% | -0.05% | 1.56x | 10.2 | 2026-11-28T20:12:54.479140+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TEL/USD | 0.002246 | 48.840 | 56.261 | +6.95% | -0.92% | 0.72x | 39.9 | 2026-11-28T20:12:54.479140+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | BCH/USD | 209.06 | 38.028 | 38.450 | +1.00% | +0.09% | 0.91x | 4.8 | 2026-11-28T20:12:54.479140+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 7 | CC/USD | 0.0752 | 37.607 | 42.168 | +1.42% | -0.19% | 0.64x | 5.3 | 2026-11-28T20:12:54.479140+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | AKE/USD | 0.00111085 | 31.300 | 41.243 | +2.24% | -1.43% | 0.72x | 17.1 | 2026-11-28T20:12:54.479140+00:00 | Not calibrated | WEAK 16/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 83.983 | 0.0525 | -0.08% | 1.85x |
| 2 | MNT/USD | 73.410 | 0.3923 | +0.08% | 0.54x |
| 3 | XMR/USD | 70.965 | 419.13 | -0.57% | 1.08x |
| 4 | VVV/USD | 57.305 | 26.52 | -0.05% | 1.56x |
| 5 | TEL/USD | 56.261 | 0.002246 | -0.92% | 0.72x |
| 6 | CC/USD | 42.168 | 0.0752 | -0.19% | 0.64x |
| 7 | AKE/USD | 41.243 | 0.00111085 | -1.43% | 0.72x |
| 8 | BCH/USD | 38.450 | 209.06 | +0.09% | 0.91x |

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

- Persisted scans: 2201; predictions: 19435; observations: 1332876.
- Matured sampled outcomes across 1/6/24/48h: 47461; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46184898494 · **Generation:** 2201 · **Legacy run:** 46184898494
**Main quote time:** 2026-11-28T20:12:58.374386+00:00 · **Legacy report time:** 2026-11-28T20:13:57.459796+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.0525 | 92.13 | -0.08% | 1.85x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | MNT/USD | 0.3923 | 69.15 | +0.08% | 0.54x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 3 | XMR/USD | 419.13 | 68.97 | -0.57% | 1.08x | WEAK 44/100 | HIGH 68/100 | Watch |
| 4 | VVV/USD | 26.52 | 62.69 | -0.05% | 1.56x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 5 | TEL/USD | 0.002246 | 48.84 | -0.92% | 0.72x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 6 | BCH/USD | 209.06 | 38.03 | +0.09% | 0.91x | WEAK 39/100 | HIGH 67/100 | Watch |
| 7 | CC/USD | 0.0752 | 37.61 | -0.19% | 0.64x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | AKE/USD | 0.00111085 | 31.30 | -1.43% | 0.72x | WEAK 16/100 | EXTREME 91/100 | Do nothing |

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
