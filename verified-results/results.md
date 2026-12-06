# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T23:02:09.750334+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47713412637
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5eff4271db713a5a51e7be1eda723803c02e6052 (atomic ledger/results publication)
**Ledger generation:** 3308 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.5 | 112.692 | 99.173 | +6.99% | -0.30% | 2.50x | 1.7 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | INJ/USD | 5.302 | 112.549 | 96.226 | +8.67% | +0.26% | 6.92x | 7.5 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 154.6786 | 108.136 | 94.391 | +7.32% | -0.25% | 6.34x | 11.2 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0483669 | 107.850 | 97.333 | +8.71% | -0.36% | 2.23x | 5.3 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 45772 | 103.113 | 98.311 | +6.38% | -0.22% | 1.59x | 2.7 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1423.75 | 96.503 | 97.401 | +7.22% | -0.34% | 1.08x | 5.2 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.627 | 92.853 | 77.764 | +5.24% | +0.02% | 3.53x | 3.6 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.76301 | 90.422 | 78.643 | +3.52% | -0.42% | 2.39x | 2.0 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 34.18 | 90.077 | 94.193 | +6.02% | +0.09% | 0.54x | 5.9 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | UNI/USD | 3.985 | 88.237 | 89.119 | +6.41% | -0.42% | 1.12x | 10.5 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | PEAQ/USD | 0.02099 | 85.536 | 73.435 | +11.23% | +0.52% | 1.95x | 4.7 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Consider small entry | WATCH |
| 12 | BNB/USD | 455.79 | 84.745 | 84.005 | +7.31% | -0.18% | 1.16x | 5.1 | 2026-12-06T23:02:01.899757+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 99.173 | 60.5 | -0.30% | 2.50x |
| 2 | XBT/USD | 98.311 | 45772 | -0.22% | 1.59x |
| 3 | ETH/USD | 97.401 | 1423.75 | -0.34% | 1.08x |
| 4 | XDG/USD | 97.333 | 0.0483669 | -0.36% | 2.23x |
| 5 | INJ/USD | 96.226 | 5.302 | +0.26% | 6.92x |
| 6 | TAO/USD | 94.391 | 154.6786 | -0.25% | 6.34x |
| 7 | LTC/USD | 94.193 | 34.18 | +0.09% | 0.54x |
| 8 | UNI/USD | 89.119 | 3.985 | -0.42% | 1.12x |
| 9 | BNB/USD | 84.005 | 455.79 | -0.18% | 1.16x |
| 10 | XRP/USD | 78.643 | 0.76301 | -0.42% | 2.39x |
| 11 | AVAX/USD | 77.764 | 5.627 | +0.02% | 3.53x |
| 12 | PEAQ/USD | 73.435 | 0.02099 | +0.52% | 1.95x |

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

- Persisted scans: 3308; predictions: 30657; observations: 2006329.
- Matured sampled outcomes across 1/6/24/48h: 86328; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 588 (sampled only; not a success-rate estimate).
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

**Writer:** 47713412637 · **Generation:** 3308 · **Legacy run:** 47713412637
**Main quote time:** 2026-12-06T23:02:09.750334+00:00 · **Legacy report time:** 2026-12-06T23:02:38.505285+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 60.5 | 112.69 | -0.30% | 2.50x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | INJ/USD ⭐ | 5.302 | 112.55 | +0.26% | 6.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD | 154.6786 | 108.14 | -0.25% | 6.34x | STRONG 75/100 | HIGH 67/100 | Watch |
| 4 | XDG/USD | 0.0483669 | 107.85 | -0.36% | 2.23x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 45772 | 103.11 | -0.22% | 1.59x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1423.75 | 96.50 | -0.34% | 1.08x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 7 | AVAX/USD | 5.627 | 92.85 | +0.02% | 3.53x | STRONG 91/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.76301 | 90.42 | -0.42% | 2.39x | STRONG 75/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 34.18 | 90.08 | +0.09% | 0.54x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | UNI/USD | 3.985 | 88.24 | -0.42% | 1.12x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 11 | PEAQ/USD | 0.02099 | 85.54 | +0.52% | 1.95x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 12 | BNB/USD | 455.79 | 84.75 | -0.18% | 1.16x | MODERATE 52/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.311 | 97.49 | +0.26% | 6.92x | 17434 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
