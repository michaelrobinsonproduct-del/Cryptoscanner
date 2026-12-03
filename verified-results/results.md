# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T04:04:01.959024+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47031849000
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** b4e55a0e09306d82856b8bd2677d8cda944c779d (atomic ledger/results publication)
**Ledger generation:** 2815 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2785 | 97.192 | 83.080 | +4.36% | +1.12% | 1.85x | 4.9 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 64.78 | 78.620 | 60.662 | +0.92% | +0.59% | 4.29x | 1.5 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.931 | 68.554 | 58.483 | +0.51% | +0.15% | 1.93x | 0.1 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.10382 | 66.736 | 65.573 | +7.17% | +0.29% | 0.97x | 34.8 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SOL/USD | 71.34 | 66.552 | 62.840 | +1.22% | +0.15% | 1.29x | 1.4 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 59367.7 | 63.299 | 60.959 | +0.85% | +0.02% | 1.22x | 0.0 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1664.17 | 61.119 | 62.968 | +1.14% | +0.05% | 0.79x | 0.1 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 8 | BILL/USD | 0.005962 | 56.921 | 64.258 | +4.80% | -0.54% | 0.54x | 13.4 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 779.38 | 54.467 | 61.478 | +1.23% | +0.03% | 0.28x | 4.2 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XMR/USD | 393.34 | 53.746 | 62.665 | +1.22% | -0.27% | 0.24x | 1.0 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.121153 | 53.139 | 55.752 | +0.25% | +0.29% | 0.60x | 2.1 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XAUT/USD | 3654.6 | 51.283 | 36.337 | +0.62% | -0.01% | 5.21x | 0.3 | 2026-12-03T04:03:54.060442+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 83.080 | 3.2785 | +1.12% | 1.85x |
| 2 | USELESS/USD | 65.573 | 0.10382 | +0.29% | 0.97x |
| 3 | BILL/USD | 64.258 | 0.005962 | -0.54% | 0.54x |
| 4 | ETH/USD | 62.968 | 1664.17 | +0.05% | 0.79x |
| 5 | SOL/USD | 62.840 | 71.34 | +0.15% | 1.29x |
| 6 | XMR/USD | 62.665 | 393.34 | -0.27% | 0.24x |
| 7 | ZEC/USD | 61.478 | 779.38 | +0.03% | 0.28x |
| 8 | XBT/USD | 60.959 | 59367.7 | +0.02% | 1.22x |
| 9 | HYPE/USD | 60.662 | 64.78 | +0.59% | 4.29x |
| 10 | XRP/USD | 58.483 | 0.931 | +0.15% | 1.93x |
| 11 | XLM/USD | 55.752 | 0.121153 | +0.29% | 0.60x |
| 12 | XAUT/USD | 36.337 | 3654.6 | -0.01% | 5.21x |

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

- Persisted scans: 2815; predictions: 25821; observations: 1707239.
- Matured sampled outcomes across 1/6/24/48h: 71872; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 371 (sampled only; not a success-rate estimate).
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

**Writer:** 47031849000 · **Generation:** 2815 · **Legacy run:** 47031849000
**Main quote time:** 2026-12-03T04:04:01.959024+00:00 · **Legacy report time:** 2026-12-03T04:05:02.412148+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2785 | 97.19 | +1.12% | 1.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 64.78 | 78.62 | +0.59% | 4.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.931 | 68.55 | +0.15% | 1.93x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | USELESS/USD | 0.10382 | 66.74 | +0.29% | 0.97x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 5 | SOL/USD ⭐ | 71.34 | 66.55 | +0.15% | 1.29x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 59367.7 | 63.30 | +0.02% | 1.22x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1664.17 | 61.12 | +0.05% | 0.79x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 8 | BILL/USD | 0.005962 | 56.92 | -0.54% | 0.54x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | ZEC/USD | 779.38 | 54.47 | +0.03% | 0.28x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | XMR/USD | 393.34 | 53.75 | -0.27% | 0.24x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XLM/USD | 0.121153 | 53.14 | +0.29% | 0.60x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | XAUT/USD | 3654.6 | 51.28 | -0.01% | 5.21x | MODERATE 56/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2631 | 93.56 | +1.12% | 1.85x | 18241 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CT/USD | 0.1402 | 70.68 | +0.57% | 2.00x | 1950 | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 3 | XRP/USD ⭐ | 0.93071 | 65.79 | +0.11% | 3.84x | 20986 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD ⭐ | 64.81 | 65.70 | +0.09% | 3.46x | 17120 | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 71.3 | 64.80 | +0.15% | 1.29x | 32820 | MODERATE 67/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, HYPE/USD, XRP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
