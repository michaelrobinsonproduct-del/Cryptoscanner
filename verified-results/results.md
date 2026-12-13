# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T04:46:08.712909+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49067696083
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 905f5ccc6bb91f0abea35c03086dc562e3af9c60 (atomic ledger/results publication)
**Ledger generation:** 3971 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.03 | 88.108 | 71.294 | +2.93% | +0.36% | 6.81x | 3.3 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FIGHT/USD | 0.03361 | 78.774 | 63.309 | +7.83% | +2.52% | 1.29x | 29.9 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | TNSR/USD | 0.01757 | 77.907 | 65.071 | +10.02% | +1.86% | 1.35x | 22.8 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | LTC/USD | 40.18 | 76.103 | 59.728 | +0.85% | +0.27% | 17.62x | 2.5 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | UNI/USD | 3.9585 | 68.719 | 66.110 | +4.54% | +1.37% | 0.58x | 9.3 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1473.76 | 64.921 | 62.770 | +1.11% | +0.11% | 1.16x | 0.1 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XLM/USD | 0.12408 | 61.509 | 46.566 | +0.95% | -0.01% | 6.45x | 0.9 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.785 | 60.409 | 61.916 | +1.01% | -0.01% | 0.86x | 0.3 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 47984.4 | 59.714 | 60.602 | +0.80% | +0.10% | 0.86x | 0.0 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ZEC/USD | 720.24 | 57.414 | 60.294 | +0.88% | -0.19% | 0.81x | 1.7 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | VVV/USD | 23.074 | 56.458 | 58.407 | +3.62% | +0.07% | 0.77x | 6.1 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 12 | SOL/USD | 57.83 | 55.755 | 63.209 | +1.30% | +0.19% | 0.16x | 1.7 | 2026-12-13T04:45:59.957016+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 71.294 | 61.03 | +0.36% | 6.81x |
| 2 | UNI/USD | 66.110 | 3.9585 | +1.37% | 0.58x |
| 3 | TNSR/USD | 65.071 | 0.01757 | +1.86% | 1.35x |
| 4 | FIGHT/USD | 63.309 | 0.03361 | +2.52% | 1.29x |
| 5 | SOL/USD | 63.209 | 57.83 | +0.19% | 0.16x |
| 6 | ETH/USD | 62.770 | 1473.76 | +0.11% | 1.16x |
| 7 | XRP/USD | 61.916 | 0.785 | -0.01% | 0.86x |
| 8 | XBT/USD | 60.602 | 47984.4 | +0.10% | 0.86x |
| 9 | ZEC/USD | 60.294 | 720.24 | -0.19% | 0.81x |
| 10 | LTC/USD | 59.728 | 40.18 | +0.27% | 17.62x |
| 11 | VVV/USD | 58.407 | 23.074 | +0.07% | 0.77x |
| 12 | XLM/USD | 46.566 | 0.12408 | -0.01% | 6.45x |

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

- Persisted scans: 3971; predictions: 37880; observations: 2402898.
- Matured sampled outcomes across 1/6/24/48h: 110659; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 898 (sampled only; not a success-rate estimate).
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

**Writer:** 49067696083 · **Generation:** 3971 · **Legacy run:** 49067696083
**Main quote time:** 2026-12-13T04:46:08.712909+00:00 · **Legacy report time:** 2026-12-13T04:47:03.574983+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.03 | 88.11 | +0.36% | 6.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FIGHT/USD | 0.03361 | 78.77 | +2.52% | 1.29x | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 3 | TNSR/USD ⭐ | 0.01757 | 77.91 | +1.86% | 1.35x | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 4 | LTC/USD | 40.18 | 76.10 | +0.27% | 17.62x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | UNI/USD | 3.9585 | 68.72 | +1.37% | 0.58x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD ⭐ | 1473.76 | 64.92 | +0.11% | 1.16x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 7 | XLM/USD | 0.12408 | 61.51 | -0.01% | 6.45x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.785 | 60.41 | -0.01% | 0.86x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 47984.4 | 59.71 | +0.10% | 0.86x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | ZEC/USD | 720.24 | 57.41 | -0.19% | 0.81x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | VVV/USD | 23.074 | 56.46 | +0.07% | 0.77x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 12 | SOL/USD | 57.83 | 55.76 | +0.19% | 0.16x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.04 | 88.39 | +0.36% | 6.81x | 6527 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TNSR/USD ⭐ | 0.01762 | 77.88 | +1.86% | 1.35x | 6070 | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 3 | ETH/USD ⭐ | 1473.77 | 66.22 | +0.11% | 1.16x | 25445 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, TNSR/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
