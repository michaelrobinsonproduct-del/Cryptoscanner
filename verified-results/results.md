# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T05:27:52.490349+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50734347487
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e3bd8fcacab83f86576b11681f1cb736facc44ea (atomic ledger/results publication)
**Ledger generation:** 4849 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.18878 | 45.220 | 44.004 | +0.39% | +0.13% | 1.06x | 16.4 | 2026-12-21T05:27:45.628146+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 2 | MON/USD | 0.00806 | 40.747 | 23.877 | +0.37% | +0.37% | 3.56x | 24.8 | 2026-12-21T05:27:45.628146+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ENA/USD | 0.126 | 36.234 | 42.150 | +0.72% | +0.08% | 0.37x | 15.9 | 2026-12-21T05:27:45.628146+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.04498 | 31.623 | 31.899 | +0.90% | +0.49% | 0.73x | 11.1 | 2026-12-21T05:27:45.628146+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | DCR/USD | 7.471 | 29.954 | 29.330 | +0.38% | +0.12% | 1.00x | 8.0 | 2026-12-21T05:27:45.628146+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 44.004 | 0.18878 | +0.13% | 1.06x |
| 2 | ENA/USD | 42.150 | 0.126 | +0.08% | 0.37x |
| 3 | SKY/USD | 31.899 | 0.04498 | +0.49% | 0.73x |
| 4 | DCR/USD | 29.330 | 7.471 | +0.12% | 1.00x |
| 5 | MON/USD | 23.877 | 0.00806 | +0.37% | 3.56x |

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

- Persisted scans: 4849; predictions: 47601; observations: 2929917.
- Matured sampled outcomes across 1/6/24/48h: 140632; gap abstentions: 46759. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50734347487 · **Generation:** 4849 · **Legacy run:** 50734347487
**Main quote time:** 2026-12-21T05:27:52.490349+00:00 · **Legacy report time:** 2026-12-21T05:28:36.538703+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.18878 | 45.22 | +0.13% | 1.06x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | MON/USD ⭐ | 0.00806 | 40.75 | +0.37% | 3.56x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 3 | ENA/USD | 0.126 | 36.23 | +0.08% | 0.37x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SKY/USD | 0.04498 | 31.62 | +0.49% | 0.73x | WEAK 41/100 | EXTREME 88/100 | Do nothing |
| 5 | DCR/USD ⭐ | 7.471 | 29.95 | +0.12% | 1.00x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.18878 | 38.97 | +0.13% | 1.06x | 15282 | MODERATE 49/100 | HIGH 68/100 | Watch |
| 2 | MON/USD ⭐ | 0.00806 | 36.21 | +0.37% | 3.56x | 2445 | STRONG 78/100 | HIGH 66/100 | Consider small entry |
| 3 | DCR/USD ⭐ | 7.471 | 23.91 | +0.12% | 1.00x | 2232 | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ONDO/USD, MON/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
