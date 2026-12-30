# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T09:05:59.415219+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52716676195
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 370f7a0e99a29ee3ce3c2d09189a0e5736924a5f (atomic ledger/results publication)
**Ledger generation:** 5921 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04542 | 112.207 | 92.969 | +11.30% | +0.97% | 2.44x | 13.2 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09882 | 111.425 | 98.986 | +10.31% | -0.51% | 3.00x | 2.0 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06521 | 96.924 | 89.755 | +11.13% | +1.18% | 1.13x | 12.3 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | STRONG 78/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 956.09 | 95.772 | 96.967 | +10.55% | +0.31% | 0.72x | 6.1 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3927 | 88.345 | 87.040 | +4.97% | +0.56% | 0.85x | 5.4 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11981 | 86.584 | 89.247 | +5.43% | -0.66% | 1.06x | 7.5 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 60.57 | 85.157 | 69.166 | +2.14% | +0.20% | 2.78x | 1.7 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003568 | 82.198 | 93.629 | +8.88% | -1.43% | 0.57x | 5.6 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | ENA/USD | 0.1242 | 80.127 | 73.409 | +6.34% | +1.47% | 0.94x | 16.1 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1575.6 | 79.706 | 72.926 | +2.57% | +0.17% | 1.59x | 0.1 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XBT/USD | 48766.4 | 70.085 | 65.826 | +1.55% | +0.29% | 1.28x | 0.0 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.56 | 58.815 | 61.084 | +2.12% | +0.34% | 0.60x | 1.8 | 2026-12-30T09:05:50.950835+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.986 | 0.09882 | -0.51% | 3.00x |
| 2 | ZEC/USD | 96.967 | 956.09 | +0.31% | 0.72x |
| 3 | PENGU/USD | 93.629 | 0.003568 | -1.43% | 0.57x |
| 4 | NIGHT/USD | 92.969 | 0.04542 | +0.97% | 2.44x |
| 5 | STRK/USD | 89.755 | 0.06521 | +1.18% | 1.13x |
| 6 | ALGO/USD | 89.247 | 0.11981 | -0.66% | 1.06x |
| 7 | NEAR/USD | 87.040 | 2.3927 | +0.56% | 0.85x |
| 8 | ENA/USD | 73.409 | 0.1242 | +1.47% | 0.94x |
| 9 | ETH/USD | 72.926 | 1575.6 | +0.17% | 1.59x |
| 10 | SOL/USD | 69.166 | 60.57 | +0.20% | 2.78x |
| 11 | XBT/USD | 65.826 | 48766.4 | +0.29% | 1.28x |
| 12 | SUI/USD | 61.084 | 0.56 | +0.34% | 0.60x |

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

- Persisted scans: 5921; predictions: 57082; observations: 3575763.
- Matured sampled outcomes across 1/6/24/48h: 173986; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1170 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52716676195 · **Generation:** 5921 · **Legacy run:** 52716676195
**Main quote time:** 2026-12-30T09:05:59.415219+00:00 · **Legacy report time:** 2026-12-30T09:06:40.400980+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04542 | 112.21 | +0.97% | 2.44x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD | 0.09882 | 111.42 | -0.51% | 3.00x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD ⭐ | 0.06521 | 96.92 | +1.18% | 1.13x | STRONG 88/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 956.09 | 95.77 | +0.31% | 0.72x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD | 2.3927 | 88.34 | +0.56% | 0.85x | STRONG 74/100 | HIGH 62/100 | Watch |
| 6 | ALGO/USD | 0.11981 | 86.58 | -0.66% | 1.06x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD ⭐ | 60.57 | 85.16 | +0.20% | 2.78x | STRONG 98/100 | HIGH 55/100 | Watch |
| 8 | PENGU/USD | 0.003568 | 82.20 | -1.43% | 0.57x | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | ENA/USD | 0.1242 | 80.13 | +1.47% | 0.94x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD ⭐ | 1575.6 | 79.71 | +0.17% | 1.59x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | XBT/USD | 48766.4 | 70.08 | +0.29% | 1.28x | STRONG 70/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.56 | 58.82 | +0.34% | 0.60x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04551 | 99.66 | +0.97% | 2.44x | 31433 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD | 0.5409 | 94.59 | +0.84% | 10.18x | 7606 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | INJ/USD | 5.162 | 90.58 | +0.53% | 3.61x | 3497 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | STRK/USD ⭐ | 0.06526 | 86.63 | +1.18% | 1.13x | 13066 | STRONG 83/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD ⭐ | 1576.35 | 86.13 | +0.17% | 1.59x | 38707 | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD ⭐ | 60.58 | 82.33 | +0.20% | 2.78x | 28563 | STRONG 96/100 | HIGH 55/100 | Watch |
| 7 | DASH/USD | 33.372 | 81.30 | +0.72% | 1.05x | 3852 | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** NIGHT/USD, STRK/USD, SOL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
