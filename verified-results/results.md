# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T21:42:13.516258+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51851319122
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 755ccbd438d45e6be07893b7239fd5597d9f6ab4 (atomic ledger/results publication)
**Ledger generation:** 5413 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 406.19 | 106.046 | 89.351 | +5.73% | +0.34% | 7.06x | 11.6 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1589.59 | 86.914 | 67.870 | +1.87% | +0.81% | 7.54x | 0.4 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 820.63 | 85.395 | 59.941 | +1.54% | +2.09% | 3.42x | 11.7 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | DGAI/USD | 0.70544 | 84.976 | 81.080 | +7.17% | +0.47% | 1.16x | 14.6 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 49898.7 | 84.833 | 65.176 | +1.46% | +0.93% | 10.57x | 0.0 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | CC/USD | 0.08652 | 84.202 | 72.435 | +4.87% | +0.30% | 2.03x | 1.2 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.81953 | 81.404 | 62.302 | +1.12% | +0.82% | 5.03x | 1.1 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | NIGHT/USD | 0.03774 | 77.075 | 64.561 | +3.94% | -0.42% | 2.46x | 2.6 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 9 | CAP/USD | 0.10681 | 73.510 | 80.188 | +11.44% | -0.18% | 0.42x | 5.6 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.13103 | 65.597 | 67.352 | +10.50% | +1.54% | 0.05x | 25.2 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5864 | 65.182 | 53.429 | +0.53% | +0.93% | 1.71x | 3.4 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 12 | AAVE/USD | 95.46 | 64.450 | 43.828 | +1.20% | +1.12% | 15.17x | 5.2 | 2026-12-25T21:42:05.919007+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 89.351 | 406.19 | +0.34% | 7.06x |
| 2 | DGAI/USD | 81.080 | 0.70544 | +0.47% | 1.16x |
| 3 | CAP/USD | 80.188 | 0.10681 | -0.18% | 0.42x |
| 4 | CC/USD | 72.435 | 0.08652 | +0.30% | 2.03x |
| 5 | ETH/USD | 67.870 | 1589.59 | +0.81% | 7.54x |
| 6 | USELESS/USD | 67.352 | 0.13103 | +1.54% | 0.05x |
| 7 | XBT/USD | 65.176 | 49898.7 | +0.93% | 10.57x |
| 8 | NIGHT/USD | 64.561 | 0.03774 | -0.42% | 2.46x |
| 9 | XRP/USD | 62.302 | 0.81953 | +0.82% | 5.03x |
| 10 | ZEC/USD | 59.941 | 820.63 | +2.09% | 3.42x |
| 11 | SUI/USD | 53.429 | 0.5864 | +0.93% | 1.71x |
| 12 | AAVE/USD | 43.828 | 95.46 | +1.12% | 15.17x |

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

- Persisted scans: 5413; predictions: 52627; observations: 3268849.
- Matured sampled outcomes across 1/6/24/48h: 157132; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51851319122 · **Generation:** 5413 · **Legacy run:** 51851319122
**Main quote time:** 2026-12-25T21:42:13.516258+00:00 · **Legacy report time:** 2026-12-25T21:42:46.065307+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 406.19 | 106.05 | +0.34% | 7.06x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1589.59 | 86.91 | +0.81% | 7.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 820.63 | 85.40 | +2.09% | 3.42x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.70544 | 84.98 | +0.47% | 1.16x | STRONG 82/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD ⭐ | 49898.7 | 84.83 | +0.93% | 10.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | CC/USD ⭐ | 0.08652 | 84.20 | +0.30% | 2.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.81953 | 81.40 | +0.82% | 5.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | NIGHT/USD | 0.03774 | 77.07 | -0.42% | 2.46x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 9 | CAP/USD | 0.10681 | 73.51 | -0.18% | 0.42x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 10 | USELESS/USD | 0.13103 | 65.60 | +1.54% | 0.05x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 11 | SUI/USD | 0.5864 | 65.18 | +0.93% | 1.71x | STRONG 78/100 | HIGH 55/100 | Watch |
| 12 | AAVE/USD | 95.46 | 64.45 | +1.12% | 15.17x | STRONG 87/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 405.69 | 94.02 | +0.34% | 7.06x | 12553 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08652 | 93.04 | +0.30% | 2.03x | 8581 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1588.22 | 83.69 | +0.81% | 7.54x | 44043 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.70535 | 80.05 | +0.47% | 1.16x | 40997 | STRONG 80/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD ⭐ | 49876.4 | 79.67 | +0.93% | 10.57x | 158873 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ZEC/USD ⭐ | 819.81 | 74.53 | +2.09% | 3.42x | 35192 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.81953 | 72.99 | +0.82% | 5.03x | 25250 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, ETH/USD, ZEC/USD, DGAI/USD, XBT/USD, CC/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
