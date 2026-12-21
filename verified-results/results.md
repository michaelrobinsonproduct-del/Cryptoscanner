# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T23:08:05.203033+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50921086168
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9a48b2c6dbf8fc17455fc2e05b02bf9231e5eb38 (atomic ledger/results publication)
**Ledger generation:** 4937 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00861 | 67.004 | 70.161 | +7.36% | +0.23% | 0.57x | 11.6 | 2026-12-21T23:08:00.821295+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | CAP/USD | 0.094114 | 62.950 | 49.017 | +2.59% | +0.81% | 1.99x | 0.1 | 2026-12-21T23:08:00.821295+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64912 | 53.827 | 43.823 | +0.42% | +0.04% | 1.98x | 1.5 | 2026-12-21T23:08:00.821295+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.07841 | 48.301 | 53.855 | +3.02% | +0.25% | 0.32x | 2.5 | 2026-12-21T23:08:00.821295+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | DBR/USD | 0.01455 | 44.865 | 29.692 | +2.32% | +0.55% | 2.24x | 34.5 | 2026-12-21T23:08:00.821295+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6695 | 17.544 | 23.930 | +0.31% | +0.00% | 0.36x | 19.5 | 2026-12-21T23:08:00.821295+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.161 | 0.00861 | +0.23% | 0.57x |
| 2 | CC/USD | 53.855 | 0.07841 | +0.25% | 0.32x |
| 3 | CAP/USD | 49.017 | 0.094114 | +0.81% | 1.99x |
| 4 | AUD/USD | 43.823 | 0.64912 | +0.04% | 1.98x |
| 5 | DBR/USD | 29.692 | 0.01455 | +0.55% | 2.24x |
| 6 | PROS/USD | 23.930 | 0.6695 | +0.00% | 0.36x |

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

- Persisted scans: 4937; predictions: 48119; observations: 2983064.
- Matured sampled outcomes across 1/6/24/48h: 141554; gap abstentions: 48392. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50921086168 · **Generation:** 4937 · **Legacy run:** 50921086168
**Main quote time:** 2026-12-21T23:08:05.203033+00:00 · **Legacy report time:** 2026-12-21T23:08:51.250928+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00861 | 67.00 | +0.23% | 0.57x | MODERATE 59/100 | EXTREME 88/100 | Do nothing |
| 2 | CAP/USD ⭐ | 0.094114 | 62.95 | +0.81% | 1.99x | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 3 | AUD/USD | 0.64912 | 53.83 | +0.04% | 1.98x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 4 | CC/USD | 0.07841 | 48.30 | +0.25% | 0.32x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 5 | DBR/USD ⭐ | 0.01455 | 44.86 | +0.55% | 2.24x | STRONG 77/100 | VERY_HIGH 79/100 | Watch |
| 6 | PROS/USD | 0.6695 | 17.54 | +0.00% | 0.36x | WEAK 24/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.094114 | 66.96 | +0.81% | 1.99x | 2541 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | DBR/USD ⭐ | 0.01455 | 46.78 | +0.55% | 2.24x | 1426 | STRONG 78/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** CAP/USD, DBR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
