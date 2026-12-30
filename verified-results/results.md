# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T05:09:23.932470+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52683804945
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7eb23dc253e540a81111b3322921aa4549a73f0e (atomic ledger/results publication)
**Ledger generation:** 5899 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09486 | 102.383 | 89.456 | +5.89% | +1.19% | 1.70x | 9.5 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 36.541 | 85.736 | 68.853 | +2.49% | +0.38% | 4.02x | 7.1 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 893.78 | 73.645 | 74.504 | +3.35% | +0.87% | 0.48x | 7.8 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 65.55 | 69.318 | 62.558 | +1.19% | +0.63% | 1.36x | 1.5 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STRK/USD | 0.06338 | 67.814 | 77.816 | +8.01% | -0.47% | 0.23x | 28.3 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | UNI/USD | 4.547 | 66.965 | 51.865 | +0.75% | +0.02% | 8.31x | 2.9 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003416 | 65.893 | 70.308 | +4.24% | -0.99% | 1.05x | 8.8 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.75306 | 63.883 | 57.748 | +0.46% | +0.43% | 1.40x | 0.9 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04228 | 61.785 | 64.360 | +3.60% | -0.02% | 0.75x | 11.8 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | KMNO/USD | 0.01859 | 58.451 | 59.006 | +4.38% | +0.87% | 0.51x | 5.4 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | ETH/USD | 1553.08 | 57.444 | 61.795 | +1.10% | +0.50% | 0.32x | 1.8 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 48288.7 | 52.598 | 58.863 | +0.55% | +0.43% | 0.16x | 0.0 | 2026-12-30T05:09:16.078753+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.456 | 0.09486 | +1.19% | 1.70x |
| 2 | STRK/USD | 77.816 | 0.06338 | -0.47% | 0.23x |
| 3 | ZEC/USD | 74.504 | 893.78 | +0.87% | 0.48x |
| 4 | PENGU/USD | 70.308 | 0.003416 | -0.99% | 1.05x |
| 5 | VVV/USD | 68.853 | 36.541 | +0.38% | 4.02x |
| 6 | NIGHT/USD | 64.360 | 0.04228 | -0.02% | 0.75x |
| 7 | HYPE/USD | 62.558 | 65.55 | +0.63% | 1.36x |
| 8 | ETH/USD | 61.795 | 1553.08 | +0.50% | 0.32x |
| 9 | KMNO/USD | 59.006 | 0.01859 | +0.87% | 0.51x |
| 10 | XBT/USD | 58.863 | 48288.7 | +0.43% | 0.16x |
| 11 | XRP/USD | 57.748 | 0.75306 | +0.43% | 1.40x |
| 12 | UNI/USD | 51.865 | 4.547 | +0.02% | 8.31x |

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

- Persisted scans: 5899; predictions: 56818; observations: 3562472.
- Matured sampled outcomes across 1/6/24/48h: 173137; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1162 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52683804945 · **Generation:** 5899 · **Legacy run:** 52683804945
**Main quote time:** 2026-12-30T05:09:23.932470+00:00 · **Legacy report time:** 2026-12-30T05:10:02.176265+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09486 | 102.38 | +1.19% | 1.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 36.541 | 85.74 | +0.38% | 4.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 893.78 | 73.64 | +0.87% | 0.48x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD ⭐ | 65.55 | 69.32 | +0.63% | 1.36x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | STRK/USD | 0.06338 | 67.81 | -0.47% | 0.23x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 6 | UNI/USD | 4.547 | 66.96 | +0.02% | 8.31x | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | PENGU/USD | 0.003416 | 65.89 | -0.99% | 1.05x | WEAK 43/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD ⭐ | 0.75306 | 63.88 | +0.43% | 1.40x | STRONG 87/100 | HIGH 55/100 | Watch |
| 9 | NIGHT/USD | 0.04228 | 61.78 | -0.02% | 0.75x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | KMNO/USD | 0.01859 | 58.45 | +0.87% | 0.51x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 11 | ETH/USD ⭐ | 1553.08 | 57.44 | +0.50% | 0.32x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 48288.7 | 52.60 | +0.43% | 0.16x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09499 | 94.60 | +1.19% | 1.70x | 17286 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 36.615 | 83.64 | +0.38% | 4.02x | 14000 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 65.64 | 75.19 | +0.77% | 6.29x | 19382 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.75325 | 67.81 | +0.76% | 8.81x | 20450 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1555.34 | 64.99 | +0.90% | 1.18x | 37614 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD, VVV/USD, HYPE/USD, XRP/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
