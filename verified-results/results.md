# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T05:09:05.630170+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46357185708
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 78834143039e1a5b444b0cdca1b476c5dd3b3ccc (atomic ledger/results publication)
**Ledger generation:** 2401 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 419.31 | 73.904 | 72.121 | +2.84% | +0.76% | 0.80x | 5.5 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ETH/USD | 1686.02 | 70.301 | 68.289 | +1.90% | +0.12% | 1.14x | 0.1 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 67.6 | 69.901 | 72.536 | +2.61% | +0.40% | 0.54x | 1.5 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 773.09 | 67.208 | 73.105 | +3.02% | +0.35% | 0.24x | 6.1 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 60496.9 | 61.851 | 61.330 | +0.91% | +0.18% | 0.96x | 0.0 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TAO/USD | 185.7657 | 58.204 | 54.478 | +0.28% | +0.02% | 1.36x | 4.9 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 72.13 | 58.192 | 62.257 | +1.14% | +0.18% | 0.50x | 1.4 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | AVAX/USD | 6.462 | 56.988 | 47.515 | +1.19% | +0.02% | 1.94x | 4.6 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0578105 | 55.930 | 58.201 | +0.65% | +0.07% | 0.74x | 0.5 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.94574 | 55.280 | 60.435 | +0.85% | +0.08% | 0.45x | 1.1 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | VVV/USD | 26.221 | 54.092 | 62.123 | +2.28% | -0.30% | 0.35x | 9.5 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NEAR/USD | 2.9933 | 52.864 | 61.785 | +1.33% | -0.32% | 0.27x | 5.0 | 2026-11-30T05:08:59.422793+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 73.105 | 773.09 | +0.35% | 0.24x |
| 2 | HYPE/USD | 72.536 | 67.6 | +0.40% | 0.54x |
| 3 | XMR/USD | 72.121 | 419.31 | +0.76% | 0.80x |
| 4 | ETH/USD | 68.289 | 1686.02 | +0.12% | 1.14x |
| 5 | SOL/USD | 62.257 | 72.13 | +0.18% | 0.50x |
| 6 | VVV/USD | 62.123 | 26.221 | -0.30% | 0.35x |
| 7 | NEAR/USD | 61.785 | 2.9933 | -0.32% | 0.27x |
| 8 | XBT/USD | 61.330 | 60496.9 | +0.18% | 0.96x |
| 9 | XRP/USD | 60.435 | 0.94574 | +0.08% | 0.45x |
| 10 | XDG/USD | 58.201 | 0.0578105 | +0.07% | 0.74x |
| 11 | TAO/USD | 54.478 | 185.7657 | +0.02% | 1.36x |
| 12 | AVAX/USD | 47.515 | 6.462 | +0.02% | 1.94x |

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

- Persisted scans: 2401; predictions: 21161; observations: 1454623.
- Matured sampled outcomes across 1/6/24/48h: 54479; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46357185708 · **Generation:** 2401 · **Legacy run:** 46357185708
**Main quote time:** 2026-11-30T05:09:05.630170+00:00 · **Legacy report time:** 2026-11-30T05:09:55.334835+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 419.31 | 73.90 | +0.76% | 0.80x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD ⭐ | 1686.02 | 70.30 | +0.12% | 1.14x | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 67.6 | 69.90 | +0.40% | 0.54x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 773.09 | 67.21 | +0.35% | 0.24x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 60496.9 | 61.85 | +0.18% | 0.96x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD | 185.7657 | 58.20 | +0.02% | 1.36x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 72.13 | 58.19 | +0.18% | 0.50x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | AVAX/USD | 6.462 | 56.99 | +0.02% | 1.94x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0578105 | 55.93 | +0.07% | 0.74x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.94574 | 55.28 | +0.08% | 0.45x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | VVV/USD | 26.221 | 54.09 | -0.30% | 0.35x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NEAR/USD | 2.9933 | 52.86 | -0.32% | 0.27x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1685.56 | 75.31 | +0.12% | 1.14x | 43545 | STRONG 73/100 | HIGH 62/100 | Watch |
| 2 | AKT/USD | 0.4879 | 73.22 | +0.31% | 1.61x | 2154 | STRONG 82/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
