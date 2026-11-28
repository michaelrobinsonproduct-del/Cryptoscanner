# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T21:22:58.425273+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46190998554
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 3a063a6e1fb98a026b7c4a285274a8ec8a6305d6 (atomic ledger/results publication)
**Ledger generation:** 2208 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 418.33 | 70.466 | 73.412 | +2.72% | -0.02% | 0.72x | 1.2 | 2026-11-28T21:22:53.908568+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0518 | 69.347 | 70.819 | +3.11% | -0.42% | 1.06x | 7.7 | 2026-11-28T21:22:53.908568+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 3 | AKE/USD | 0.00114034 | 63.208 | 48.699 | +4.96% | +3.16% | 0.87x | 40.6 | 2026-11-28T21:22:53.908568+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 99/100 | Do nothing | WATCH |
| 4 | BCH/USD | 209.63 | 53.893 | 41.503 | +1.27% | -0.52% | 9.35x | 5.7 | 2026-11-28T21:22:53.908568+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 5 | SENT/USD | 0.024669 | 50.389 | 55.688 | +4.03% | +0.20% | 0.37x | 7.7 | 2026-11-28T21:22:53.908568+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | VVV/USD | 26.191 | 42.944 | 47.670 | +1.72% | -0.50% | 0.78x | 9.9 | 2026-11-28T21:22:53.908568+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.0745 | 35.158 | 34.814 | +0.47% | -0.59% | 1.33x | 6.7 | 2026-11-28T21:22:53.908568+00:00 | Not calibrated | WEAK 38/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 73.412 | 418.33 | -0.02% | 0.72x |
| 2 | NIGHT/USD | 70.819 | 0.0518 | -0.42% | 1.06x |
| 3 | SENT/USD | 55.688 | 0.024669 | +0.20% | 0.37x |
| 4 | AKE/USD | 48.699 | 0.00114034 | +3.16% | 0.87x |
| 5 | VVV/USD | 47.670 | 26.191 | -0.50% | 0.78x |
| 6 | BCH/USD | 41.503 | 209.63 | -0.52% | 9.35x |
| 7 | CC/USD | 34.814 | 0.0745 | -0.59% | 1.33x |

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

- Persisted scans: 2208; predictions: 19488; observations: 1337132.
- Matured sampled outcomes across 1/6/24/48h: 47733; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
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

**Writer:** 46190998554 · **Generation:** 2208 · **Legacy run:** 46190998554
**Main quote time:** 2026-11-28T21:22:58.425273+00:00 · **Legacy report time:** 2026-11-28T21:23:46.355935+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 418.33 | 70.47 | -0.02% | 0.72x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 2 | NIGHT/USD | 0.0518 | 69.35 | -0.42% | 1.06x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 3 | AKE/USD | 0.00114034 | 63.21 | +3.16% | 0.87x | MODERATE 47/100 | EXTREME 99/100 | Do nothing |
| 4 | BCH/USD | 209.63 | 53.89 | -0.52% | 9.35x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 5 | SENT/USD | 0.024669 | 50.39 | +0.20% | 0.37x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 6 | VVV/USD | 26.191 | 42.94 | -0.50% | 0.78x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 7 | CC/USD | 0.0745 | 35.16 | -0.59% | 1.33x | WEAK 38/100 | HIGH 66/100 | Watch |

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
