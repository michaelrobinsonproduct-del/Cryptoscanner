# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T02:11:55.009938+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50206395484
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3cdab18546a192eccddb630d476e42ba1bbc0649 (atomic ledger/results publication)
**Ledger generation:** 4546 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.093866 | 77.008 | 65.674 | +2.28% | +0.94% | 1.67x | 0.1 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.129169 | 75.483 | 65.177 | +1.74% | -0.94% | 4.64x | 4.0 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2287 | 75.129 | 60.151 | +3.34% | +0.53% | 2.23x | 13.1 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.03563 | 64.951 | 58.276 | +1.80% | -0.84% | 2.09x | 2.8 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.783e-06 | 64.594 | 53.398 | +0.88% | -0.76% | 2.71x | 2.6 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SUI/USD | 0.566 | 59.522 | 64.153 | +1.43% | -0.67% | 0.87x | 1.8 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 62.85 | 57.832 | 57.216 | +0.54% | -0.22% | 1.17x | 3.2 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 44946.7 | 57.613 | 57.679 | +0.38% | -0.76% | 1.37x | 0.0 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1181 | 55.599 | 62.297 | +2.25% | -0.42% | 0.54x | 16.9 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | XAUT/USD | 3684.2 | 53.827 | 41.303 | +0.30% | -0.07% | 2.29x | 3.0 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XLM/USD | 0.1192 | 52.703 | 57.992 | +0.57% | -0.62% | 0.78x | 2.0 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0460053 | 50.876 | 57.710 | +0.83% | -0.75% | 0.69x | 0.9 | 2026-12-18T02:11:46.812589+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 65.674 | 0.093866 | +0.94% | 1.67x |
| 2 | ADA/USD | 65.177 | 0.129169 | -0.94% | 4.64x |
| 3 | SUI/USD | 64.153 | 0.566 | -0.67% | 0.87x |
| 4 | ENA/USD | 62.297 | 0.1181 | -0.42% | 0.54x |
| 5 | WLD/USD | 60.151 | 0.2287 | +0.53% | 2.23x |
| 6 | NIGHT/USD | 58.276 | 0.03563 | -0.84% | 2.09x |
| 7 | XLM/USD | 57.992 | 0.1192 | -0.62% | 0.78x |
| 8 | XDG/USD | 57.710 | 0.0460053 | -0.75% | 0.69x |
| 9 | XBT/USD | 57.679 | 44946.7 | -0.76% | 1.37x |
| 10 | HYPE/USD | 57.216 | 62.85 | -0.22% | 1.17x |
| 11 | PEPE/USD | 53.398 | 3.783e-06 | -0.76% | 2.71x |
| 12 | XAUT/USD | 41.303 | 3684.2 | -0.07% | 2.29x |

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

- Persisted scans: 4546; predictions: 44424; observations: 2747553.
- Matured sampled outcomes across 1/6/24/48h: 132323; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50206395484 · **Generation:** 4546 · **Legacy run:** 50206395484
**Main quote time:** 2026-12-18T02:11:55.009938+00:00 · **Legacy report time:** 2026-12-18T02:12:33.469538+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.093866 | 77.01 | +0.94% | 1.67x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD | 0.129169 | 75.48 | -0.94% | 4.64x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | WLD/USD ⭐ | 0.2287 | 75.13 | +0.53% | 2.23x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 4 | NIGHT/USD | 0.03563 | 64.95 | -0.84% | 2.09x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | PEPE/USD | 3.783e-06 | 64.59 | -0.76% | 2.71x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | SUI/USD | 0.566 | 59.52 | -0.67% | 0.87x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 62.85 | 57.83 | -0.22% | 1.17x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 44946.7 | 57.61 | -0.76% | 1.37x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 9 | ENA/USD | 0.1181 | 55.60 | -0.42% | 0.54x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | XAUT/USD | 3684.2 | 53.83 | -0.07% | 2.29x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | XLM/USD | 0.1192 | 52.70 | -0.62% | 0.78x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 12 | XDG/USD | 0.0460053 | 50.88 | -0.75% | 0.69x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.228 | 72.81 | +0.53% | 2.23x | 10749 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.094262 | 71.92 | +0.94% | 1.67x | 23510 | STRONG 86/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** CAP/USD, WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
