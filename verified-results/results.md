# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T07:36:52.079789+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47623537958
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bde58647b1bd66982e6c2fc5115615415b3dbc43 (atomic ledger/results publication)
**Ledger generation:** 3214 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 269.97 | 118.037 | 99.628 | +9.07% | +3.32% | 1.18x | 0.7 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ETH/USD | 1392.62 | 105.072 | 89.087 | +4.87% | +0.20% | 5.47x | 0.1 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.41 | 97.099 | 74.196 | +2.86% | +1.58% | 2.71x | 1.7 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0460599 | 92.231 | 79.187 | +3.53% | +0.43% | 2.09x | 1.0 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 58.8 | 90.872 | 82.001 | +3.98% | +0.27% | 1.75x | 1.7 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | BNB/USD | 438.08 | 88.898 | 71.729 | +3.14% | +0.43% | 2.71x | 1.6 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | DRV/USD | 0.3487 | 88.399 | 77.188 | +5.80% | +0.01% | 2.12x | 0.3 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.161e-06 | 87.528 | 81.586 | +5.16% | -0.47% | 1.83x | 12.7 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 9 | BCH/USD | 164.46 | 82.254 | 71.271 | +4.18% | -0.68% | 2.44x | 6.1 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TAO/USD | 149.1138 | 77.461 | 75.963 | +3.46% | +0.71% | 0.80x | 6.5 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 43818.4 | 73.254 | 67.850 | +1.84% | +0.34% | 1.37x | 0.0 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74618 | 70.757 | 63.039 | +1.23% | +0.69% | 1.42x | 1.2 | 2026-12-06T07:36:43.852202+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 99.628 | 269.97 | +3.32% | 1.18x |
| 2 | ETH/USD | 89.087 | 1392.62 | +0.20% | 5.47x |
| 3 | SOL/USD | 82.001 | 58.8 | +0.27% | 1.75x |
| 4 | PEPE/USD | 81.586 | 3.161e-06 | -0.47% | 1.83x |
| 5 | XDG/USD | 79.187 | 0.0460599 | +0.43% | 2.09x |
| 6 | DRV/USD | 77.188 | 0.3487 | +0.01% | 2.12x |
| 7 | TAO/USD | 75.963 | 149.1138 | +0.71% | 0.80x |
| 8 | HYPE/USD | 74.196 | 60.41 | +1.58% | 2.71x |
| 9 | BNB/USD | 71.729 | 438.08 | +0.43% | 2.71x |
| 10 | BCH/USD | 71.271 | 164.46 | -0.68% | 2.44x |
| 11 | XBT/USD | 67.850 | 43818.4 | +0.34% | 1.37x |
| 12 | XRP/USD | 63.039 | 0.74618 | +0.69% | 1.42x |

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

- Persisted scans: 3214; predictions: 29529; observations: 1949244.
- Matured sampled outcomes across 1/6/24/48h: 82709; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 498 (sampled only; not a success-rate estimate).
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

**Writer:** 47623537958 · **Generation:** 3214 · **Legacy run:** 47623537958
**Main quote time:** 2026-12-06T07:36:52.079789+00:00 · **Legacy report time:** 2026-12-06T07:37:28.718600+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 269.97 | 118.04 | +3.32% | 1.18x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 2 | ETH/USD ⭐ | 1392.62 | 105.07 | +0.20% | 5.47x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 60.41 | 97.10 | +1.58% | 2.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0460599 | 92.23 | +0.43% | 2.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 58.8 | 90.87 | +0.27% | 1.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD ⭐ | 438.08 | 88.90 | +0.43% | 2.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | DRV/USD | 0.3487 | 88.40 | +0.01% | 2.12x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD | 3.161e-06 | 87.53 | -0.47% | 1.83x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 9 | BCH/USD | 164.46 | 82.25 | -0.68% | 2.44x | STRONG 71/100 | HIGH 61/100 | Watch |
| 10 | TAO/USD | 149.1138 | 77.46 | +0.71% | 0.80x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD | 43818.4 | 73.25 | +0.34% | 1.37x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | XRP/USD | 0.74618 | 70.76 | +0.69% | 1.42x | STRONG 80/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1394.34 | 100.00 | +0.20% | 5.47x | 98638 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 58.8 | 100.00 | +0.27% | 1.75x | 76910 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0460599 | 98.58 | +0.43% | 2.09x | 25331 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 268.93 | 93.73 | +3.32% | 1.18x | 14309 | STRONG 87/100 | VERY_HIGH 78/100 | Watch |
| 5 | HYPE/USD ⭐ | 60.47 | 92.51 | +1.58% | 2.71x | 49285 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD ⭐ | 437.94 | 91.10 | +0.43% | 2.71x | 14233 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, ETH/USD, HYPE/USD, XDG/USD, SOL/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
