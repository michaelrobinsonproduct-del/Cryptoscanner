# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T19:12:30.244918+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46179691003
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** bd2d3d114d495ec1eaa19b8f7017d8dd9d88e609 (atomic ledger/results publication)
**Ledger generation:** 2195 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05242 | 76.281 | 79.425 | +4.34% | -0.13% | 0.75x | 9.6 | 2026-11-28T19:12:26.979200+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XMR/USD | 428.52 | 68.964 | 70.993 | +5.22% | -0.06% | 0.83x | 41.1 | 2026-11-28T19:12:26.979200+00:00 | Not calibrated | WEAK 24/100 | EXTREME 90/100 | Do nothing | WATCH |
| 3 | MNT/USD | 0.3941 | 55.297 | 55.631 | +7.03% | -0.08% | 1.00x | 40.7 | 2026-11-28T19:12:26.979200+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | VVV/USD | 26.44 | 55.149 | 56.498 | +2.68% | +0.06% | 0.83x | 7.9 | 2026-11-28T19:12:26.979200+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 5 | BCH/USD | 208.79 | 51.943 | 39.118 | +0.86% | -0.12% | 2.34x | 0.5 | 2026-11-28T19:12:26.979200+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | CC/USD | 0.07492 | 47.866 | 37.757 | +1.04% | +0.97% | 1.53x | 8.0 | 2026-11-28T19:12:26.979200+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SENT/USD | 0.024204 | 36.327 | 43.320 | +2.07% | -0.57% | 0.59x | 5.0 | 2026-11-28T19:12:26.979200+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.425 | 0.05242 | -0.13% | 0.75x |
| 2 | XMR/USD | 70.993 | 428.52 | -0.06% | 0.83x |
| 3 | VVV/USD | 56.498 | 26.44 | +0.06% | 0.83x |
| 4 | MNT/USD | 55.631 | 0.3941 | -0.08% | 1.00x |
| 5 | SENT/USD | 43.320 | 0.024204 | -0.57% | 0.59x |
| 6 | BCH/USD | 39.118 | 208.79 | -0.12% | 2.34x |
| 7 | CC/USD | 37.757 | 0.07492 | +0.97% | 1.53x |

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

- Persisted scans: 2195; predictions: 19384; observations: 1329228.
- Matured sampled outcomes across 1/6/24/48h: 47267; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46179691003 · **Generation:** 2195 · **Legacy run:** 46179691003
**Main quote time:** 2026-11-28T19:12:30.244918+00:00 · **Legacy report time:** 2026-11-28T19:13:09.004249+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05242 | 76.28 | -0.13% | 0.75x | WEAK 43/100 | HIGH 68/100 | Watch |
| 2 | XMR/USD | 428.52 | 68.96 | -0.06% | 0.83x | WEAK 24/100 | EXTREME 90/100 | Do nothing |
| 3 | MNT/USD | 0.3941 | 55.30 | -0.08% | 1.00x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 4 | VVV/USD | 26.44 | 55.15 | +0.06% | 0.83x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 5 | BCH/USD | 208.79 | 51.94 | -0.12% | 2.34x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | CC/USD ⭐ | 0.07492 | 47.87 | +0.97% | 1.53x | STRONG 79/100 | HIGH 60/100 | Consider small entry |
| 7 | SENT/USD | 0.024204 | 36.33 | -0.57% | 0.59x | WEAK 23/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07492 | 43.83 | +0.97% | 1.53x | 4889 | STRONG 77/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
