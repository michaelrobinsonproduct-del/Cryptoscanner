# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T09:36:57.314511+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53278581845
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f1c18e6bfcd6ce579f7859a054f17e2688bcc50a (atomic ledger/results publication)
**Ledger generation:** 6236 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003631 | 78.255 | 67.365 | +3.01% | -0.82% | 3.75x | 8.3 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3575 | 73.127 | 60.079 | +4.96% | -0.39% | 3.72x | 14.0 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | TAO/USD | 145.1732 | 54.815 | 56.115 | +0.45% | +0.13% | 0.80x | 4.0 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.0734 | 46.901 | 54.746 | +0.55% | -0.21% | 0.32x | 8.2 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.091865 | 45.441 | 59.441 | +3.81% | -1.23% | 0.22x | 4.8 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.04091 | 44.829 | 34.208 | +0.37% | -0.12% | 2.12x | 9.8 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 7 | CC/USD | 0.09956 | 44.799 | 38.089 | +0.25% | +0.90% | 1.22x | 4.0 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.75742 | 41.124 | 43.258 | +0.94% | -0.30% | 0.94x | 16.1 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | CRV/USD | 0.12207 | 19.242 | 29.332 | +0.32% | -0.16% | 0.07x | 14.8 | 2027-01-02T09:36:54.029926+00:00 | Not calibrated | WEAK 10/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 67.365 | 0.003631 | -0.82% | 3.75x |
| 2 | GRASS/USD | 60.079 | 0.3575 | -0.39% | 3.72x |
| 3 | CAP/USD | 59.441 | 0.091865 | -1.23% | 0.22x |
| 4 | TAO/USD | 56.115 | 145.1732 | +0.13% | 0.80x |
| 5 | STRK/USD | 54.746 | 0.0734 | -0.21% | 0.32x |
| 6 | DGAI/USD | 43.258 | 0.75742 | -0.30% | 0.94x |
| 7 | CC/USD | 38.089 | 0.09956 | +0.90% | 1.22x |
| 8 | NIGHT/USD | 34.208 | 0.04091 | -0.12% | 2.12x |
| 9 | CRV/USD | 29.332 | 0.12207 | -0.16% | 0.07x |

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

- Persisted scans: 6236; predictions: 60406; observations: 3766455.
- Matured sampled outcomes across 1/6/24/48h: 189189; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53278581845 · **Generation:** 6236 · **Legacy run:** 53278581845
**Main quote time:** 2027-01-02T09:36:57.314511+00:00 · **Legacy report time:** 2027-01-02T09:37:38.946889+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003631 | 78.25 | -0.82% | 3.75x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | GRASS/USD | 0.3575 | 73.13 | -0.39% | 3.72x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 3 | TAO/USD | 145.1732 | 54.81 | +0.13% | 0.80x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.0734 | 46.90 | -0.21% | 0.32x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | CAP/USD | 0.091865 | 45.44 | -1.23% | 0.22x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 6 | NIGHT/USD | 0.04091 | 44.83 | -0.12% | 2.12x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 7 | CC/USD | 0.09956 | 44.80 | +0.90% | 1.22x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | DGAI/USD | 0.75742 | 41.12 | -0.30% | 0.94x | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | CRV/USD | 0.12207 | 19.24 | -0.16% | 0.07x | WEAK 10/100 | EXTREME 87/100 | Do nothing |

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
