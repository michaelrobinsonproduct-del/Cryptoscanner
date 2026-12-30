# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T23:40:42.737148+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52863035824
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 54c94a9b9c6dc7cd8199c444501d8a95a40dd3ba (atomic ledger/results publication)
**Ledger generation:** 5994 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09696 | 109.586 | 96.902 | +8.24% | +0.11% | 2.21x | 6.2 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04285 | 102.779 | 86.493 | +5.00% | +0.26% | 3.18x | 7.0 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | WLD/USD | 0.2567 | 94.545 | 77.601 | +7.00% | +0.39% | 5.27x | 7.8 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | UNI/USD | 4.8866 | 91.935 | 95.399 | +8.28% | +0.34% | 0.48x | 4.5 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003529 | 89.244 | 88.206 | +7.69% | +0.45% | 0.88x | 5.7 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 49852.9 | 88.227 | 81.663 | +3.81% | +0.37% | 1.47x | 0.0 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1279 | 83.833 | 78.654 | +9.50% | +0.87% | 1.08x | 15.7 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 8 | AAVE/USD | 96.3 | 83.047 | 84.536 | +6.31% | +0.52% | 0.59x | 7.3 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1586.16 | 82.923 | 77.738 | +3.25% | +0.40% | 1.32x | 0.1 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.11754 | 77.853 | 74.758 | +3.43% | -0.05% | 1.33x | 8.5 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.396 | 76.585 | 81.576 | +8.96% | +0.08% | 0.46x | 12.6 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | HYPE/USD | 66.09 | 63.757 | 68.399 | +2.02% | -0.02% | 0.54x | 1.5 | 2026-12-30T23:40:34.658387+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.902 | 0.09696 | +0.11% | 2.21x |
| 2 | UNI/USD | 95.399 | 4.8866 | +0.34% | 0.48x |
| 3 | PENGU/USD | 88.206 | 0.003529 | +0.45% | 0.88x |
| 4 | NIGHT/USD | 86.493 | 0.04285 | +0.26% | 3.18x |
| 5 | AAVE/USD | 84.536 | 96.3 | +0.52% | 0.59x |
| 6 | XBT/USD | 81.663 | 49852.9 | +0.37% | 1.47x |
| 7 | LIGHTER/USD | 81.576 | 2.396 | +0.08% | 0.46x |
| 8 | ENA/USD | 78.654 | 0.1279 | +0.87% | 1.08x |
| 9 | ETH/USD | 77.738 | 1586.16 | +0.40% | 1.32x |
| 10 | WLD/USD | 77.601 | 0.2567 | +0.39% | 5.27x |
| 11 | ALGO/USD | 74.758 | 0.11754 | -0.05% | 1.33x |
| 12 | HYPE/USD | 68.399 | 66.09 | -0.02% | 0.54x |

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

- Persisted scans: 5994; predictions: 57954; observations: 3619898.
- Matured sampled outcomes across 1/6/24/48h: 177275; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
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

**Writer:** 52863035824 · **Generation:** 5994 · **Legacy run:** 52863035824
**Main quote time:** 2026-12-30T23:40:42.737148+00:00 · **Legacy report time:** 2026-12-30T23:41:23.913082+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09696 | 109.59 | +0.11% | 2.21x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.04285 | 102.78 | +0.26% | 3.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | WLD/USD ⭐ | 0.2567 | 94.54 | +0.39% | 5.27x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | UNI/USD | 4.8866 | 91.94 | +0.34% | 0.48x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 5 | PENGU/USD | 0.003529 | 89.24 | +0.45% | 0.88x | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD ⭐ | 49852.9 | 88.23 | +0.37% | 1.47x | STRONG 99/100 | HIGH 55/100 | Watch |
| 7 | ENA/USD ⭐ | 0.1279 | 83.83 | +0.87% | 1.08x | STRONG 82/100 | HIGH 68/100 | Watch |
| 8 | AAVE/USD | 96.3 | 83.05 | +0.52% | 0.59x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD ⭐ | 1586.16 | 82.92 | +0.40% | 1.32x | STRONG 96/100 | HIGH 55/100 | Watch |
| 10 | ALGO/USD | 0.11754 | 77.85 | -0.05% | 1.33x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | LIGHTER/USD | 2.396 | 76.58 | +0.08% | 0.46x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 12 | HYPE/USD | 66.09 | 63.76 | -0.02% | 0.54x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49878.9 | 100.00 | +0.37% | 1.47x | 139390 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.09696 | 96.93 | +0.11% | 2.21x | 16531 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1586.75 | 93.84 | +0.40% | 1.32x | 42154 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.0429 | 93.77 | +0.26% | 3.18x | 30055 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | WLD/USD ⭐ | 0.2567 | 83.07 | +0.39% | 5.27x | 3303 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | PEPE/USD | 3.946e-06 | 81.80 | +0.87% | 1.84x | 2856 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 7 | ENA/USD ⭐ | 0.1278 | 79.82 | +0.87% | 1.08x | 4896 | STRONG 85/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD, NIGHT/USD, WLD/USD, XBT/USD, ENA/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
