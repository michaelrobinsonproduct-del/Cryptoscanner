# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T00:34:41.669844+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47454744701
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ad4f38e8765285c48bb82d672829c7af300e97ad (atomic ledger/results publication)
**Ledger generation:** 3060 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03522 | 127.991 | 91.460 | +9.75% | +9.27% | 2.15x | 17.1 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | BIGTIME/USD | 0.004937 | 97.812 | 76.186 | +11.42% | +1.57% | 2.38x | 2.0 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | SKY/USD | 0.04136 | 71.081 | 50.342 | +3.40% | +1.15% | 3.79x | 14.5 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | STRONG 86/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | XDC/USD | 0.02398 | 63.259 | 45.412 | +1.52% | +1.92% | 1.83x | 12.5 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZRO/USD | 0.723 | 59.879 | 50.564 | +2.99% | +2.93% | 0.47x | 27.6 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | VVV/USD | 21.684 | 55.102 | 48.934 | +0.30% | +1.31% | 0.96x | 10.2 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PAXG/USD | 3761.08 | 50.932 | 56.254 | +0.31% | +0.12% | 0.41x | 1.9 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SKR/USD | 0.007525 | 37.610 | 21.221 | +0.97% | +2.34% | 1.47x | 33.2 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | VELO/USD | 0.001914 | 37.550 | 44.905 | +2.35% | +0.11% | 0.21x | 5.2 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | SENT/USD | 0.021108 | 35.065 | 27.639 | +0.53% | +1.75% | 0.87x | 13.7 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 11 | ASTER/USD | 0.34405 | 34.060 | 29.915 | +1.06% | +1.18% | 0.82x | 30.0 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | ETHFI/USD | 0.363 | 24.529 | 24.506 | +0.58% | -0.25% | 1.13x | 22.1 | 2026-12-05T00:34:36.184082+00:00 | Not calibrated | WEAK 12/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 91.460 | 0.03522 | +9.27% | 2.15x |
| 2 | BIGTIME/USD | 76.186 | 0.004937 | +1.57% | 2.38x |
| 3 | PAXG/USD | 56.254 | 3761.08 | +0.12% | 0.41x |
| 4 | ZRO/USD | 50.564 | 0.723 | +2.93% | 0.47x |
| 5 | SKY/USD | 50.342 | 0.04136 | +1.15% | 3.79x |
| 6 | VVV/USD | 48.934 | 21.684 | +1.31% | 0.96x |
| 7 | XDC/USD | 45.412 | 0.02398 | +1.92% | 1.83x |
| 8 | VELO/USD | 44.905 | 0.001914 | +0.11% | 0.21x |
| 9 | ASTER/USD | 29.915 | 0.34405 | +1.18% | 0.82x |
| 10 | SENT/USD | 27.639 | 0.021108 | +1.75% | 0.87x |
| 11 | ETHFI/USD | 24.506 | 0.363 | -0.25% | 1.13x |
| 12 | SKR/USD | 21.221 | 0.007525 | +2.34% | 1.47x |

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

- Persisted scans: 3060; predictions: 27773; observations: 1855841.
- Matured sampled outcomes across 1/6/24/48h: 76897; gap abstentions: 30679. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47454744701 · **Generation:** 3060 · **Legacy run:** 47454744701
**Main quote time:** 2026-12-05T00:34:41.669844+00:00 · **Legacy report time:** 2026-12-05T00:35:04.083292+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03522 | 127.99 | +9.27% | 2.15x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | BIGTIME/USD | 0.004937 | 97.81 | +1.57% | 2.38x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | SKY/USD | 0.04136 | 71.08 | +1.15% | 3.79x | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 4 | XDC/USD | 0.02398 | 63.26 | +1.92% | 1.83x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | ZRO/USD | 0.723 | 59.88 | +2.93% | 0.47x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |
| 6 | VVV/USD | 21.684 | 55.10 | +1.31% | 0.96x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 7 | PAXG/USD | 3761.08 | 50.93 | +0.12% | 0.41x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 8 | SKR/USD | 0.007525 | 37.61 | +2.34% | 1.47x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 9 | VELO/USD | 0.001914 | 37.55 | +0.11% | 0.21x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 10 | SENT/USD | 0.021108 | 35.07 | +1.75% | 0.87x | WEAK 43/100 | VERY_HIGH 80/100 | Watch |
| 11 | ASTER/USD | 0.34405 | 34.06 | +1.18% | 0.82x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 12 | ETHFI/USD | 0.363 | 24.53 | -0.25% | 1.13x | WEAK 12/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03502 | 93.42 | +5.48% | 1.11x | 16607 | STRONG 82/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
