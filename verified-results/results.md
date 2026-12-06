# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T20:47:40.496495+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47699508869
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0238fd290ccb8718c36b5be2448f7e2c1e713189 (atomic ledger/results publication)
**Ledger generation:** 3294 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 34.73 | 115.561 | 97.118 | +7.72% | +1.02% | 2.34x | 5.8 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.0542 | 110.798 | 93.748 | +8.26% | +0.41% | 8.02x | 4.4 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1450.29 | 103.451 | 99.690 | +9.22% | +0.27% | 1.24x | 0.6 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 62 | 102.746 | 99.193 | +9.64% | +0.31% | 1.20x | 1.6 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 5 | HYPE/USD | 62.57 | 98.921 | 98.402 | +6.54% | +0.64% | 0.73x | 3.2 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 46634.1 | 98.550 | 99.517 | +8.38% | +0.32% | 0.74x | 1.0 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | QNT/USD | 121.32 | 98.278 | 95.005 | +8.55% | +1.44% | 0.61x | 6.6 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.049218 | 94.552 | 99.087 | +10.63% | +0.20% | 0.45x | 1.8 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.779 | 94.377 | 94.490 | +5.69% | +0.43% | 0.77x | 0.6 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5941 | 94.243 | 95.460 | +5.90% | +0.30% | 0.73x | 1.7 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 463.13 | 93.797 | 86.433 | +9.04% | +0.37% | 1.55x | 1.9 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | INJ/USD | 5.36 | 93.471 | 95.337 | +9.86% | +0.02% | 0.80x | 9.3 | 2026-12-06T20:47:31.932532+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.690 | 1450.29 | +0.27% | 1.24x |
| 2 | XBT/USD | 99.517 | 46634.1 | +0.32% | 0.74x |
| 3 | SOL/USD | 99.193 | 62 | +0.31% | 1.20x |
| 4 | XDG/USD | 99.087 | 0.049218 | +0.20% | 0.45x |
| 5 | HYPE/USD | 98.402 | 62.57 | +0.64% | 0.73x |
| 6 | LTC/USD | 97.118 | 34.73 | +1.02% | 2.34x |
| 7 | SUI/USD | 95.460 | 0.5941 | +0.30% | 0.73x |
| 8 | INJ/USD | 95.337 | 5.36 | +0.02% | 0.80x |
| 9 | QNT/USD | 95.005 | 121.32 | +1.44% | 0.61x |
| 10 | XRP/USD | 94.490 | 0.779 | +0.43% | 0.77x |
| 11 | UNI/USD | 93.748 | 4.0542 | +0.41% | 8.02x |
| 12 | BNB/USD | 86.433 | 463.13 | +0.37% | 1.55x |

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

- Persisted scans: 3294; predictions: 30489; observations: 1997818.
- Matured sampled outcomes across 1/6/24/48h: 85814; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 584 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47699508869 · **Generation:** 3294 · **Legacy run:** 47699508869
**Main quote time:** 2026-12-06T20:47:40.496495+00:00 · **Legacy report time:** 2026-12-06T20:48:17.880490+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 34.73 | 115.56 | +1.02% | 2.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.0542 | 110.80 | +0.41% | 8.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1450.29 | 103.45 | +0.27% | 1.24x | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 62 | 102.75 | +0.31% | 1.20x | STRONG 95/100 | HIGH 62/100 | Watch |
| 5 | HYPE/USD | 62.57 | 98.92 | +0.64% | 0.73x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 46634.1 | 98.55 | +0.32% | 0.74x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 7 | QNT/USD | 121.32 | 98.28 | +1.44% | 0.61x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.049218 | 94.55 | +0.20% | 0.45x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.779 | 94.38 | +0.43% | 0.77x | STRONG 77/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.5941 | 94.24 | +0.30% | 0.73x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD ⭐ | 463.13 | 93.80 | +0.37% | 1.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | INJ/USD | 5.36 | 93.47 | +0.02% | 0.80x | MODERATE 67/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1450.97 | 100.00 | +0.27% | 1.24x | 62167 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 34.69 | 100.00 | +1.02% | 2.34x | 19174 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 62.03 | 98.50 | +0.31% | 1.20x | 59261 | STRONG 94/100 | HIGH 62/100 | Watch |
| 4 | LINK/USD | 7.6004 | 96.99 | +0.43% | 6.83x | 13865 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | UNI/USD ⭐ | 4.0542 | 96.95 | +0.41% | 8.02x | 11463 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD ⭐ | 463.13 | 90.58 | +0.37% | 1.55x | 7410 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD, UNI/USD, ETH/USD, SOL/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
