# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T08:50:19.449914+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51757413949
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 035c19a6eb4aa3060761621ad14494c790c2f387 (atomic ledger/results publication)
**Ledger generation:** 5361 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03873 | 105.828 | 91.713 | +6.66% | +0.08% | 2.37x | 2.6 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1589.23 | 76.594 | 67.897 | +1.85% | +0.28% | 1.73x | 0.1 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 821.03 | 68.394 | 65.103 | +1.59% | -0.19% | 1.42x | 2.1 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.286 | 66.542 | 65.693 | +1.84% | +0.07% | 1.05x | 4.4 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5938 | 61.325 | 66.758 | +1.80% | -0.10% | 0.51x | 1.7 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XRP/USD | 0.81938 | 60.968 | 62.417 | +1.10% | +0.20% | 0.75x | 0.6 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 49944.3 | 58.759 | 65.825 | +1.55% | +0.27% | 0.16x | 0.0 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 61.97 | 57.979 | 63.116 | +1.27% | +0.24% | 0.36x | 1.6 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BAT/USD | 0.06789 | 56.259 | 66.832 | +8.40% | -0.21% | 0.05x | 22.1 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0506508 | 54.016 | 61.548 | +0.95% | +0.10% | 0.19x | 0.2 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.120167 | 52.322 | 52.068 | +0.26% | -0.29% | 1.17x | 0.2 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | LINK/USD | 7.97349 | 51.647 | 57.778 | +0.64% | +0.33% | 0.22x | 1.9 | 2026-12-25T08:50:11.433929+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.713 | 0.03873 | +0.08% | 2.37x |
| 2 | ETH/USD | 67.897 | 1589.23 | +0.28% | 1.73x |
| 3 | BAT/USD | 66.832 | 0.06789 | -0.21% | 0.05x |
| 4 | SUI/USD | 66.758 | 0.5938 | -0.10% | 0.51x |
| 5 | XBT/USD | 65.825 | 49944.3 | +0.27% | 0.16x |
| 6 | NEAR/USD | 65.693 | 2.286 | +0.07% | 1.05x |
| 7 | ZEC/USD | 65.103 | 821.03 | -0.19% | 1.42x |
| 8 | SOL/USD | 63.116 | 61.97 | +0.24% | 0.36x |
| 9 | XRP/USD | 62.417 | 0.81938 | +0.20% | 0.75x |
| 10 | XDG/USD | 61.548 | 0.0506508 | +0.10% | 0.19x |
| 11 | LINK/USD | 57.778 | 7.97349 | +0.33% | 0.22x |
| 12 | XLM/USD | 52.068 | 0.120167 | -0.29% | 1.17x |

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

- Persisted scans: 5361; predictions: 52030; observations: 3237493.
- Matured sampled outcomes across 1/6/24/48h: 154768; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51757413949 · **Generation:** 5361 · **Legacy run:** 51757413949
**Main quote time:** 2026-12-25T08:50:19.449914+00:00 · **Legacy report time:** 2026-12-25T08:50:40.751563+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03873 | 105.83 | +0.08% | 2.37x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1589.23 | 76.59 | +0.28% | 1.73x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 821.03 | 68.39 | -0.19% | 1.42x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.286 | 66.54 | +0.07% | 1.05x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | SUI/USD | 0.5938 | 61.33 | -0.10% | 0.51x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | XRP/USD | 0.81938 | 60.97 | +0.20% | 0.75x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 49944.3 | 58.76 | +0.27% | 0.16x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 61.97 | 57.98 | +0.24% | 0.36x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | BAT/USD | 0.06789 | 56.26 | -0.21% | 0.05x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 10 | XDG/USD | 0.0506508 | 54.02 | +0.10% | 0.19x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD | 0.120167 | 52.32 | -0.29% | 1.17x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | LINK/USD | 7.97349 | 51.65 | +0.33% | 0.22x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03872 | 96.34 | +0.08% | 2.37x | 19957 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1590.63 | 78.87 | +0.28% | 1.73x | 54056 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.286 | 73.61 | +0.07% | 1.05x | 10523 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, ETH/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
