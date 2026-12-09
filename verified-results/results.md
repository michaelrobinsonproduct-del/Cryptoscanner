# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T02:53:26.744308+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48216135380
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ecde74f330ff8b1ea6d6c6be64cd7c8df26af1e1 (atomic ledger/results publication)
**Ledger generation:** 3487 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAT/USD | 0.002506 | 68.582 | 61.875 | +11.93% | +1.62% | 0.86x | 28.0 | 2026-12-09T02:53:22.821121+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | APE/USD | 0.04197 | 62.499 | 53.199 | +4.22% | +0.36% | 1.75x | 19.1 | 2026-12-09T02:53:22.821121+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 3 | W/USD | 0.007097 | 42.636 | 29.047 | +0.75% | -0.28% | 3.58x | 14.1 | 2026-12-09T02:53:22.821121+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04771 | 39.162 | 38.221 | +0.29% | +0.06% | 1.06x | 4.2 | 2026-12-09T02:53:22.821121+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 5 | POL/USD | 0.06095 | 38.015 | 30.795 | +0.28% | -0.03% | 1.74x | 6.6 | 2026-12-09T02:53:22.821121+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 6 | AZTEC/USD | 0.008716 | 28.426 | 26.528 | +1.92% | +0.73% | 0.82x | 35.6 | 2026-12-09T02:53:22.821121+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAT/USD | 61.875 | 0.002506 | +1.62% | 0.86x |
| 2 | APE/USD | 53.199 | 0.04197 | +0.36% | 1.75x |
| 3 | HBAR/USD | 38.221 | 0.04771 | +0.06% | 1.06x |
| 4 | POL/USD | 30.795 | 0.06095 | -0.03% | 1.74x |
| 5 | W/USD | 29.047 | 0.007097 | -0.28% | 3.58x |
| 6 | AZTEC/USD | 26.528 | 0.008716 | +0.73% | 0.82x |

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

- Persisted scans: 3487; predictions: 32698; observations: 2113939.
- Matured sampled outcomes across 1/6/24/48h: 92515; gap abstentions: 35305. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48216135380 · **Generation:** 3487 · **Legacy run:** 48216135380
**Main quote time:** 2026-12-09T02:53:26.744308+00:00 · **Legacy report time:** 2026-12-09T02:53:50.014370+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAT/USD | 0.002506 | 68.58 | +1.62% | 0.86x | MODERATE 54/100 | EXTREME 86/100 | Do nothing |
| 2 | APE/USD ⭐ | 0.04197 | 62.50 | +0.36% | 1.75x | STRONG 81/100 | HIGH 66/100 | Consider small entry |
| 3 | W/USD | 0.007097 | 42.64 | -0.28% | 3.58x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.04771 | 39.16 | +0.06% | 1.06x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 5 | POL/USD | 0.06095 | 38.02 | -0.03% | 1.74x | WEAK 39/100 | HIGH 66/100 | Watch |
| 6 | AZTEC/USD | 0.008716 | 28.43 | +0.73% | 0.82x | WEAK 29/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04213 | 81.50 | +0.36% | 1.75x | 8881 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 2 | HBAR/USD ⭐ | 0.04771 | 37.54 | +0.06% | 1.06x | 6012 | MODERATE 54/100 | HIGH 62/100 | Watch |

**Same-run overlap:** APE/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
