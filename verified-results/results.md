# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T05:57:46.460438+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50738156319
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 99fc7cc8231a43525f6c98dc437ea85d2eb16f21 (atomic ledger/results publication)
**Ledger generation:** 4851 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.126 | 61.164 | 45.767 | +0.72% | +0.08% | 2.52x | 7.9 | 2026-12-21T05:57:39.729815+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 2 | UNI/USD | 4.4275 | 58.653 | 39.512 | +0.45% | +0.83% | 6.76x | 5.7 | 2026-12-21T05:57:39.729815+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04519 | 42.402 | 39.675 | +1.37% | +0.53% | 1.01x | 2.2 | 2026-12-21T05:57:39.729815+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.7834 | 34.866 | 32.089 | +0.42% | +1.03% | 0.76x | 8.2 | 2026-12-21T05:57:39.729815+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2473 | 27.884 | 29.752 | +0.65% | +0.73% | 0.45x | 12.1 | 2026-12-21T05:57:39.729815+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | DCR/USD | 7.468 | 26.660 | 27.704 | +0.34% | +0.08% | 0.86x | 10.7 | 2026-12-21T05:57:39.729815+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 45.767 | 0.126 | +0.08% | 2.52x |
| 2 | SKY/USD | 39.675 | 0.04519 | +0.53% | 1.01x |
| 3 | UNI/USD | 39.512 | 4.4275 | +0.83% | 6.76x |
| 4 | PIEVERSE/USD | 32.089 | 3.7834 | +1.03% | 0.76x |
| 5 | TIA/USD | 29.752 | 0.2473 | +0.73% | 0.45x |
| 6 | DCR/USD | 27.704 | 7.468 | +0.08% | 0.86x |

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

- Persisted scans: 4851; predictions: 47610; observations: 2931125.
- Matured sampled outcomes across 1/6/24/48h: 140641; gap abstentions: 46808. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50738156319 · **Generation:** 4851 · **Legacy run:** 50738156319
**Main quote time:** 2026-12-21T05:57:46.460438+00:00 · **Legacy report time:** 2026-12-21T05:58:28.357268+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.126 | 61.16 | +0.08% | 2.52x | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | UNI/USD ⭐ | 4.4275 | 58.65 | +0.83% | 6.76x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | SKY/USD ⭐ | 0.04519 | 42.40 | +0.53% | 1.01x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 4 | PIEVERSE/USD | 3.7834 | 34.87 | +1.03% | 0.76x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 5 | TIA/USD | 0.2473 | 27.88 | +0.73% | 0.45x | WEAK 39/100 | EXTREME 88/100 | Do nothing |
| 6 | DCR/USD | 7.468 | 26.66 | +0.08% | 0.86x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.4275 | 48.42 | +0.83% | 6.76x | 4360 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1258 | 43.85 | +0.08% | 2.52x | 5728 | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04519 | 36.47 | +0.53% | 1.01x | 1918 | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ENA/USD, UNI/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
