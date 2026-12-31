# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T03:31:35.873506+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52893594515
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9bddfb6daf7e789483a72d6a1de76d7f126593fb (atomic ledger/results publication)
**Ledger generation:** 6012 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.1054 | 106.232 | 96.678 | +8.29% | +0.76% | 1.57x | 6.6 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 69.02 | 95.161 | 84.425 | +4.31% | +0.35% | 1.90x | 1.4 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.6696 | 90.113 | 83.596 | +4.73% | +0.75% | 1.27x | 9.0 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STRK/USD | 0.082 | 89.705 | 91.433 | +11.43% | +0.89% | 0.38x | 17.1 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003647 | 87.647 | 80.605 | +4.74% | -1.59% | 5.03x | 8.2 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.003807 | 86.202 | 89.324 | +7.18% | +0.63% | 0.37x | 5.3 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DASH/USD | 35.679 | 79.816 | 80.892 | +4.28% | +0.08% | 0.85x | 8.1 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5715 | 79.216 | 73.542 | +2.90% | +0.39% | 1.37x | 3.5 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ACU/USD | 0.1144 | 76.713 | 74.008 | +8.85% | +0.88% | 0.83x | 17.5 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XLM/USD | 0.111136 | 75.009 | 73.027 | +2.64% | +0.50% | 0.95x | 0.9 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.526 | 71.713 | 77.981 | +4.99% | -0.75% | 0.75x | 7.9 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1637.9 | 69.057 | 73.995 | +2.72% | +0.05% | 0.48x | 0.1 | 2026-12-31T03:31:27.532589+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.678 | 0.1054 | +0.76% | 1.57x |
| 2 | STRK/USD | 91.433 | 0.082 | +0.89% | 0.38x |
| 3 | PENGU/USD | 89.324 | 0.003807 | +0.63% | 0.37x |
| 4 | HYPE/USD | 84.425 | 69.02 | +0.35% | 1.90x |
| 5 | NEAR/USD | 83.596 | 2.6696 | +0.75% | 1.27x |
| 6 | DASH/USD | 80.892 | 35.679 | +0.08% | 0.85x |
| 7 | PUMP/USD | 80.605 | 0.003647 | -1.59% | 5.03x |
| 8 | LIGHTER/USD | 77.981 | 2.526 | -0.75% | 0.75x |
| 9 | ACU/USD | 74.008 | 0.1144 | +0.88% | 0.83x |
| 10 | ETH/USD | 73.995 | 1637.9 | +0.05% | 0.48x |
| 11 | SUI/USD | 73.542 | 0.5715 | +0.39% | 1.37x |
| 12 | XLM/USD | 73.027 | 0.111136 | +0.50% | 0.95x |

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

- Persisted scans: 6012; predictions: 58164; observations: 3630791.
- Matured sampled outcomes across 1/6/24/48h: 178113; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1188 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52893594515 · **Generation:** 6012 · **Legacy run:** 52893594515
**Main quote time:** 2026-12-31T03:31:35.873506+00:00 · **Legacy report time:** 2026-12-31T03:32:14.058470+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.1054 | 106.23 | +0.76% | 1.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 69.02 | 95.16 | +0.35% | 1.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.6696 | 90.11 | +0.75% | 1.27x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | STRK/USD | 0.082 | 89.71 | +0.89% | 0.38x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 5 | PUMP/USD | 0.003647 | 87.65 | -1.59% | 5.03x | STRONG 74/100 | HIGH 65/100 | Do nothing |
| 6 | PENGU/USD | 0.003807 | 86.20 | +0.63% | 0.37x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 7 | DASH/USD | 35.679 | 79.82 | +0.08% | 0.85x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD ⭐ | 0.5715 | 79.22 | +0.39% | 1.37x | STRONG 95/100 | HIGH 55/100 | Watch |
| 9 | ACU/USD | 0.1144 | 76.71 | +0.88% | 0.83x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 10 | XLM/USD | 0.111136 | 75.01 | +0.50% | 0.95x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 11 | LIGHTER/USD | 2.526 | 71.71 | -0.75% | 0.75x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1637.9 | 69.06 | +0.05% | 0.48x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.1 | 100.00 | +0.35% | 1.90x | 16550 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.10551 | 93.21 | +0.76% | 1.57x | 16039 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.6648 | 88.36 | +0.75% | 1.27x | 33184 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5721 | 83.74 | +0.39% | 1.37x | 7900 | STRONG 97/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, HYPE/USD, NEAR/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
