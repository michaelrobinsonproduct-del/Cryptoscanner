# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T12:15:28.085819+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51328650333
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9f1121bf2aeab468c9c394cc4c70be3cf79d43d1 (atomic ledger/results publication)
**Ledger generation:** 5149 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00857 | 107.082 | 78.909 | +7.26% | +2.63% | 4.05x | 11.7 | 2026-12-23T12:15:22.763796+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | RIVER/USD | 1.2121 | 92.664 | 56.029 | +8.71% | +4.33% | 7.76x | 42.2 | 2026-12-23T12:15:22.763796+00:00 | Not calibrated | STRONG 86/100 | EXTREME 92/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.1577 | 61.442 | 43.349 | +0.56% | +0.62% | 7.34x | 10.2 | 2026-12-23T12:15:22.763796+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.00688 | 40.057 | 63.302 | +7.00% | -3.78% | 0.57x | 29.1 | 2026-12-23T12:15:22.763796+00:00 | Not calibrated | WEAK 15/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | KAS/USD | 0.02258 | 37.133 | 36.010 | +1.30% | -1.22% | 1.72x | 17.7 | 2026-12-23T12:15:22.763796+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.909 | 0.00857 | +2.63% | 4.05x |
| 2 | WLFI/USD | 63.302 | 0.00688 | -3.78% | 0.57x |
| 3 | RIVER/USD | 56.029 | 1.2121 | +4.33% | 7.76x |
| 4 | ONDO/USD | 43.349 | 0.1577 | +0.62% | 7.34x |
| 5 | KAS/USD | 36.010 | 0.02258 | -1.22% | 1.72x |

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

- Persisted scans: 5149; predictions: 49856; observations: 3109801.
- Matured sampled outcomes across 1/6/24/48h: 146690; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1049 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51328650333 · **Generation:** 5149 · **Legacy run:** 51328650333
**Main quote time:** 2026-12-23T12:15:28.085819+00:00 · **Legacy report time:** 2026-12-23T12:16:11.533665+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00857 | 107.08 | +2.63% | 4.05x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | RIVER/USD | 1.2121 | 92.66 | +4.33% | 7.76x | STRONG 86/100 | EXTREME 92/100 | Do nothing |
| 3 | ONDO/USD ⭐ | 0.1577 | 61.44 | +0.62% | 7.34x | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 4 | WLFI/USD | 0.00688 | 40.06 | -3.78% | 0.57x | WEAK 15/100 | EXTREME 97/100 | Do nothing |
| 5 | KAS/USD | 0.02258 | 37.13 | -1.22% | 1.72x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00851 | 91.71 | +2.63% | 4.05x | 6284 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.15775 | 47.61 | +0.62% | 7.34x | 13281 | STRONG 84/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** MON/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
