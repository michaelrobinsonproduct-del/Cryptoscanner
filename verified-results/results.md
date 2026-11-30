# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T01:39:30.208822+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46335686168
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** de775abdeb527e0ce88578b3d0fb280764ea527c (atomic ledger/results publication)
**Ledger generation:** 2380 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PACT/USD | 0.0002207 | 70.315 | 71.251 | +8.83% | +1.47% | 0.17x | 9.1 | 2026-11-30T01:39:22.876233+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.497e-06 | 54.443 | 49.180 | +0.75% | -0.74% | 1.89x | 5.7 | 2026-11-30T01:39:22.876233+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SENT/USD | 0.024695 | 50.764 | 51.648 | +3.52% | +0.10% | 0.86x | 8.1 | 2026-11-30T01:39:22.876233+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ZEC/USD | 752.33 | 37.115 | 53.394 | +0.25% | -2.62% | 0.68x | 6.8 | 2026-11-30T01:39:22.876233+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | XTZ/USD | 0.2258 | 32.810 | 40.716 | +2.00% | -0.57% | 0.50x | 8.4 | 2026-11-30T01:39:22.876233+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | SPACE/USD | 0.005473 | 32.301 | 33.831 | +1.13% | -0.40% | 1.05x | 11.0 | 2026-11-30T01:39:22.876233+00:00 | Not calibrated | WEAK 21/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PACT/USD | 71.251 | 0.0002207 | +1.47% | 0.17x |
| 2 | ZEC/USD | 53.394 | 752.33 | -2.62% | 0.68x |
| 3 | SENT/USD | 51.648 | 0.024695 | +0.10% | 0.86x |
| 4 | PEPE/USD | 49.180 | 3.497e-06 | -0.74% | 1.89x |
| 5 | XTZ/USD | 40.716 | 0.2258 | -0.57% | 0.50x |
| 6 | SPACE/USD | 33.831 | 0.005473 | -0.40% | 1.05x |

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

- Persisted scans: 2380; predictions: 20915; observations: 1441834.
- Matured sampled outcomes across 1/6/24/48h: 53590; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46335686168 · **Generation:** 2380 · **Legacy run:** 46335686168
**Main quote time:** 2026-11-30T01:39:30.208822+00:00 · **Legacy report time:** 2026-11-30T01:40:30.606206+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PACT/USD | 0.0002207 | 70.32 | +1.47% | 0.17x | MODERATE 65/100 | VERY_HIGH 82/100 | Watch |
| 2 | PEPE/USD | 3.497e-06 | 54.44 | -0.74% | 1.89x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 3 | SENT/USD | 0.024695 | 50.76 | +0.10% | 0.86x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 4 | ZEC/USD | 752.33 | 37.11 | -2.62% | 0.68x | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | XTZ/USD | 0.2258 | 32.81 | -0.57% | 0.50x | WEAK 21/100 | EXTREME 88/100 | Do nothing |
| 6 | SPACE/USD | 0.005473 | 32.30 | -0.40% | 1.05x | WEAK 21/100 | EXTREME 86/100 | Do nothing |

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
