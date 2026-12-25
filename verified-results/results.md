# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T20:57:03.859314+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51846059641
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9dd61cdd6ffbb07e6c81b696bfb03ddb2e9ec295 (atomic ledger/results publication)
**Ledger generation:** 5410 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.106425 | 96.749 | 78.848 | +11.03% | +0.58% | 4.41x | 8.1 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | USELESS/USD | 0.12832 | 96.087 | 65.399 | +8.21% | +3.14% | 16.40x | 28.9 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70691 | 81.817 | 80.487 | +7.40% | +0.18% | 1.04x | 15.8 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XMR/USD | 400.23 | 81.309 | 81.034 | +4.18% | +0.62% | 0.72x | 6.5 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4894 | 79.251 | 56.755 | +3.04% | +1.50% | 3.33x | 0.7 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1572.01 | 74.505 | 60.172 | +0.74% | -0.13% | 2.67x | 0.1 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 49319.5 | 71.895 | 56.933 | +0.28% | -0.01% | 3.60x | 0.0 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.08586 | 67.602 | 66.730 | +4.07% | -0.19% | 1.18x | 1.2 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03764 | 58.264 | 62.500 | +3.66% | -0.32% | 0.74x | 2.7 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TAO/USD | 169.0582 | 38.695 | 41.281 | +0.26% | +0.10% | 0.69x | 4.4 | 2026-12-25T20:56:55.546529+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 81.034 | 400.23 | +0.62% | 0.72x |
| 2 | DGAI/USD | 80.487 | 0.70691 | +0.18% | 1.04x |
| 3 | CAP/USD | 78.848 | 0.106425 | +0.58% | 4.41x |
| 4 | CC/USD | 66.730 | 0.08586 | -0.19% | 1.18x |
| 5 | USELESS/USD | 65.399 | 0.12832 | +3.14% | 16.40x |
| 6 | NIGHT/USD | 62.500 | 0.03764 | -0.32% | 0.74x |
| 7 | ETH/USD | 60.172 | 1572.01 | -0.13% | 2.67x |
| 8 | XBT/USD | 56.933 | 49319.5 | -0.01% | 3.60x |
| 9 | PEARL/USD | 56.755 | 1.4894 | +1.50% | 3.33x |
| 10 | TAO/USD | 41.281 | 169.0582 | +0.10% | 0.69x |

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

- Persisted scans: 5410; predictions: 52592; observations: 3267040.
- Matured sampled outcomes across 1/6/24/48h: 156964; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51846059641 · **Generation:** 5410 · **Legacy run:** 51846059641
**Main quote time:** 2026-12-25T20:57:03.859314+00:00 · **Legacy report time:** 2026-12-25T20:57:30.944084+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.106425 | 96.75 | +0.58% | 4.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.12832 | 96.09 | +3.14% | 16.40x | STRONG 100/100 | VERY_HIGH 82/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.70691 | 81.82 | +0.18% | 1.04x | STRONG 71/100 | HIGH 68/100 | Watch |
| 4 | XMR/USD | 400.23 | 81.31 | +0.62% | 0.72x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEARL/USD ⭐ | 1.4894 | 79.25 | +1.50% | 3.33x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | ETH/USD | 1572.01 | 74.51 | -0.13% | 2.67x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 49319.5 | 71.90 | -0.01% | 3.60x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | CC/USD | 0.08586 | 67.60 | -0.19% | 1.18x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | NIGHT/USD | 0.03764 | 58.26 | -0.32% | 0.74x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TAO/USD | 169.0582 | 38.70 | +0.10% | 0.69x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.12824 | 88.91 | +3.14% | 16.40x | 3083 | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 2 | CAP/USD ⭐ | 0.106434 | 84.47 | +0.58% | 4.41x | 8608 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | PEARL/USD ⭐ | 1.4894 | 84.06 | +1.50% | 3.33x | 9113 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.7075 | 82.16 | +0.18% | 1.04x | 41140 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CAP/USD, USELESS/USD, DGAI/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
