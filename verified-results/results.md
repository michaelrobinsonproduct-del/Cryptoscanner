# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T15:26:21.314843+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51967183691
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae2255aff561fc2a4dcf96f0c8c91417bc1308a8 (atomic ledger/results publication)
**Ledger generation:** 5485 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.5321 | 105.526 | 73.920 | +7.15% | +3.62% | 2.35x | 7.5 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | TAO/USD | 178.5658 | 76.403 | 72.114 | +2.79% | +0.20% | 1.33x | 4.8 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.108042 | 74.617 | 58.890 | +3.11% | +0.15% | 2.66x | 4.4 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10986 | 68.914 | 44.220 | +0.94% | +1.94% | 114.03x | 10.0 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 5 | FUN/USD | 0.00914 | 65.910 | 69.478 | +6.28% | -0.11% | 0.70x | 11.0 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | WEAK 33/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.09025 | 47.848 | 46.205 | +1.74% | -0.15% | 1.24x | 7.8 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | VVV/USD | 33.315 | 46.413 | 51.124 | +2.68% | +0.72% | 0.17x | 6.3 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | KAS/USD | 0.0248 | 30.104 | 36.453 | +1.76% | -0.32% | 0.53x | 16.2 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | AI/USD | 0.01201 | 25.152 | 32.283 | +0.76% | +0.08% | 0.25x | 8.3 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | DCR/USD | 7.681 | 22.926 | 33.775 | +1.00% | -0.49% | 0.16x | 7.8 | 2026-12-26T15:26:16.471377+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 73.920 | 0.5321 | +3.62% | 2.35x |
| 2 | TAO/USD | 72.114 | 178.5658 | +0.20% | 1.33x |
| 3 | FUN/USD | 69.478 | 0.00914 | -0.11% | 0.70x |
| 4 | CAP/USD | 58.890 | 0.108042 | +0.15% | 2.66x |
| 5 | VVV/USD | 51.124 | 33.315 | +0.72% | 0.17x |
| 6 | CC/USD | 46.205 | 0.09025 | -0.15% | 1.24x |
| 7 | ALGO/USD | 44.220 | 0.10986 | +1.94% | 114.03x |
| 8 | KAS/USD | 36.453 | 0.0248 | -0.32% | 0.53x |
| 9 | DCR/USD | 33.775 | 7.681 | -0.49% | 0.16x |
| 10 | AI/USD | 32.283 | 0.01201 | +0.08% | 0.25x |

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

- Persisted scans: 5485; predictions: 53119; observations: 3312263.
- Matured sampled outcomes across 1/6/24/48h: 160061; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51967183691 · **Generation:** 5485 · **Legacy run:** 51967183691
**Main quote time:** 2026-12-26T15:26:21.314843+00:00 · **Legacy report time:** 2026-12-26T15:26:47.827236+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.5321 | 105.53 | +3.62% | 2.35x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | TAO/USD ⭐ | 178.5658 | 76.40 | +0.20% | 1.33x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD ⭐ | 0.108042 | 74.62 | +0.15% | 2.66x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10986 | 68.91 | +1.94% | 114.03x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 5 | FUN/USD | 0.00914 | 65.91 | -0.11% | 0.70x | WEAK 33/100 | EXTREME 94/100 | Do nothing |
| 6 | CC/USD | 0.09025 | 47.85 | -0.15% | 1.24x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | VVV/USD | 33.315 | 46.41 | +0.72% | 0.17x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 8 | KAS/USD | 0.0248 | 30.10 | -0.32% | 0.53x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 9 | AI/USD | 0.01201 | 25.15 | +0.08% | 0.25x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | DCR/USD | 7.681 | 22.93 | -0.49% | 0.16x | WEAK 16/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.5339 | 84.99 | +3.62% | 2.35x | 5681 | STRONG 97/100 | VERY_HIGH 82/100 | Watch |
| 2 | TAO/USD ⭐ | 178.701 | 76.13 | +0.20% | 1.33x | 11055 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD ⭐ | 0.108093 | 72.62 | +0.15% | 2.66x | 7782 | STRONG 86/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10983 | 60.22 | +1.94% | 114.03x | 6052 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ANTS/USD, TAO/USD, CAP/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
