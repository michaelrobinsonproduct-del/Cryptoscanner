# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T07:29:08.335298+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46373483966
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** cbb63af6913b3ded7709589da59e882aa1a8f0b8 (atomic ledger/results publication)
**Ledger generation:** 2414 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.29 | 75.859 | 68.495 | +2.14% | +0.01% | 1.73x | 3.0 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1667.13 | 73.968 | 60.297 | +0.76% | -0.27% | 4.83x | 0.1 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.553e-06 | 72.594 | 58.722 | +2.36% | -0.23% | 4.91x | 5.6 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6591 | 70.055 | 57.220 | +0.53% | -0.33% | 2.45x | 3.0 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 71.92 | 60.881 | 60.194 | +0.84% | -0.21% | 1.17x | 1.4 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.94471 | 60.785 | 59.931 | +0.74% | -0.35% | 1.26x | 0.5 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 764.91 | 58.641 | 67.405 | +1.93% | -0.33% | 0.29x | 2.2 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 3.0042 | 57.554 | 65.208 | +1.70% | -0.18% | 0.33x | 3.3 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.144671 | 52.818 | 49.461 | +0.38% | -0.20% | 1.44x | 2.7 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0579107 | 50.901 | 60.058 | +0.82% | -0.11% | 0.14x | 0.0 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | QNT/USD | 136.58 | 50.702 | 36.471 | +0.40% | -0.15% | 15.04x | 10.2 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XMR/USD | 409.22 | 48.130 | 52.410 | +0.36% | +0.54% | 0.30x | 10.3 | 2026-11-30T07:29:01.885926+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 68.495 | 67.29 | +0.01% | 1.73x |
| 2 | ZEC/USD | 67.405 | 764.91 | -0.33% | 0.29x |
| 3 | NEAR/USD | 65.208 | 3.0042 | -0.18% | 0.33x |
| 4 | ETH/USD | 60.297 | 1667.13 | -0.27% | 4.83x |
| 5 | SOL/USD | 60.194 | 71.92 | -0.21% | 1.17x |
| 6 | XDG/USD | 60.058 | 0.0579107 | -0.11% | 0.14x |
| 7 | XRP/USD | 59.931 | 0.94471 | -0.35% | 1.26x |
| 8 | PEPE/USD | 58.722 | 3.553e-06 | -0.23% | 4.91x |
| 9 | SUI/USD | 57.220 | 0.6591 | -0.33% | 2.45x |
| 10 | XMR/USD | 52.410 | 409.22 | +0.54% | 0.30x |
| 11 | ADA/USD | 49.461 | 0.144671 | -0.20% | 1.44x |
| 12 | QNT/USD | 36.471 | 136.58 | -0.15% | 15.04x |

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

- Persisted scans: 2414; predictions: 21315; observations: 1462538.
- Matured sampled outcomes across 1/6/24/48h: 54948; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 181 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46373483966 · **Generation:** 2414 · **Legacy run:** 46373483966
**Main quote time:** 2026-11-30T07:29:08.335298+00:00 · **Legacy report time:** 2026-11-30T07:30:00.624985+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 67.29 | 75.86 | +0.01% | 1.73x | STRONG 73/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1667.13 | 73.97 | -0.27% | 4.83x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 3.553e-06 | 72.59 | -0.23% | 4.91x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.6591 | 70.06 | -0.33% | 2.45x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 71.92 | 60.88 | -0.21% | 1.17x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.94471 | 60.78 | -0.35% | 1.26x | WEAK 40/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 764.91 | 58.64 | -0.33% | 0.29x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | NEAR/USD | 3.0042 | 57.55 | -0.18% | 0.33x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ADA/USD | 0.144671 | 52.82 | -0.20% | 1.44x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.0579107 | 50.90 | -0.11% | 0.14x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | QNT/USD | 136.58 | 50.70 | -0.15% | 15.04x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 12 | XMR/USD | 409.22 | 48.13 | +0.54% | 0.30x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |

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
