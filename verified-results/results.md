# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T11:17:30.241686+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53130005561
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6aaf52a732391a0bfff48ec5a24864f1bdda7737 (atomic ledger/results publication)
**Ledger generation:** 6145 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.7156 | 113.035 | 93.922 | +8.74% | +0.82% | 2.90x | 12.2 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | FARTCOIN/USD | 0.06614 | 105.302 | 81.456 | +10.90% | +1.77% | 7.95x | 12.1 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5609 | 86.749 | 69.152 | +2.15% | +0.52% | 2.67x | 1.8 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.08187 | 84.316 | 86.287 | +6.13% | +0.04% | 0.78x | 23.3 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ADA/USD | 0.128934 | 83.520 | 76.764 | +3.48% | +0.27% | 1.54x | 5.2 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.75172 | 82.704 | 67.204 | +1.75% | +0.10% | 3.56x | 0.1 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LINK/USD | 7.58218 | 78.969 | 69.740 | +2.45% | +0.28% | 1.78x | 4.8 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | NIGHT/USD | 0.04368 | 78.687 | 83.541 | +7.67% | -0.05% | 0.54x | 2.3 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HYPE/USD | 71.92 | 78.073 | 73.015 | +2.77% | +0.59% | 1.21x | 2.8 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TIA/USD | 0.2637 | 76.951 | 74.945 | +8.74% | -0.38% | 1.39x | 3.8 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1287 | 75.795 | 77.791 | +5.32% | +0.47% | 0.57x | 7.8 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1619.67 | 73.035 | 64.688 | +1.39% | +0.00% | 1.83x | 0.1 | 2027-01-01T11:17:21.986400+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 93.922 | 2.7156 | +0.82% | 2.90x |
| 2 | STRK/USD | 86.287 | 0.08187 | +0.04% | 0.78x |
| 3 | NIGHT/USD | 83.541 | 0.04368 | -0.05% | 0.54x |
| 4 | FARTCOIN/USD | 81.456 | 0.06614 | +1.77% | 7.95x |
| 5 | ENA/USD | 77.791 | 0.1287 | +0.47% | 0.57x |
| 6 | ADA/USD | 76.764 | 0.128934 | +0.27% | 1.54x |
| 7 | TIA/USD | 74.945 | 0.2637 | -0.38% | 1.39x |
| 8 | HYPE/USD | 73.015 | 71.92 | +0.59% | 1.21x |
| 9 | LINK/USD | 69.740 | 7.58218 | +0.28% | 1.78x |
| 10 | SUI/USD | 69.152 | 0.5609 | +0.52% | 2.67x |
| 11 | XRP/USD | 67.204 | 0.75172 | +0.10% | 3.56x |
| 12 | ETH/USD | 64.688 | 1619.67 | +0.00% | 1.83x |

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

- Persisted scans: 6145; predictions: 59631; observations: 3711311.
- Matured sampled outcomes across 1/6/24/48h: 185132; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53130005561 · **Generation:** 6145 · **Legacy run:** 53130005561
**Main quote time:** 2027-01-01T11:17:30.241686+00:00 · **Legacy report time:** 2027-01-01T11:18:08.686211+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.7156 | 113.04 | +0.82% | 2.90x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | FARTCOIN/USD ⭐ | 0.06614 | 105.30 | +1.77% | 7.95x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5609 | 86.75 | +0.52% | 2.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD | 0.08187 | 84.32 | +0.04% | 0.78x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 5 | ADA/USD ⭐ | 0.128934 | 83.52 | +0.27% | 1.54x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.75172 | 82.70 | +0.10% | 3.56x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | LINK/USD ⭐ | 7.58218 | 78.97 | +0.28% | 1.78x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 8 | NIGHT/USD | 0.04368 | 78.69 | -0.05% | 0.54x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | HYPE/USD ⭐ | 71.92 | 78.07 | +0.59% | 1.21x | STRONG 84/100 | HIGH 62/100 | Watch |
| 10 | TIA/USD | 0.2637 | 76.95 | -0.38% | 1.39x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 11 | ENA/USD | 0.1287 | 75.80 | +0.47% | 0.57x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1619.67 | 73.03 | +0.00% | 1.83x | STRONG 72/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.7151 | 95.09 | +0.82% | 2.90x | 22230 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD | 0.5416 | 93.50 | +0.35% | 13.63x | 8282 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD ⭐ | 0.06644 | 90.83 | +1.77% | 7.95x | 3200 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | ADA/USD ⭐ | 0.128934 | 85.11 | +0.27% | 1.54x | 13495 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.5617 | 84.20 | +0.52% | 2.67x | 6846 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 71.93 | 82.49 | +0.59% | 1.21x | 13224 | STRONG 86/100 | HIGH 62/100 | Watch |
| 7 | LINK/USD ⭐ | 7.58218 | 77.30 | +0.28% | 1.78x | 16952 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, FARTCOIN/USD, SUI/USD, ADA/USD, LINK/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
