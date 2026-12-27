# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T19:51:48.399574+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52161123371
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3fb862217edf200dc73c4e19edb97d4a69d39d01 (atomic ledger/results publication)
**Ledger generation:** 5601 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04084 | 81.646 | 86.125 | +6.52% | -0.34% | 0.72x | 4.9 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | SOL/USD | 61.11 | 76.825 | 68.084 | +1.99% | -0.05% | 1.90x | 1.6 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 829.5 | 75.865 | 75.112 | +3.22% | +0.07% | 1.04x | 4.8 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1607.48 | 74.299 | 67.992 | +1.86% | -0.04% | 1.65x | 0.1 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SPX/USD | 0.2794 | 71.848 | 65.163 | +6.48% | +0.18% | 1.58x | 21.5 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | XMR/USD | 402.41 | 71.801 | 78.554 | +3.42% | -0.47% | 0.56x | 0.7 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TAO/USD | 186.9793 | 70.637 | 58.798 | +0.69% | -0.63% | 4.08x | 2.0 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 50171.4 | 69.660 | 67.390 | +1.77% | +0.08% | 1.19x | 0.0 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.003359 | 66.665 | 77.553 | +7.35% | -1.00% | 0.41x | 8.9 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | XRP/USD | 0.80666 | 63.345 | 56.209 | +0.32% | -0.08% | 1.75x | 2.1 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | HYPE/USD | 70.47 | 58.660 | 57.532 | +1.41% | +0.13% | 1.05x | 2.8 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5746 | 46.774 | 44.359 | +0.77% | -0.07% | 1.28x | 1.7 | 2026-12-27T19:51:39.722333+00:00 | Not calibrated | WEAK 33/100 | HIGH 61/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 86.125 | 0.04084 | -0.34% | 0.72x |
| 2 | XMR/USD | 78.554 | 402.41 | -0.47% | 0.56x |
| 3 | PUMP/USD | 77.553 | 0.003359 | -1.00% | 0.41x |
| 4 | ZEC/USD | 75.112 | 829.5 | +0.07% | 1.04x |
| 5 | SOL/USD | 68.084 | 61.11 | -0.05% | 1.90x |
| 6 | ETH/USD | 67.992 | 1607.48 | -0.04% | 1.65x |
| 7 | XBT/USD | 67.390 | 50171.4 | +0.08% | 1.19x |
| 8 | SPX/USD | 65.163 | 0.2794 | +0.18% | 1.58x |
| 9 | TAO/USD | 58.798 | 186.9793 | -0.63% | 4.08x |
| 10 | HYPE/USD | 57.532 | 70.47 | +0.13% | 1.05x |
| 11 | XRP/USD | 56.209 | 0.80666 | -0.08% | 1.75x |
| 12 | SUI/USD | 44.359 | 0.5746 | -0.07% | 1.28x |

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

- Persisted scans: 5601; predictions: 54084; observations: 3382299.
- Matured sampled outcomes across 1/6/24/48h: 164086; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52161123371 · **Generation:** 5601 · **Legacy run:** 52161123371
**Main quote time:** 2026-12-27T19:51:48.399574+00:00 · **Legacy report time:** 2026-12-27T19:52:14.240203+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04084 | 81.65 | -0.34% | 0.72x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 2 | SOL/USD | 61.11 | 76.82 | -0.05% | 1.90x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD ⭐ | 829.5 | 75.87 | +0.07% | 1.04x | STRONG 73/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1607.48 | 74.30 | -0.04% | 1.65x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | SPX/USD ⭐ | 0.2794 | 71.85 | +0.18% | 1.58x | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 6 | XMR/USD | 402.41 | 71.80 | -0.47% | 0.56x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | TAO/USD | 186.9793 | 70.64 | -0.63% | 4.08x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD ⭐ | 50171.4 | 69.66 | +0.08% | 1.19x | STRONG 70/100 | HIGH 62/100 | Watch |
| 9 | PUMP/USD | 0.003359 | 66.67 | -1.00% | 0.41x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |
| 10 | XRP/USD | 0.80666 | 63.34 | -0.08% | 1.75x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | HYPE/USD ⭐ | 70.47 | 58.66 | +0.13% | 1.05x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5746 | 46.77 | -0.07% | 1.28x | WEAK 33/100 | HIGH 61/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 829.65 | 80.59 | +0.07% | 1.04x | 17714 | STRONG 75/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 50173.5 | 74.26 | +0.08% | 1.19x | 115464 | STRONG 72/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD ⭐ | 70.46 | 60.10 | +0.13% | 1.05x | 5478 | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | SPX/USD ⭐ | 0.2794 | 55.81 | +0.18% | 1.58x | 528 | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ZEC/USD, SPX/USD, XBT/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
