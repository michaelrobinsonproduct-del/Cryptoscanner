# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T19:49:14.891673+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50883711932
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 47c02237cad0537a7eeba3fc1bd8512aa7a5b58e (atomic ledger/results publication)
**Ledger generation:** 4918 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04631 | 51.869 | 56.646 | +3.88% | +0.54% | 0.25x | 6.5 | 2026-12-21T19:49:09.942150+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00855 | 49.527 | 64.182 | +6.61% | -1.49% | 0.28x | 23.4 | 2026-12-21T19:49:09.942150+00:00 | Not calibrated | WEAK 20/100 | EXTREME 100/100 | Do nothing | WATCH |
| 3 | AUD/USD | 0.64868 | 37.877 | 42.271 | +0.36% | +0.02% | 0.55x | 1.1 | 2026-12-21T19:49:09.942150+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CAP/USD | 0.092627 | 35.563 | 37.363 | +0.97% | -0.08% | 0.86x | 0.6 | 2026-12-21T19:49:09.942150+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.0768 | 31.651 | 36.218 | +0.91% | -0.19% | 0.64x | 5.2 | 2026-12-21T19:49:09.942150+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | DCR/USD | 7.468 | 28.026 | 31.872 | +0.34% | -0.15% | 0.69x | 4.0 | 2026-12-21T19:49:09.942150+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | PROS/USD | 0.6692 | 27.308 | 30.124 | +0.27% | -0.51% | 0.97x | 7.5 | 2026-12-21T19:49:09.942150+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 64.182 | 0.00855 | -1.49% | 0.28x |
| 2 | SKY/USD | 56.646 | 0.04631 | +0.54% | 0.25x |
| 3 | AUD/USD | 42.271 | 0.64868 | +0.02% | 0.55x |
| 4 | CAP/USD | 37.363 | 0.092627 | -0.08% | 0.86x |
| 5 | CC/USD | 36.218 | 0.0768 | -0.19% | 0.64x |
| 6 | DCR/USD | 31.872 | 7.468 | -0.15% | 0.69x |
| 7 | PROS/USD | 30.124 | 0.6692 | -0.51% | 0.97x |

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

- Persisted scans: 4918; predictions: 48028; observations: 2971591.
- Matured sampled outcomes across 1/6/24/48h: 141364; gap abstentions: 48063. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50883711932 · **Generation:** 4918 · **Legacy run:** 50883711932
**Main quote time:** 2026-12-21T19:49:14.891673+00:00 · **Legacy report time:** 2026-12-21T19:50:00.278478+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.04631 | 51.87 | +0.54% | 0.25x | MODERATE 56/100 | VERY_HIGH 75/100 | Watch |
| 2 | FUN/USD | 0.00855 | 49.53 | -1.49% | 0.28x | WEAK 20/100 | EXTREME 100/100 | Do nothing |
| 3 | AUD/USD | 0.64868 | 37.88 | +0.02% | 0.55x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 4 | CAP/USD | 0.092627 | 35.56 | -0.08% | 0.86x | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | CC/USD | 0.0768 | 31.65 | -0.19% | 0.64x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | DCR/USD | 7.468 | 28.03 | -0.15% | 0.69x | WEAK 19/100 | EXTREME 88/100 | Do nothing |
| 7 | PROS/USD | 0.6692 | 27.31 | -0.51% | 0.97x | WEAK 19/100 | VERY_HIGH 73/100 | Do nothing |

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
