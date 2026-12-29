# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T04:52:32.581449+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52451635982
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b80241892a7ce8d97a5460679baa767ad45ad73 (atomic ledger/results publication)
**Ledger generation:** 5756 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5636 | 77.097 | 62.186 | +1.37% | -0.02% | 5.53x | 1.8 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11155 | 76.482 | 70.379 | +4.63% | +0.76% | 1.23x | 10.8 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TAO/USD | 180.2606 | 75.478 | 64.096 | +1.72% | +0.48% | 1.90x | 5.9 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.2459 | 72.126 | 65.816 | +1.80% | -0.47% | 1.87x | 3.6 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.11 | 70.874 | 56.308 | +0.29% | -0.09% | 4.96x | 1.4 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | KMNO/USD | 0.01964 | 67.608 | 68.096 | +11.78% | -0.20% | 1.05x | 15.3 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | VVV/USD | 37.735 | 66.237 | 70.846 | +2.78% | +0.29% | 0.39x | 7.2 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 827.11 | 57.689 | 61.882 | +1.23% | +0.02% | 0.57x | 3.5 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.781e-06 | 56.736 | 40.413 | +0.72% | +0.26% | 3.21x | 2.6 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 10 | AKE/USD | 0.00040396 | 54.081 | 60.435 | +8.65% | -0.22% | 0.47x | 32.5 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | XBT/USD | 49184.7 | 51.164 | 58.082 | +0.44% | +0.06% | 0.28x | 0.0 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1581.73 | 51.045 | 58.813 | +0.55% | +0.03% | 0.21x | 0.1 | 2026-12-29T04:52:26.299735+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 70.846 | 37.735 | +0.29% | 0.39x |
| 2 | ALGO/USD | 70.379 | 0.11155 | +0.76% | 1.23x |
| 3 | KMNO/USD | 68.096 | 0.01964 | -0.20% | 1.05x |
| 4 | NEAR/USD | 65.816 | 2.2459 | -0.47% | 1.87x |
| 5 | TAO/USD | 64.096 | 180.2606 | +0.48% | 1.90x |
| 6 | SUI/USD | 62.186 | 0.5636 | -0.02% | 5.53x |
| 7 | ZEC/USD | 61.882 | 827.11 | +0.02% | 0.57x |
| 8 | AKE/USD | 60.435 | 0.00040396 | -0.22% | 0.47x |
| 9 | ETH/USD | 58.813 | 1581.73 | +0.03% | 0.21x |
| 10 | XBT/USD | 58.082 | 49184.7 | +0.06% | 0.28x |
| 11 | HYPE/USD | 56.308 | 69.11 | -0.09% | 4.96x |
| 12 | PEPE/USD | 40.413 | 3.781e-06 | +0.26% | 3.21x |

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

- Persisted scans: 5756; predictions: 55181; observations: 3476000.
- Matured sampled outcomes across 1/6/24/48h: 168128; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1138 (sampled only; not a success-rate estimate).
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

**Writer:** 52451635982 · **Generation:** 5756 · **Legacy run:** 52451635982
**Main quote time:** 2026-12-29T04:52:32.581449+00:00 · **Legacy report time:** 2026-12-29T04:53:04.960280+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5636 | 77.10 | -0.02% | 5.53x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.11155 | 76.48 | +0.76% | 1.23x | STRONG 78/100 | HIGH 68/100 | Watch |
| 3 | TAO/USD ⭐ | 180.2606 | 75.48 | +0.48% | 1.90x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.2459 | 72.13 | -0.47% | 1.87x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 69.11 | 70.87 | -0.09% | 4.96x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | KMNO/USD | 0.01964 | 67.61 | -0.20% | 1.05x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 7 | VVV/USD | 37.735 | 66.24 | +0.29% | 0.39x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 827.11 | 57.69 | +0.02% | 0.57x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 3.781e-06 | 56.74 | +0.26% | 3.21x | STRONG 83/100 | HIGH 55/100 | Watch |
| 10 | AKE/USD | 0.00040396 | 54.08 | -0.22% | 0.47x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 11 | XBT/USD | 49184.7 | 51.16 | +0.06% | 0.28x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1581.73 | 51.05 | +0.03% | 0.21x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11174 | 81.21 | +0.76% | 1.23x | 6907 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | HBAR/USD | 0.04664 | 79.42 | +0.19% | 8.17x | 5545 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD ⭐ | 180.2606 | 64.75 | +0.48% | 1.90x | 8770 | STRONG 87/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
