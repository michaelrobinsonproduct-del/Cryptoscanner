# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T23:57:16.400590+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50555816624
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7a4137ccaede8c8c50ed0ef74afab21ca7765b91 (atomic ledger/results publication)
**Ledger generation:** 4729 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.6671 | 109.284 | 96.427 | +8.79% | +0.09% | 2.24x | 7.1 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1333 | 96.791 | 96.243 | +10.81% | -0.45% | 1.28x | 7.5 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0501593 | 95.552 | 80.855 | +4.74% | +0.12% | 2.41x | 0.5 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03893 | 95.328 | 87.856 | +8.50% | +0.36% | 1.57x | 2.6 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.6106 | 93.213 | 77.885 | +3.39% | +0.07% | 8.58x | 1.6 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 378.96 | 92.175 | 94.071 | +5.86% | -0.01% | 0.81x | 3.9 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LTC/USD | 43.88 | 87.350 | 87.904 | +5.03% | +0.39% | 0.75x | 4.6 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 60.27 | 82.825 | 85.476 | +4.47% | -0.08% | 0.78x | 1.7 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PEPE/USD | 4.133e-06 | 78.908 | 81.441 | +4.39% | +0.12% | 0.69x | 4.8 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1564.27 | 78.163 | 77.444 | +3.28% | +0.12% | 1.01x | 1.0 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XLM/USD | 0.120799 | 78.100 | 70.557 | +2.33% | +0.36% | 1.57x | 1.6 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XBT/USD | 47068.5 | 73.039 | 75.950 | +2.99% | +0.01% | 0.70x | 0.0 | 2026-12-19T23:57:10.069353+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.427 | 178.6671 | +0.09% | 2.24x |
| 2 | ENA/USD | 96.243 | 0.1333 | -0.45% | 1.28x |
| 3 | XMR/USD | 94.071 | 378.96 | -0.01% | 0.81x |
| 4 | LTC/USD | 87.904 | 43.88 | +0.39% | 0.75x |
| 5 | NIGHT/USD | 87.856 | 0.03893 | +0.36% | 1.57x |
| 6 | SOL/USD | 85.476 | 60.27 | -0.08% | 0.78x |
| 7 | PEPE/USD | 81.441 | 4.133e-06 | +0.12% | 0.69x |
| 8 | XDG/USD | 80.855 | 0.0501593 | +0.12% | 2.41x |
| 9 | SUI/USD | 77.885 | 0.6106 | +0.07% | 8.58x |
| 10 | ETH/USD | 77.444 | 1564.27 | +0.12% | 1.01x |
| 11 | XBT/USD | 75.950 | 47068.5 | +0.01% | 0.70x |
| 12 | XLM/USD | 70.557 | 0.120799 | +0.36% | 1.57x |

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

- Persisted scans: 4729; predictions: 46612; observations: 2857569.
- Matured sampled outcomes across 1/6/24/48h: 137314; gap abstentions: 45110. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50555816624 · **Generation:** 4729 · **Legacy run:** 50555816624
**Main quote time:** 2026-12-19T23:57:16.400590+00:00 · **Legacy report time:** 2026-12-19T23:57:55.138047+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.6671 | 109.28 | +0.09% | 2.24x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD | 0.1333 | 96.79 | -0.45% | 1.28x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0501593 | 95.55 | +0.12% | 2.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03893 | 95.33 | +0.36% | 1.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.6106 | 93.21 | +0.07% | 8.58x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD | 378.96 | 92.17 | -0.01% | 0.81x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 7 | LTC/USD | 43.88 | 87.35 | +0.39% | 0.75x | STRONG 74/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 60.27 | 82.82 | -0.08% | 0.78x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 9 | PEPE/USD | 4.133e-06 | 78.91 | +0.12% | 0.69x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD ⭐ | 1564.27 | 78.16 | +0.12% | 1.01x | STRONG 74/100 | HIGH 62/100 | Watch |
| 11 | XLM/USD | 0.120799 | 78.10 | +0.36% | 1.57x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 12 | XBT/USD | 47068.5 | 73.04 | +0.01% | 0.70x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.5443 | 100.00 | +0.09% | 2.24x | 13997 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0501427 | 97.76 | +0.12% | 2.41x | 8397 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.61 | 96.34 | +0.07% | 8.58x | 7738 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1563.57 | 91.08 | +0.12% | 1.01x | 45344 | STRONG 81/100 | HIGH 62/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03896 | 81.84 | +0.36% | 1.57x | 19078 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, XDG/USD, NIGHT/USD, SUI/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
