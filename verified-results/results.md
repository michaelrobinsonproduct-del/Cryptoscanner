# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T19:40:23.941012+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49628878087
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 73719af50785aaf94b28a489ca9d2250a0e2a5d6 (atomic ledger/results publication)
**Ledger generation:** 4286 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.9 | 112.973 | 99.230 | +6.53% | +0.22% | 2.27x | 1.5 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10028 | 99.204 | 95.509 | +10.20% | +0.27% | 1.23x | 9.0 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LINK/USD | 7.1644 | 95.796 | 80.511 | +3.99% | +0.06% | 3.71x | 4.8 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 23.077 | 93.540 | 89.256 | +7.24% | +0.57% | 1.14x | 10.4 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | STRONG 77/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CRV/USD | 0.12449 | 90.695 | 77.814 | +6.78% | -0.42% | 4.47x | 7.2 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3651 | 90.263 | 73.866 | +3.03% | +0.28% | 5.13x | 4.7 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | STRK/USD | 0.04481 | 77.903 | 79.166 | +5.86% | +0.02% | 0.86x | 13.4 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 8 | FARTCOIN/USD | 0.0595 | 75.781 | 74.446 | +9.15% | -0.10% | 1.18x | 18.4 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | QNT/USD | 115.34 | 70.392 | 70.319 | +3.73% | -0.42% | 1.22x | 7.8 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1409.03 | 64.856 | 67.851 | +1.84% | -0.33% | 0.87x | 0.1 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | UNI/USD | 3.9474 | 62.590 | 67.260 | +4.08% | -0.18% | 0.63x | 7.6 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | PAXG/USD | 3696.85 | 58.460 | 43.517 | +1.49% | -0.01% | 8.23x | 1.2 | 2026-12-15T19:40:15.334888+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.230 | 64.9 | +0.22% | 2.27x |
| 2 | ALGO/USD | 95.509 | 0.10028 | +0.27% | 1.23x |
| 3 | VVV/USD | 89.256 | 23.077 | +0.57% | 1.14x |
| 4 | LINK/USD | 80.511 | 7.1644 | +0.06% | 3.71x |
| 5 | STRK/USD | 79.166 | 0.04481 | +0.02% | 0.86x |
| 6 | CRV/USD | 77.814 | 0.12449 | -0.42% | 4.47x |
| 7 | FARTCOIN/USD | 74.446 | 0.0595 | -0.10% | 1.18x |
| 8 | NEAR/USD | 73.866 | 2.3651 | +0.28% | 5.13x |
| 9 | QNT/USD | 70.319 | 115.34 | -0.42% | 1.22x |
| 10 | ETH/USD | 67.851 | 1409.03 | -0.33% | 0.87x |
| 11 | UNI/USD | 67.260 | 3.9474 | -0.18% | 0.63x |
| 12 | PAXG/USD | 43.517 | 3696.85 | -0.01% | 8.23x |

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

- Persisted scans: 4286; predictions: 41344; observations: 2591905.
- Matured sampled outcomes across 1/6/24/48h: 122333; gap abstentions: 38239. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49628878087 · **Generation:** 4286 · **Legacy run:** 49628878087
**Main quote time:** 2026-12-15T19:40:23.941012+00:00 · **Legacy report time:** 2026-12-15T19:40:51.978281+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.9 | 112.97 | +0.22% | 2.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10028 | 99.20 | +0.27% | 1.23x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | LINK/USD ⭐ | 7.1644 | 95.80 | +0.06% | 3.71x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD ⭐ | 23.077 | 93.54 | +0.57% | 1.14x | STRONG 87/100 | HIGH 68/100 | Watch |
| 5 | CRV/USD | 0.12449 | 90.69 | -0.42% | 4.47x | STRONG 75/100 | HIGH 66/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.3651 | 90.26 | +0.28% | 5.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | STRK/USD | 0.04481 | 77.90 | +0.02% | 0.86x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 8 | FARTCOIN/USD | 0.0595 | 75.78 | -0.10% | 1.18x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 9 | QNT/USD | 115.34 | 70.39 | -0.42% | 1.22x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1409.03 | 64.86 | -0.33% | 0.87x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | UNI/USD | 3.9474 | 62.59 | -0.18% | 0.63x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | PAXG/USD | 3696.85 | 58.46 | -0.01% | 8.23x | MODERATE 59/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.9 | 99.56 | +0.22% | 2.27x | 18722 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.1644 | 98.48 | +0.06% | 3.71x | 9056 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.364 | 88.98 | +0.28% | 5.13x | 25735 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.10031 | 87.78 | +0.27% | 1.23x | 13329 | STRONG 89/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD ⭐ | 23.077 | 83.96 | +0.57% | 1.14x | 9225 | STRONG 87/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, ALGO/USD, LINK/USD, VVV/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
