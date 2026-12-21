# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T13:06:44.749188+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50805139083
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 144ae152237a1930067ce0364b2610c612531560 (atomic ledger/results publication)
**Ledger generation:** 4884 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 3.795 | 42.081 | 30.860 | +0.72% | -0.76% | 3.00x | 15.0 | 2026-12-21T13:06:41.663924+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | AUD/USD | 0.64829 | 36.481 | 39.200 | +0.30% | +0.04% | 0.71x | 1.1 | 2026-12-21T13:06:41.663924+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6785 | 34.275 | 32.743 | +1.66% | -0.44% | 1.37x | 22.1 | 2026-12-21T13:06:41.663924+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 4 | DRIFT/USD | 0.005982 | 25.767 | 31.473 | +1.37% | -0.15% | 0.50x | 18.4 | 2026-12-21T13:06:41.663924+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00039838 | 21.762 | 21.826 | +0.61% | -0.06% | 1.02x | 27.9 | 2026-12-21T13:06:41.663924+00:00 | Not calibrated | WEAK 11/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | AUD/USD | 39.200 | 0.64829 | +0.04% | 0.71x |
| 2 | PROS/USD | 32.743 | 0.6785 | -0.44% | 1.37x |
| 3 | DRIFT/USD | 31.473 | 0.005982 | -0.15% | 0.50x |
| 4 | PIEVERSE/USD | 30.860 | 3.795 | -0.76% | 3.00x |
| 5 | AKE/USD | 21.826 | 0.00039838 | -0.06% | 1.02x |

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

- Persisted scans: 4884; predictions: 47822; observations: 2951056.
- Matured sampled outcomes across 1/6/24/48h: 140978; gap abstentions: 47431. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50805139083 · **Generation:** 4884 · **Legacy run:** 50805139083
**Main quote time:** 2026-12-21T13:06:44.749188+00:00 · **Legacy report time:** 2026-12-21T13:07:26.411869+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 3.795 | 42.08 | -0.76% | 3.00x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 2 | AUD/USD | 0.64829 | 36.48 | +0.04% | 0.71x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 3 | PROS/USD | 0.6785 | 34.27 | -0.44% | 1.37x | WEAK 27/100 | VERY_HIGH 78/100 | Do nothing |
| 4 | DRIFT/USD | 0.005982 | 25.77 | -0.15% | 0.50x | WEAK 13/100 | EXTREME 94/100 | Do nothing |
| 5 | AKE/USD | 0.00039838 | 21.76 | -0.06% | 1.02x | WEAK 11/100 | EXTREME 92/100 | Do nothing |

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
