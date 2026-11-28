# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T23:53:11.698264+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46203442264
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 12af837defd53aa8513776ffce68a6b8362b96b1 (atomic ledger/results publication)
**Ledger generation:** 2223 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 432.37 | 90.173 | 91.895 | +6.16% | -0.23% | 0.94x | 12.5 | 2026-11-28T23:53:06.386509+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05272 | 81.143 | 83.885 | +4.94% | -0.11% | 0.78x | 5.7 | 2026-11-28T23:53:06.386509+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025163 | 76.756 | 70.134 | +6.11% | +0.04% | 1.64x | 7.9 | 2026-11-28T23:53:06.386509+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | BCH/USD | 211.48 | 65.848 | 50.658 | +2.16% | +0.04% | 3.61x | 2.8 | 2026-11-28T23:53:06.386509+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | AKE/USD | 0.0011451 | 52.392 | 57.743 | +5.39% | +0.26% | 0.33x | 28.4 | 2026-11-28T23:53:06.386509+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | VVV/USD | 25.944 | 29.748 | 40.417 | +0.76% | -0.22% | 0.04x | 6.6 | 2026-11-28T23:53:06.386509+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 91.895 | 432.37 | -0.23% | 0.94x |
| 2 | NIGHT/USD | 83.885 | 0.05272 | -0.11% | 0.78x |
| 3 | SENT/USD | 70.134 | 0.025163 | +0.04% | 1.64x |
| 4 | AKE/USD | 57.743 | 0.0011451 | +0.26% | 0.33x |
| 5 | BCH/USD | 50.658 | 211.48 | +0.04% | 3.61x |
| 6 | VVV/USD | 40.417 | 25.944 | -0.22% | 0.04x |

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

- Persisted scans: 2223; predictions: 19580; observations: 1346252.
- Matured sampled outcomes across 1/6/24/48h: 48280; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46203442264 · **Generation:** 2223 · **Legacy run:** 46203442264
**Main quote time:** 2026-11-28T23:53:11.698264+00:00 · **Legacy report time:** 2026-11-28T23:53:55.799680+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 432.37 | 90.17 | -0.23% | 0.94x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 2 | NIGHT/USD | 0.05272 | 81.14 | -0.11% | 0.78x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 3 | SENT/USD | 0.025163 | 76.76 | +0.04% | 1.64x | STRONG 73/100 | HIGH 67/100 | Watch |
| 4 | BCH/USD | 211.48 | 65.85 | +0.04% | 3.61x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | AKE/USD | 0.0011451 | 52.39 | +0.26% | 0.33x | MODERATE 46/100 | EXTREME 87/100 | Do nothing |
| 6 | VVV/USD | 25.944 | 29.75 | -0.22% | 0.04x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |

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
