# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T19:01:42.581400+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53183819714
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4f19c6a7023cd8bb9b1b620fb9296f3d65a492e (atomic ledger/results publication)
**Ledger generation:** 6177 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6646 | 97.956 | 96.623 | +6.70% | -0.91% | 1.59x | 6.8 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 72.7 | 93.303 | 80.832 | +3.89% | -0.51% | 6.72x | 2.8 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 38.308 | 82.567 | 93.862 | +10.28% | -0.61% | 0.18x | 12.3 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ENA/USD | 0.131 | 79.985 | 83.081 | +7.20% | +0.23% | 0.58x | 7.6 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.76855 | 78.744 | 79.702 | +5.37% | -0.35% | 1.08x | 5.5 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.10573 | 74.032 | 78.723 | +8.88% | -0.74% | 0.90x | 11.4 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | SOL/USD | 60.59 | 69.493 | 64.253 | +1.44% | -0.07% | 1.56x | 1.7 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DRIFT/USD | 0.00645 | 69.319 | 70.059 | +7.84% | +0.16% | 0.85x | 12.4 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.003665 | 68.613 | 59.284 | +3.74% | -1.13% | 4.77x | 2.7 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.127462 | 61.343 | 69.520 | +2.30% | -0.33% | 0.35x | 3.1 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.74979 | 58.078 | 64.775 | +1.49% | -0.10% | 0.38x | 1.3 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ZEC/USD | 1025.59 | 57.728 | 64.091 | +1.43% | -0.86% | 0.79x | 1.9 | 2027-01-01T19:01:36.700930+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.623 | 2.6646 | -0.91% | 1.59x |
| 2 | VVV/USD | 93.862 | 38.308 | -0.61% | 0.18x |
| 3 | ENA/USD | 83.081 | 0.131 | +0.23% | 0.58x |
| 4 | HYPE/USD | 80.832 | 72.7 | -0.51% | 6.72x |
| 5 | DGAI/USD | 79.702 | 0.76855 | -0.35% | 1.08x |
| 6 | USELESS/USD | 78.723 | 0.10573 | -0.74% | 0.90x |
| 7 | DRIFT/USD | 70.059 | 0.00645 | +0.16% | 0.85x |
| 8 | ADA/USD | 69.520 | 0.127462 | -0.33% | 0.35x |
| 9 | XRP/USD | 64.775 | 0.74979 | -0.10% | 0.38x |
| 10 | SOL/USD | 64.253 | 60.59 | -0.07% | 1.56x |
| 11 | ZEC/USD | 64.091 | 1025.59 | -0.86% | 0.79x |
| 12 | PENGU/USD | 59.284 | 0.003665 | -1.13% | 4.77x |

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

- Persisted scans: 6177; predictions: 60015; observations: 3730702.
- Matured sampled outcomes across 1/6/24/48h: 186746; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1406 (sampled only; not a success-rate estimate).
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

**Writer:** 53183819714 · **Generation:** 6177 · **Legacy run:** 53183819714
**Main quote time:** 2027-01-01T19:01:42.581400+00:00 · **Legacy report time:** 2027-01-01T19:02:18.577672+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6646 | 97.96 | -0.91% | 1.59x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 72.7 | 93.30 | -0.51% | 6.72x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 38.308 | 82.57 | -0.61% | 0.18x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 4 | ENA/USD | 0.131 | 79.98 | +0.23% | 0.58x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 5 | DGAI/USD | 0.76855 | 78.74 | -0.35% | 1.08x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 6 | USELESS/USD | 0.10573 | 74.03 | -0.74% | 0.90x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 7 | SOL/USD | 60.59 | 69.49 | -0.07% | 1.56x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | DRIFT/USD | 0.00645 | 69.32 | +0.16% | 0.85x | MODERATE 50/100 | VERY_HIGH 80/100 | Watch |
| 9 | PENGU/USD | 0.003665 | 68.61 | -1.13% | 4.77x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.127462 | 61.34 | -0.33% | 0.35x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.74979 | 58.08 | -0.10% | 0.38x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ZEC/USD | 1025.59 | 57.73 | -0.86% | 0.79x | WEAK 34/100 | HIGH 68/100 | Do nothing |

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
