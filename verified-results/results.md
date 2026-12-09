# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T03:54:08.159559+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48223795849
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 44b89b21e6cbc83a2d2b676241230b1bc1818858 (atomic ledger/results publication)
**Ledger generation:** 3493 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04234 | 63.013 | 60.930 | +5.14% | +0.71% | 0.85x | 16.5 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | XLM/USD | 0.121709 | 52.677 | 46.766 | +0.36% | +0.40% | 1.39x | 4.4 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1107 | 51.207 | 43.469 | +2.41% | +0.55% | 1.50x | 9.0 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 4 | KAT/USD | 0.00247 | 51.005 | 59.789 | +10.32% | -0.81% | 0.53x | 32.5 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | FIGHT/USD | 0.02492 | 43.846 | 55.382 | +5.28% | -4.43% | 2.06x | 28.1 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | AZTEC/USD | 0.008723 | 42.423 | 37.462 | +2.00% | +0.94% | 1.03x | 14.9 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | PAXG/USD | 3751.91 | 40.301 | 40.260 | +0.61% | +0.22% | 0.89x | 1.2 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 8 | CAP/USD | 0.084068 | 37.953 | 33.647 | +0.82% | +0.92% | 0.97x | 6.0 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | XAUT/USD | 3753.4 | 30.064 | 35.900 | +0.60% | +0.25% | 0.29x | 0.3 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | W/USD | 0.007115 | 24.017 | 28.770 | +1.01% | -0.07% | 0.56x | 18.3 | 2026-12-09T03:54:04.372014+00:00 | Not calibrated | WEAK 12/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 60.930 | 0.04234 | +0.71% | 0.85x |
| 2 | KAT/USD | 59.789 | 0.00247 | -0.81% | 0.53x |
| 3 | FIGHT/USD | 55.382 | 0.02492 | -4.43% | 2.06x |
| 4 | XLM/USD | 46.766 | 0.121709 | +0.40% | 1.39x |
| 5 | PONS/USD | 43.469 | 0.1107 | +0.55% | 1.50x |
| 6 | PAXG/USD | 40.260 | 3751.91 | +0.22% | 0.89x |
| 7 | AZTEC/USD | 37.462 | 0.008723 | +0.94% | 1.03x |
| 8 | XAUT/USD | 35.900 | 3753.4 | +0.25% | 0.29x |
| 9 | CAP/USD | 33.647 | 0.084068 | +0.92% | 0.97x |
| 10 | W/USD | 28.770 | 0.007115 | -0.07% | 0.56x |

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

- Persisted scans: 3493; predictions: 32743; observations: 2117515.
- Matured sampled outcomes across 1/6/24/48h: 92632; gap abstentions: 35377. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48223795849 · **Generation:** 3493 · **Legacy run:** 48223795849
**Main quote time:** 2026-12-09T03:54:08.159559+00:00 · **Legacy report time:** 2026-12-09T03:54:44.271664+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04234 | 63.01 | +0.71% | 0.85x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 2 | XLM/USD ⭐ | 0.121709 | 52.68 | +0.40% | 1.39x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1107 | 51.21 | +0.55% | 1.50x | STRONG 81/100 | HIGH 67/100 | Consider small entry |
| 4 | KAT/USD | 0.00247 | 51.01 | -0.81% | 0.53x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 5 | FIGHT/USD | 0.02492 | 43.85 | -4.43% | 2.06x | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | AZTEC/USD ⭐ | 0.008723 | 42.42 | +0.94% | 1.03x | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |
| 7 | PAXG/USD | 3751.91 | 40.30 | +0.22% | 0.89x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 8 | CAP/USD | 0.084068 | 37.95 | +0.92% | 0.97x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 9 | XAUT/USD | 3753.4 | 30.06 | +0.25% | 0.29x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 10 | W/USD | 0.007115 | 24.02 | -0.07% | 0.56x | WEAK 12/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.121752 | 53.07 | +0.40% | 1.39x | 6976 | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | AZTEC/USD ⭐ | 0.008722 | 49.34 | +0.94% | 1.03x | 2864 | MODERATE 60/100 | EXTREME 86/100 | Do nothing |
| 3 | PONS/USD ⭐ | 0.1106 | 48.58 | +0.55% | 1.50x | 1980 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** XLM/USD, PONS/USD, AZTEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
