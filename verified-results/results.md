# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T08:46:07.508393+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49088250343
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4d727aff0858c7ddf6128903edf869eaf0fabf8e (atomic ledger/results publication)
**Ledger generation:** 3988 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.11 | 87.982 | 75.669 | +3.07% | -0.54% | 7.54x | 1.6 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 23.661 | 70.459 | 76.760 | +6.26% | -0.32% | 0.53x | 9.7 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XLM/USD | 0.12741 | 67.154 | 65.400 | +3.66% | +0.40% | 0.98x | 3.6 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 4 | KAS/USD | 0.0244 | 66.671 | 74.780 | +9.52% | -0.33% | 0.35x | 16.4 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | UNI/USD | 3.9891 | 65.871 | 74.326 | +5.35% | -0.23% | 0.27x | 6.0 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 48424.9 | 65.744 | 67.080 | +1.73% | +0.03% | 0.85x | 0.0 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LTC/USD | 40.69 | 65.155 | 68.705 | +2.13% | +0.45% | 0.42x | 2.5 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1487.01 | 62.840 | 69.134 | +2.02% | -0.01% | 0.37x | 0.1 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SOL/USD | 57.94 | 58.232 | 64.559 | +1.49% | -0.03% | 0.38x | 1.7 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ICNT/USD | 0.307 | 56.804 | 65.021 | +8.40% | -0.23% | 0.29x | 29.4 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.78984 | 56.799 | 66.023 | +1.63% | -0.11% | 0.13x | 0.8 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LIGHTER/USD | 2.11 | 55.397 | 65.139 | +5.98% | +0.00% | 0.03x | 19.0 | 2026-12-13T08:46:00.901416+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 76.760 | 23.661 | -0.32% | 0.53x |
| 2 | HYPE/USD | 75.669 | 61.11 | -0.54% | 7.54x |
| 3 | KAS/USD | 74.780 | 0.0244 | -0.33% | 0.35x |
| 4 | UNI/USD | 74.326 | 3.9891 | -0.23% | 0.27x |
| 5 | ETH/USD | 69.134 | 1487.01 | -0.01% | 0.37x |
| 6 | LTC/USD | 68.705 | 40.69 | +0.45% | 0.42x |
| 7 | XBT/USD | 67.080 | 48424.9 | +0.03% | 0.85x |
| 8 | XRP/USD | 66.023 | 0.78984 | -0.11% | 0.13x |
| 9 | XLM/USD | 65.400 | 0.12741 | +0.40% | 0.98x |
| 10 | LIGHTER/USD | 65.139 | 2.11 | +0.00% | 0.03x |
| 11 | ICNT/USD | 65.021 | 0.307 | -0.23% | 0.29x |
| 12 | SOL/USD | 64.559 | 57.94 | -0.03% | 0.38x |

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

- Persisted scans: 3988; predictions: 38084; observations: 2413132.
- Matured sampled outcomes across 1/6/24/48h: 111475; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 923 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49088250343 · **Generation:** 3988 · **Legacy run:** 49088250343
**Main quote time:** 2026-12-13T08:46:07.508393+00:00 · **Legacy report time:** 2026-12-13T08:47:01.379632+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.11 | 87.98 | -0.54% | 7.54x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 23.661 | 70.46 | -0.32% | 0.53x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 3 | XLM/USD | 0.12741 | 67.15 | +0.40% | 0.98x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | KAS/USD | 0.0244 | 66.67 | -0.33% | 0.35x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | UNI/USD | 3.9891 | 65.87 | -0.23% | 0.27x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 48424.9 | 65.74 | +0.03% | 0.85x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 7 | LTC/USD | 40.69 | 65.15 | +0.45% | 0.42x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1487.01 | 62.84 | -0.01% | 0.37x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | SOL/USD | 57.94 | 58.23 | -0.03% | 0.38x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ICNT/USD | 0.307 | 56.80 | -0.23% | 0.29x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 11 | XRP/USD | 0.78984 | 56.80 | -0.11% | 0.13x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LIGHTER/USD | 2.11 | 55.40 | +0.00% | 0.03x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |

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
