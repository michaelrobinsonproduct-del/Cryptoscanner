# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T22:04:49.555959+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51673730004
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8917dad3e100fcf1ee35fa52e7214eb10c7c4b04 (atomic ledger/results publication)
**Ledger generation:** 5315 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 765.44 | 104.494 | 97.129 | +7.55% | +1.09% | 1.19x | 5.7 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003025 | 103.313 | 83.991 | +8.35% | +0.86% | 3.13x | 6.6 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.11187 | 82.940 | 65.746 | +2.78% | +0.44% | 6.13x | 10.7 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | STRONG 91/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 385.8 | 77.758 | 65.272 | +2.00% | -0.01% | 2.25x | 7.5 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 48599 | 74.335 | 78.734 | +3.39% | +0.25% | 0.44x | 0.0 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1292 | 71.939 | 68.328 | +2.54% | +0.31% | 1.21x | 7.7 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 60.32 | 69.769 | 67.897 | +1.96% | +0.12% | 1.13x | 1.7 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79728 | 69.521 | 75.364 | +2.97% | +0.12% | 0.36x | 0.9 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1546.97 | 65.489 | 65.262 | +1.47% | +0.14% | 0.95x | 0.1 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 10 | VVV/USD | 33.228 | 65.205 | 66.201 | +2.56% | +0.48% | 0.66x | 7.2 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HYPE/USD | 69.33 | 59.300 | 65.888 | +1.76% | +0.10% | 0.29x | 2.9 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.0813 | 59.107 | 55.044 | +2.91% | -0.37% | 1.59x | 1.2 | 2026-12-24T22:04:41.546888+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.129 | 765.44 | +1.09% | 1.19x |
| 2 | PUMP/USD | 83.991 | 0.003025 | +0.86% | 3.13x |
| 3 | XBT/USD | 78.734 | 48599 | +0.25% | 0.44x |
| 4 | XRP/USD | 75.364 | 0.79728 | +0.12% | 0.36x |
| 5 | ENA/USD | 68.328 | 0.1292 | +0.31% | 1.21x |
| 6 | SOL/USD | 67.897 | 60.32 | +0.12% | 1.13x |
| 7 | VVV/USD | 66.201 | 33.228 | +0.48% | 0.66x |
| 8 | HYPE/USD | 65.888 | 69.33 | +0.10% | 0.29x |
| 9 | ALGO/USD | 65.746 | 0.11187 | +0.44% | 6.13x |
| 10 | XMR/USD | 65.272 | 385.8 | -0.01% | 2.25x |
| 11 | ETH/USD | 65.262 | 1546.97 | +0.14% | 0.95x |
| 12 | CC/USD | 55.044 | 0.0813 | -0.37% | 1.59x |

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

- Persisted scans: 5315; predictions: 51522; observations: 3209757.
- Matured sampled outcomes across 1/6/24/48h: 152845; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51673730004 · **Generation:** 5315 · **Legacy run:** 51673730004
**Main quote time:** 2026-12-24T22:04:49.555959+00:00 · **Legacy report time:** 2026-12-24T22:05:19.710291+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 765.44 | 104.49 | +1.09% | 1.19x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003025 | 103.31 | +0.86% | 3.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.11187 | 82.94 | +0.44% | 6.13x | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 4 | XMR/USD | 385.8 | 77.76 | -0.01% | 2.25x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 48599 | 74.34 | +0.25% | 0.44x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | ENA/USD | 0.1292 | 71.94 | +0.31% | 1.21x | STRONG 71/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 60.32 | 69.77 | +0.12% | 1.13x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD | 0.79728 | 69.52 | +0.12% | 0.36x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1546.97 | 65.49 | +0.14% | 0.95x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 10 | VVV/USD | 33.228 | 65.20 | +0.48% | 0.66x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | HYPE/USD | 69.33 | 59.30 | +0.10% | 0.29x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.0813 | 59.11 | -0.37% | 1.59x | MODERATE 50/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 766.57 | 94.90 | +1.06% | 1.09x | 47021 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003025 | 87.55 | +0.13% | 3.27x | 6492 | STRONG 99/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
