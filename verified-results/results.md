# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T10:33:27.536776+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53125279963
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eff22937d720b1c7488df1baa9eaade13efea76d (atomic ledger/results publication)
**Ledger generation:** 6142 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0433 | 104.796 | 89.680 | +6.73% | +0.02% | 6.13x | 4.6 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.6413 | 93.373 | 93.470 | +5.77% | +0.29% | 0.84x | 3.8 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TIA/USD | 0.2583 | 89.687 | 72.740 | +6.52% | +0.39% | 3.70x | 7.7 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 71.24 | 82.787 | 66.902 | +1.80% | +0.21% | 2.48x | 1.4 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LINK/USD | 7.525 | 81.849 | 66.739 | +1.68% | +0.02% | 5.14x | 0.0 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | FARTCOIN/USD | 0.06448 | 78.917 | 77.310 | +8.12% | +0.22% | 1.05x | 17.1 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 7 | STRK/USD | 0.0799 | 71.567 | 70.003 | +3.58% | +1.52% | 0.39x | 20.1 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | ADA/USD | 0.127407 | 67.729 | 66.857 | +2.25% | -0.08% | 1.13x | 7.8 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.76677 | 64.803 | 64.182 | +5.12% | +0.34% | 0.89x | 33.2 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5585 | 62.017 | 66.088 | +1.71% | +0.23% | 0.48x | 1.8 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.107035 | 61.623 | 59.383 | +0.77% | +0.04% | 1.20x | 2.0 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ZEC/USD | 1025.76 | 58.383 | 64.063 | +1.45% | -0.28% | 0.57x | 2.1 | 2027-01-01T10:33:19.561038+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 93.470 | 2.6413 | +0.29% | 0.84x |
| 2 | NIGHT/USD | 89.680 | 0.0433 | +0.02% | 6.13x |
| 3 | FARTCOIN/USD | 77.310 | 0.06448 | +0.22% | 1.05x |
| 4 | TIA/USD | 72.740 | 0.2583 | +0.39% | 3.70x |
| 5 | STRK/USD | 70.003 | 0.0799 | +1.52% | 0.39x |
| 6 | HYPE/USD | 66.902 | 71.24 | +0.21% | 2.48x |
| 7 | ADA/USD | 66.857 | 0.127407 | -0.08% | 1.13x |
| 8 | LINK/USD | 66.739 | 7.525 | +0.02% | 5.14x |
| 9 | SUI/USD | 66.088 | 0.5585 | +0.23% | 0.48x |
| 10 | DGAI/USD | 64.182 | 0.76677 | +0.34% | 0.89x |
| 11 | ZEC/USD | 64.063 | 1025.76 | -0.28% | 0.57x |
| 12 | XLM/USD | 59.383 | 0.107035 | +0.04% | 1.20x |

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

- Persisted scans: 6142; predictions: 59595; observations: 3709493.
- Matured sampled outcomes across 1/6/24/48h: 184980; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1399 (sampled only; not a success-rate estimate).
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

**Writer:** 53125279963 · **Generation:** 6142 · **Legacy run:** 53125279963
**Main quote time:** 2027-01-01T10:33:27.536776+00:00 · **Legacy report time:** 2027-01-01T10:34:17.552058+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.0433 | 104.80 | +0.02% | 6.13x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 2.6413 | 93.37 | +0.29% | 0.84x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2583 | 89.69 | +0.39% | 3.70x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 71.24 | 82.79 | +0.21% | 2.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD | 7.525 | 81.85 | +0.02% | 5.14x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | FARTCOIN/USD ⭐ | 0.06448 | 78.92 | +0.22% | 1.05x | STRONG 79/100 | HIGH 68/100 | Watch |
| 7 | STRK/USD | 0.0799 | 71.57 | +1.52% | 0.39x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 8 | ADA/USD | 0.127407 | 67.73 | -0.08% | 1.13x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | DGAI/USD | 0.76677 | 64.80 | +0.34% | 0.89x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 10 | SUI/USD | 0.5585 | 62.02 | +0.23% | 0.48x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD | 0.107035 | 61.62 | +0.04% | 1.20x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | ZEC/USD | 1025.76 | 58.38 | -0.28% | 0.57x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TIA/USD ⭐ | 0.2589 | 80.14 | +0.39% | 3.70x | 2935 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | FARTCOIN/USD ⭐ | 0.06448 | 77.37 | +0.22% | 1.05x | 2980 | STRONG 79/100 | HIGH 68/100 | Watch |
| 3 | HYPE/USD ⭐ | 71.23 | 77.19 | +0.21% | 2.48x | 14045 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TIA/USD, HYPE/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
