# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T22:32:41.657256+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47710406760
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ef1906ffd5f7b5d77582702d865cf2d2f20eb285 (atomic ledger/results publication)
**Ledger generation:** 3305 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 45980.6 | 107.075 | 99.989 | +6.86% | -0.59% | 2.00x | 0.0 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 34.2 | 104.509 | 96.093 | +6.08% | -0.46% | 2.07x | 2.9 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 61.22 | 101.924 | 99.183 | +8.26% | -0.20% | 1.37x | 1.6 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1432.09 | 97.837 | 99.965 | +7.85% | -0.35% | 0.96x | 0.1 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0487729 | 96.860 | 97.394 | +9.62% | -0.35% | 1.12x | 5.2 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.59 | 92.379 | 99.201 | +6.57% | -0.59% | 0.61x | 1.6 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | UNI/USD | 4.0112 | 92.124 | 93.771 | +7.11% | -0.25% | 0.96x | 3.2 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 8 | QNT/USD | 119.96 | 92.086 | 94.574 | +7.34% | -0.56% | 1.03x | 6.7 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 9 | INJ/USD | 5.303 | 91.549 | 97.173 | +8.69% | +0.17% | 0.35x | 5.7 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TAO/USD | 155.492 | 89.257 | 97.032 | +7.88% | -0.38% | 0.41x | 5.9 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.76811 | 86.351 | 83.753 | +4.21% | -0.30% | 1.41x | 1.4 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 12 | BNB/USD | 457.35 | 82.454 | 85.323 | +7.68% | -0.48% | 0.96x | 3.3 | 2026-12-06T22:32:33.351803+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 45980.6 | -0.59% | 2.00x |
| 2 | ETH/USD | 99.965 | 1432.09 | -0.35% | 0.96x |
| 3 | HYPE/USD | 99.201 | 62.59 | -0.59% | 0.61x |
| 4 | SOL/USD | 99.183 | 61.22 | -0.20% | 1.37x |
| 5 | XDG/USD | 97.394 | 0.0487729 | -0.35% | 1.12x |
| 6 | INJ/USD | 97.173 | 5.303 | +0.17% | 0.35x |
| 7 | TAO/USD | 97.032 | 155.492 | -0.38% | 0.41x |
| 8 | LTC/USD | 96.093 | 34.2 | -0.46% | 2.07x |
| 9 | QNT/USD | 94.574 | 119.96 | -0.56% | 1.03x |
| 10 | UNI/USD | 93.771 | 4.0112 | -0.25% | 0.96x |
| 11 | BNB/USD | 85.323 | 457.35 | -0.48% | 0.96x |
| 12 | XRP/USD | 83.753 | 0.76811 | -0.30% | 1.41x |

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

- Persisted scans: 3305; predictions: 30621; observations: 2004505.
- Matured sampled outcomes across 1/6/24/48h: 86246; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 587 (sampled only; not a success-rate estimate).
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

**Writer:** 47710406760 · **Generation:** 3305 · **Legacy run:** 47710406760
**Main quote time:** 2026-12-06T22:32:41.657256+00:00 · **Legacy report time:** 2026-12-06T22:33:09.581805+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 45980.6 | 107.07 | -0.59% | 2.00x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 34.2 | 104.51 | -0.46% | 2.07x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 61.22 | 101.92 | -0.20% | 1.37x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1432.09 | 97.84 | -0.35% | 0.96x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 5 | XDG/USD | 0.0487729 | 96.86 | -0.35% | 1.12x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 6 | HYPE/USD | 62.59 | 92.38 | -0.59% | 0.61x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | UNI/USD | 4.0112 | 92.12 | -0.25% | 0.96x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 8 | QNT/USD | 119.96 | 92.09 | -0.56% | 1.03x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 9 | INJ/USD | 5.303 | 91.55 | +0.17% | 0.35x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | TAO/USD | 155.492 | 89.26 | -0.38% | 0.41x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.76811 | 86.35 | -0.30% | 1.41x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 12 | BNB/USD | 457.35 | 82.45 | -0.48% | 0.96x | MODERATE 46/100 | HIGH 68/100 | Watch |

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
