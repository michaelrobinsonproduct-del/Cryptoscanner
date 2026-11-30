# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T04:59:27.363940+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46356175766
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 77b81a3cf24d6526c1e2453975629743a654f18e (atomic ledger/results publication)
**Ledger generation:** 2400 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0576045 | 70.454 | 55.699 | +0.29% | -0.05% | 2.97x | 0.0 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 67.2 | 70.114 | 68.281 | +2.00% | +0.96% | 0.70x | 1.5 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 768 | 69.604 | 70.097 | +2.34% | +0.05% | 0.92x | 2.6 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.9828 | 63.466 | 60.459 | +0.97% | -0.16% | 1.38x | 2.7 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 71.89 | 62.644 | 59.899 | +0.80% | +0.01% | 1.27x | 1.4 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1677.16 | 61.058 | 64.540 | +1.37% | +0.02% | 0.64x | 0.1 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AVAX/USD | 6.433 | 59.785 | 45.793 | +0.74% | -0.20% | 5.14x | 1.6 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.94293 | 59.468 | 58.496 | +0.55% | +0.00% | 1.10x | 0.7 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XMR/USD | 412.97 | 57.598 | 62.284 | +1.28% | -0.08% | 0.57x | 3.4 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XBT/USD | 60272.9 | 54.188 | 58.715 | +0.53% | +0.03% | 0.53x | 0.0 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.525e-06 | 48.585 | 52.527 | +1.56% | -0.34% | 0.78x | 5.7 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | BNB/USD | 555.8 | 40.758 | 35.837 | +0.26% | +0.07% | 1.46x | 2.0 | 2026-11-30T04:59:20.860479+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 70.097 | 768 | +0.05% | 0.92x |
| 2 | HYPE/USD | 68.281 | 67.2 | +0.96% | 0.70x |
| 3 | ETH/USD | 64.540 | 1677.16 | +0.02% | 0.64x |
| 4 | XMR/USD | 62.284 | 412.97 | -0.08% | 0.57x |
| 5 | NEAR/USD | 60.459 | 2.9828 | -0.16% | 1.38x |
| 6 | SOL/USD | 59.899 | 71.89 | +0.01% | 1.27x |
| 7 | XBT/USD | 58.715 | 60272.9 | +0.03% | 0.53x |
| 8 | XRP/USD | 58.496 | 0.94293 | +0.00% | 1.10x |
| 9 | XDG/USD | 55.699 | 0.0576045 | -0.05% | 2.97x |
| 10 | PEPE/USD | 52.527 | 3.525e-06 | -0.34% | 0.78x |
| 11 | AVAX/USD | 45.793 | 6.433 | -0.20% | 5.14x |
| 12 | BNB/USD | 35.837 | 555.8 | +0.07% | 1.46x |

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

- Persisted scans: 2400; predictions: 21149; observations: 1454014.
- Matured sampled outcomes across 1/6/24/48h: 54435; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46356175766 · **Generation:** 2400 · **Legacy run:** 46356175766
**Main quote time:** 2026-11-30T04:59:27.363940+00:00 · **Legacy report time:** 2026-11-30T05:00:30.399149+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0576045 | 70.45 | -0.05% | 2.97x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 67.2 | 70.11 | +0.96% | 0.70x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 768 | 69.60 | +0.05% | 0.92x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD | 2.9828 | 63.47 | -0.16% | 1.38x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 71.89 | 62.64 | +0.01% | 1.27x | MODERATE 56/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1677.16 | 61.06 | +0.02% | 0.64x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | AVAX/USD | 6.433 | 59.78 | -0.20% | 5.14x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.94293 | 59.47 | +0.00% | 1.10x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | XMR/USD | 412.97 | 57.60 | -0.08% | 0.57x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XBT/USD | 60272.9 | 54.19 | +0.03% | 0.53x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | PEPE/USD | 3.525e-06 | 48.59 | -0.34% | 0.78x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 12 | BNB/USD | 555.8 | 40.76 | +0.07% | 1.46x | MODERATE 55/100 | HIGH 60/100 | Watch |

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
