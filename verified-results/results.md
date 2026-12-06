# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T09:36:59.445436+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47633843172
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c458876d6672e589ca29d78b2b724b7092e84905 (atomic ledger/results publication)
**Ledger generation:** 3226 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06904 | 116.116 | 85.516 | +8.67% | +6.33% | 1.56x | 29.0 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.199e-06 | 107.134 | 88.696 | +6.42% | +1.62% | 2.03x | 15.6 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 60.96 | 96.753 | 79.937 | +3.80% | +0.36% | 3.20x | 3.3 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1402.55 | 95.010 | 93.073 | +5.62% | +0.10% | 1.14x | 2.6 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0460811 | 86.490 | 79.456 | +3.57% | +0.05% | 1.68x | 1.1 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TAO/USD | 149.1851 | 85.578 | 75.710 | +3.51% | -0.68% | 2.33x | 7.7 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 7 | INJ/USD | 5.182 | 85.183 | 92.677 | +6.21% | -0.17% | 0.34x | 11.6 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | SOL/USD | 59.16 | 81.686 | 86.462 | +4.62% | -0.22% | 0.63x | 1.7 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 44288.6 | 77.217 | 74.675 | +2.93% | +0.38% | 1.07x | 1.7 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BCH/USD | 168.47 | 76.995 | 86.655 | +6.72% | -0.29% | 0.18x | 9.5 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DRV/USD | 0.35047 | 74.750 | 74.464 | +6.34% | +0.19% | 0.93x | 12.3 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | BNB/USD | 440.05 | 69.396 | 73.868 | +3.60% | -0.10% | 0.61x | 3.2 | 2026-12-06T09:36:51.685912+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 93.073 | 1402.55 | +0.10% | 1.14x |
| 2 | INJ/USD | 92.677 | 5.182 | -0.17% | 0.34x |
| 3 | PEPE/USD | 88.696 | 3.199e-06 | +1.62% | 2.03x |
| 4 | BCH/USD | 86.655 | 168.47 | -0.29% | 0.18x |
| 5 | SOL/USD | 86.462 | 59.16 | -0.22% | 0.63x |
| 6 | STRK/USD | 85.516 | 0.06904 | +6.33% | 1.56x |
| 7 | HYPE/USD | 79.937 | 60.96 | +0.36% | 3.20x |
| 8 | XDG/USD | 79.456 | 0.0460811 | +0.05% | 1.68x |
| 9 | TAO/USD | 75.710 | 149.1851 | -0.68% | 2.33x |
| 10 | XBT/USD | 74.675 | 44288.6 | +0.38% | 1.07x |
| 11 | DRV/USD | 74.464 | 0.35047 | +0.19% | 0.93x |
| 12 | BNB/USD | 73.868 | 440.05 | -0.10% | 0.61x |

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

- Persisted scans: 3226; predictions: 29673; observations: 1956528.
- Matured sampled outcomes across 1/6/24/48h: 83156; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 510 (sampled only; not a success-rate estimate).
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

**Writer:** 47633843172 · **Generation:** 3226 · **Legacy run:** 47633843172
**Main quote time:** 2026-12-06T09:36:59.445436+00:00 · **Legacy report time:** 2026-12-06T09:37:35.468626+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06904 | 116.12 | +6.33% | 1.56x | STRONG 95/100 | VERY_HIGH 77/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.199e-06 | 107.13 | +1.62% | 2.03x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 60.96 | 96.75 | +0.36% | 3.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1402.55 | 95.01 | +0.10% | 1.14x | STRONG 83/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD | 0.0460811 | 86.49 | +0.05% | 1.68x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD | 149.1851 | 85.58 | -0.68% | 2.33x | STRONG 73/100 | HIGH 61/100 | Watch |
| 7 | INJ/USD | 5.182 | 85.18 | -0.17% | 0.34x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 8 | SOL/USD | 59.16 | 81.69 | -0.22% | 0.63x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD ⭐ | 44288.6 | 77.22 | +0.38% | 1.07x | STRONG 84/100 | HIGH 62/100 | Watch |
| 10 | BCH/USD | 168.47 | 76.99 | -0.29% | 0.18x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | DRV/USD | 0.35047 | 74.75 | +0.19% | 0.93x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 12 | BNB/USD | 440.05 | 69.40 | -0.10% | 0.61x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.96 | 96.81 | +0.36% | 3.20x | 48350 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1401.87 | 96.17 | +0.10% | 1.14x | 96087 | STRONG 83/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD ⭐ | 0.06928 | 95.24 | +6.33% | 1.56x | 30193 | STRONG 93/100 | VERY_HIGH 77/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.199e-06 | 91.94 | +1.62% | 2.03x | 10507 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 44290.9 | 87.81 | +0.38% | 1.07x | 292671 | STRONG 89/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STRK/USD, PEPE/USD, HYPE/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
