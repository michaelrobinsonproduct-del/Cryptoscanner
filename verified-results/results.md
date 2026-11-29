# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T03:38:13.281992+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46220986725
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e3c3219a15c85580d20be996ceb16fde9ea52ece (atomic ledger/results publication)
**Ledger generation:** 2246 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05621 | 97.230 | 97.329 | +6.74% | -0.58% | 1.28x | 5.3 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 9.11919 | 59.402 | 47.214 | +0.88% | +0.04% | 2.20x | 1.5 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.28924 | 50.946 | 39.424 | +1.04% | -0.70% | 3.19x | 7.6 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ZEC/USD | 724.89 | 50.248 | 58.992 | +0.79% | -0.56% | 0.41x | 3.0 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | FUN/USD | 0.01045 | 50.072 | 49.874 | +3.36% | -0.19% | 1.12x | 9.6 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | ASTER/USD | 0.49641 | 38.698 | 38.181 | +1.22% | +0.00% | 1.05x | 5.6 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 7 | BCH/USD | 212.11 | 37.654 | 38.348 | +0.32% | -0.26% | 1.06x | 5.2 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | SYRUP/USD | 0.06719 | 36.531 | 40.262 | +2.69% | -0.61% | 0.93x | 19.4 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.758 | 26.732 | 37.196 | +0.40% | -0.78% | 0.35x | 13.2 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | TEL/USD | 0.002317 | 4.916 | 15.071 | +0.78% | -0.21% | 0.09x | 43.2 | 2026-11-29T03:38:08.330914+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 97.329 | 0.05621 | -0.58% | 1.28x |
| 2 | ZEC/USD | 58.992 | 724.89 | -0.56% | 0.41x |
| 3 | FUN/USD | 49.874 | 0.01045 | -0.19% | 1.12x |
| 4 | LINK/USD | 47.214 | 9.11919 | +0.04% | 2.20x |
| 5 | SYRUP/USD | 40.262 | 0.06719 | -0.61% | 0.93x |
| 6 | ONDO/USD | 39.424 | 0.28924 | -0.70% | 3.19x |
| 7 | BCH/USD | 38.348 | 212.11 | -0.26% | 1.06x |
| 8 | ASTER/USD | 38.181 | 0.49641 | +0.00% | 1.05x |
| 9 | TRUMP/USD | 37.196 | 0.758 | -0.78% | 0.35x |
| 10 | TEL/USD | 15.071 | 0.002317 | -0.21% | 0.09x |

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

- Persisted scans: 2246; predictions: 19743; observations: 1360236.
- Matured sampled outcomes across 1/6/24/48h: 49017; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46220986725 · **Generation:** 2246 · **Legacy run:** 46220986725
**Main quote time:** 2026-11-29T03:38:13.281992+00:00 · **Legacy report time:** 2026-11-29T03:38:56.338047+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05621 | 97.23 | -0.58% | 1.28x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD | 9.11919 | 59.40 | +0.04% | 2.20x | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | ONDO/USD | 0.28924 | 50.95 | -0.70% | 3.19x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 4 | ZEC/USD | 724.89 | 50.25 | -0.56% | 0.41x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | FUN/USD | 0.01045 | 50.07 | -0.19% | 1.12x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |
| 6 | ASTER/USD | 0.49641 | 38.70 | +0.00% | 1.05x | WEAK 44/100 | HIGH 67/100 | Watch |
| 7 | BCH/USD | 212.11 | 37.65 | -0.26% | 1.06x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 8 | SYRUP/USD | 0.06719 | 36.53 | -0.61% | 0.93x | WEAK 18/100 | EXTREME 86/100 | Do nothing |
| 9 | TRUMP/USD | 0.758 | 26.73 | -0.78% | 0.35x | WEAK 13/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | TEL/USD | 0.002317 | 4.92 | -0.21% | 0.09x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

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
