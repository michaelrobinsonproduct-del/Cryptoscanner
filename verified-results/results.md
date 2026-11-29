# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T08:48:27.735416+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46244032199
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 77c71a338b67a21308ecfe421fc210775e5c763f (atomic ledger/results publication)
**Ledger generation:** 2278 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05719 | 92.128 | 95.623 | +8.60% | +0.18% | 0.56x | 8.8 | 2026-11-29T08:48:23.894662+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | LINK/USD | 9.19723 | 68.537 | 53.565 | +1.74% | -0.01% | 5.50x | 5.6 | 2026-11-29T08:48:23.894662+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025799 | 58.267 | 45.383 | +2.33% | +0.79% | 1.89x | 4.3 | 2026-11-29T08:48:23.894662+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8978 | 44.978 | 42.826 | +1.53% | +0.45% | 0.99x | 8.2 | 2026-11-29T08:48:23.894662+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.06616 | 44.763 | 29.688 | +1.12% | +0.02% | 7.63x | 18.1 | 2026-11-29T08:48:23.894662+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.623 | 0.05719 | +0.18% | 0.56x |
| 2 | LINK/USD | 53.565 | 9.19723 | -0.01% | 5.50x |
| 3 | SENT/USD | 45.383 | 0.025799 | +0.79% | 1.89x |
| 4 | PIEVERSE/USD | 42.826 | 3.8978 | +0.45% | 0.99x |
| 5 | SYRUP/USD | 29.688 | 0.06616 | +0.02% | 7.63x |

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

- Persisted scans: 2278; predictions: 19955; observations: 1379716.
- Matured sampled outcomes across 1/6/24/48h: 50081; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46244032199 · **Generation:** 2278 · **Legacy run:** 46244032199
**Main quote time:** 2026-11-29T08:48:27.735416+00:00 · **Legacy report time:** 2026-11-29T08:49:16.861646+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05719 | 92.13 | +0.18% | 0.56x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 2 | LINK/USD | 9.19723 | 68.54 | -0.01% | 5.50x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | SENT/USD ⭐ | 0.025799 | 58.27 | +0.79% | 1.89x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 4 | PIEVERSE/USD | 3.8978 | 44.98 | +0.45% | 0.99x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 5 | SYRUP/USD | 0.06616 | 44.76 | +0.02% | 7.63x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025799 | 70.07 | +0.79% | 1.89x | 5117 | STRONG 90/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
