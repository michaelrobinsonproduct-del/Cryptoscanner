# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T11:14:58.408528+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51572408320
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d5d5813bfb83389c92b6409ddee96944a998ebcd (atomic ledger/results publication)
**Ledger generation:** 5266 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 34.077 | 93.988 | 86.382 | +5.18% | -0.03% | 1.78x | 9.7 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 748.71 | 85.713 | 89.233 | +5.20% | +0.11% | 0.59x | 4.3 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003021 | 83.780 | 84.016 | +8.20% | -0.40% | 1.18x | 10.0 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1562.76 | 78.247 | 72.512 | +2.51% | -0.13% | 1.64x | 0.1 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 5.334 | 74.793 | 74.044 | +6.77% | +0.45% | 0.85x | 9.4 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1324 | 73.233 | 76.343 | +5.08% | +1.30% | 0.04x | 15.1 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2641 | 70.910 | 68.449 | +2.30% | +0.33% | 1.08x | 5.3 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 48186 | 68.840 | 72.583 | +2.51% | +0.03% | 0.61x | 0.0 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | STRK/USD | 0.05811 | 68.383 | 70.655 | +5.58% | +0.88% | 0.33x | 15.5 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 60.43 | 67.793 | 69.199 | +2.15% | +0.27% | 0.73x | 1.7 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5696 | 62.753 | 45.992 | +1.91% | +0.35% | 2.92x | 1.8 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78597 | 60.763 | 65.451 | +1.51% | -0.12% | 0.59x | 0.3 | 2026-12-24T11:14:52.170626+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 89.233 | 748.71 | +0.11% | 0.59x |
| 2 | VVV/USD | 86.382 | 34.077 | -0.03% | 1.78x |
| 3 | PUMP/USD | 84.016 | 0.003021 | -0.40% | 1.18x |
| 4 | ENA/USD | 76.343 | 0.1324 | +1.30% | 0.04x |
| 5 | INJ/USD | 74.044 | 5.334 | +0.45% | 0.85x |
| 6 | XBT/USD | 72.583 | 48186 | +0.03% | 0.61x |
| 7 | ETH/USD | 72.512 | 1562.76 | -0.13% | 1.64x |
| 8 | STRK/USD | 70.655 | 0.05811 | +0.88% | 0.33x |
| 9 | SOL/USD | 69.199 | 60.43 | +0.27% | 0.73x |
| 10 | NEAR/USD | 68.449 | 2.2641 | +0.33% | 1.08x |
| 11 | XRP/USD | 65.451 | 0.78597 | -0.12% | 0.59x |
| 12 | DOT/USD | 45.992 | 0.5696 | +0.35% | 2.92x |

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

- Persisted scans: 5266; predictions: 50934; observations: 3180211.
- Matured sampled outcomes across 1/6/24/48h: 150538; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1100 (sampled only; not a success-rate estimate).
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

**Writer:** 51572408320 · **Generation:** 5266 · **Legacy run:** 51572408320
**Main quote time:** 2026-12-24T11:14:58.408528+00:00 · **Legacy report time:** 2026-12-24T11:15:41.864002+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 34.077 | 93.99 | -0.03% | 1.78x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 748.71 | 85.71 | +0.11% | 0.59x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.003021 | 83.78 | -0.40% | 1.18x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1562.76 | 78.25 | -0.13% | 1.64x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 5.334 | 74.79 | +0.45% | 0.85x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 6 | ENA/USD | 0.1324 | 73.23 | +1.30% | 0.04x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD | 2.2641 | 70.91 | +0.33% | 1.08x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 48186 | 68.84 | +0.03% | 0.61x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 9 | STRK/USD | 0.05811 | 68.38 | +0.88% | 0.33x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 60.43 | 67.79 | +0.27% | 0.73x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5696 | 62.75 | +0.35% | 2.92x | STRONG 86/100 | HIGH 60/100 | Watch |
| 12 | XRP/USD | 0.78597 | 60.76 | -0.12% | 0.59x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.00301 | 82.59 | +1.11% | 1.22x | 6654 | STRONG 86/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
