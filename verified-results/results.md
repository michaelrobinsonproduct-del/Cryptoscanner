# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T10:15:37.804468+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50028242441
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1553e8831e95d4a240c877bb8b9316300b2b8cc5 (atomic ledger/results publication)
**Ledger generation:** 4482 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.555 | 106.287 | 90.528 | +5.33% | +0.34% | 2.40x | 3.6 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | AAVE/USD | 92.44 | 96.638 | 91.142 | +7.11% | -0.33% | 1.72x | 6.5 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.4415 | 96.412 | 97.478 | +6.98% | +0.24% | 0.77x | 5.0 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XLM/USD | 0.11763 | 95.467 | 80.934 | +3.71% | -0.09% | 3.67x | 0.1 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.75552 | 91.495 | 76.706 | +3.11% | +0.16% | 2.40x | 0.1 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 359.64 | 90.735 | 81.324 | +4.67% | -0.04% | 1.96x | 10.3 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1098 | 89.774 | 92.539 | +7.33% | +0.00% | 0.72x | 9.1 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TAO/USD | 159.3641 | 88.605 | 90.413 | +5.39% | +0.92% | 0.36x | 3.5 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1409.91 | 81.960 | 81.289 | +3.76% | +0.35% | 0.89x | 0.1 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 56.47 | 81.472 | 84.105 | +4.28% | +0.30% | 0.59x | 1.8 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ADA/USD | 0.126463 | 80.123 | 85.726 | +4.99% | +0.07% | 0.41x | 7.4 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | FARTCOIN/USD | 0.06897 | 77.082 | 81.854 | +9.74% | -0.07% | 0.56x | 10.1 | 2026-12-17T10:15:31.721185+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 97.478 | 7.4415 | +0.24% | 0.77x |
| 2 | ENA/USD | 92.539 | 0.1098 | +0.00% | 0.72x |
| 3 | AAVE/USD | 91.142 | 92.44 | -0.33% | 1.72x |
| 4 | SUI/USD | 90.528 | 0.555 | +0.34% | 2.40x |
| 5 | TAO/USD | 90.413 | 159.3641 | +0.92% | 0.36x |
| 6 | ADA/USD | 85.726 | 0.126463 | +0.07% | 0.41x |
| 7 | SOL/USD | 84.105 | 56.47 | +0.30% | 0.59x |
| 8 | FARTCOIN/USD | 81.854 | 0.06897 | -0.07% | 0.56x |
| 9 | XMR/USD | 81.324 | 359.64 | -0.04% | 1.96x |
| 10 | ETH/USD | 81.289 | 1409.91 | +0.35% | 0.89x |
| 11 | XLM/USD | 80.934 | 0.11763 | -0.09% | 3.67x |
| 12 | XRP/USD | 76.706 | 0.75552 | +0.16% | 2.40x |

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

- Persisted scans: 4482; predictions: 43656; observations: 2709342.
- Matured sampled outcomes across 1/6/24/48h: 128751; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50028242441 · **Generation:** 4482 · **Legacy run:** 50028242441
**Main quote time:** 2026-12-17T10:15:37.804468+00:00 · **Legacy report time:** 2026-12-17T10:16:08.584209+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.555 | 106.29 | +0.34% | 2.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AAVE/USD | 92.44 | 96.64 | -0.33% | 1.72x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 7.4415 | 96.41 | +0.24% | 0.77x | STRONG 78/100 | HIGH 62/100 | Watch |
| 4 | XLM/USD | 0.11763 | 95.47 | -0.09% | 3.67x | STRONG 78/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD ⭐ | 0.75552 | 91.49 | +0.16% | 2.40x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD | 359.64 | 90.74 | -0.04% | 1.96x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 7 | ENA/USD | 0.1098 | 89.77 | +0.00% | 0.72x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 8 | TAO/USD | 159.3641 | 88.61 | +0.92% | 0.36x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1409.91 | 81.96 | +0.35% | 0.89x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 56.47 | 81.47 | +0.30% | 0.59x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 11 | ADA/USD | 0.126463 | 80.12 | +0.07% | 0.41x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | FARTCOIN/USD | 0.06897 | 77.08 | -0.07% | 0.56x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5545 | 100.00 | +0.34% | 2.40x | 7827 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.3211 | 93.96 | +0.50% | 3.90x | 22131 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.75554 | 93.58 | +0.16% | 2.40x | 25943 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
