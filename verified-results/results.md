# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T06:50:35.395132+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48943180701
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b023643ed8c8d86e615ac6869b98274665b3e585 (atomic ledger/results publication)
**Ledger generation:** 3875 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5863 | 81.225 | 65.028 | +1.58% | +0.24% | 3.80x | 1.7 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 745.62 | 78.167 | 81.996 | +4.00% | +0.23% | 0.50x | 2.0 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | AVAX/USD | 5.932 | 74.748 | 69.423 | +4.44% | +0.71% | 1.18x | 3.4 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.77922 | 72.238 | 59.511 | +0.66% | +0.05% | 2.25x | 0.3 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 47512 | 65.280 | 63.630 | +1.23% | -0.05% | 1.19x | 0.0 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ADA/USD | 0.125698 | 62.271 | 47.100 | +0.48% | +0.03% | 5.24x | 5.3 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 147.8825 | 60.668 | 54.567 | +0.79% | -0.10% | 1.66x | 3.7 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1308 | 59.767 | 61.105 | +9.46% | +0.08% | 0.83x | 30.6 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | WEAK 40/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1461.19 | 59.083 | 60.952 | +0.86% | +0.04% | 0.79x | 0.1 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 57.88 | 58.969 | 61.345 | +1.03% | +0.10% | 0.71x | 1.7 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0478629 | 56.835 | 56.173 | +1.23% | +0.10% | 1.01x | 0.2 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LINK/USD | 7.28015 | 55.600 | 58.938 | +0.72% | +0.08% | 0.62x | 2.3 | 2026-12-12T06:50:27.467094+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 81.996 | 745.62 | +0.23% | 0.50x |
| 2 | AVAX/USD | 69.423 | 5.932 | +0.71% | 1.18x |
| 3 | SUI/USD | 65.028 | 0.5863 | +0.24% | 3.80x |
| 4 | XBT/USD | 63.630 | 47512 | -0.05% | 1.19x |
| 5 | SOL/USD | 61.345 | 57.88 | +0.10% | 0.71x |
| 6 | PONS/USD | 61.105 | 0.1308 | +0.08% | 0.83x |
| 7 | ETH/USD | 60.952 | 1461.19 | +0.04% | 0.79x |
| 8 | XRP/USD | 59.511 | 0.77922 | +0.05% | 2.25x |
| 9 | LINK/USD | 58.938 | 7.28015 | +0.08% | 0.62x |
| 10 | XDG/USD | 56.173 | 0.0478629 | +0.10% | 1.01x |
| 11 | TAO/USD | 54.567 | 147.8825 | -0.10% | 1.66x |
| 12 | ADA/USD | 47.100 | 0.125698 | +0.03% | 5.24x |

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

- Persisted scans: 3875; predictions: 36737; observations: 2345160.
- Matured sampled outcomes across 1/6/24/48h: 106132; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 784 (sampled only; not a success-rate estimate).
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

**Writer:** 48943180701 · **Generation:** 3875 · **Legacy run:** 48943180701
**Main quote time:** 2026-12-12T06:50:35.395132+00:00 · **Legacy report time:** 2026-12-12T06:51:19.369370+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5863 | 81.22 | +0.24% | 3.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 745.62 | 78.17 | +0.23% | 0.50x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 3 | AVAX/USD ⭐ | 5.932 | 74.75 | +0.71% | 1.18x | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD ⭐ | 0.77922 | 72.24 | +0.05% | 2.25x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 47512 | 65.28 | -0.05% | 1.19x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | ADA/USD | 0.125698 | 62.27 | +0.03% | 5.24x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD | 147.8825 | 60.67 | -0.10% | 1.66x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 8 | PONS/USD | 0.1308 | 59.77 | +0.08% | 0.83x | WEAK 40/100 | EXTREME 86/100 | Do nothing |
| 9 | ETH/USD | 1461.19 | 59.08 | +0.04% | 0.79x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 57.88 | 58.97 | +0.10% | 0.71x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD ⭐ | 0.0478629 | 56.83 | +0.10% | 1.01x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 12 | LINK/USD | 7.28015 | 55.60 | +0.08% | 0.62x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AVAX/USD ⭐ | 5.942 | 83.80 | +0.71% | 1.18x | 3875 | STRONG 87/100 | HIGH 62/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5867 | 76.97 | +0.24% | 3.80x | 4750 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.77977 | 65.69 | +0.05% | 2.25x | 25129 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0479132 | 63.10 | +0.10% | 1.01x | 5294 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SUI/USD, AVAX/USD, XRP/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
