# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T06:21:02.378631+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48940484409
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 39a36b254ff5b829bbae658f4170139aef91302d (atomic ledger/results publication)
**Ledger generation:** 3873 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 744.07 | 96.285 | 80.279 | +3.78% | +0.20% | 4.28x | 2.4 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 60.19 | 69.045 | 58.617 | +0.64% | +0.20% | 1.94x | 1.7 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1459.7 | 68.614 | 60.232 | +0.75% | +0.11% | 1.78x | 0.1 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.886 | 67.556 | 63.237 | +3.63% | +0.02% | 1.42x | 3.4 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1331 | 66.275 | 61.415 | +11.38% | +2.07% | 0.45x | 30.1 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | SYRUP/USD | 0.07129 | 62.466 | 69.277 | +6.21% | -0.53% | 0.58x | 11.2 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | XBT/USD | 47540.9 | 60.562 | 64.061 | +1.30% | +0.14% | 0.58x | 0.0 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5851 | 59.547 | 62.860 | +1.37% | +0.26% | 0.54x | 3.4 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8209 | 59.298 | 43.130 | +1.31% | +0.23% | 2.63x | 2.9 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 10 | SOL/USD | 57.93 | 58.330 | 61.957 | +1.12% | +0.07% | 0.60x | 1.7 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.269108 | 57.857 | 45.666 | +0.54% | +0.03% | 2.21x | 1.0 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0477726 | 56.273 | 55.185 | +1.04% | +0.10% | 1.06x | 0.1 | 2026-12-12T06:20:53.825751+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.279 | 744.07 | +0.20% | 4.28x |
| 2 | SYRUP/USD | 69.277 | 0.07129 | -0.53% | 0.58x |
| 3 | XBT/USD | 64.061 | 47540.9 | +0.14% | 0.58x |
| 4 | AVAX/USD | 63.237 | 5.886 | +0.02% | 1.42x |
| 5 | SUI/USD | 62.860 | 0.5851 | +0.26% | 0.54x |
| 6 | SOL/USD | 61.957 | 57.93 | +0.07% | 0.60x |
| 7 | PONS/USD | 61.415 | 0.1331 | +2.07% | 0.45x |
| 8 | ETH/USD | 60.232 | 1459.7 | +0.11% | 1.78x |
| 9 | HYPE/USD | 58.617 | 60.19 | +0.20% | 1.94x |
| 10 | XDG/USD | 55.185 | 0.0477726 | +0.10% | 1.06x |
| 11 | TRX/USD | 45.666 | 0.269108 | +0.03% | 2.21x |
| 12 | UNI/USD | 43.130 | 3.8209 | +0.23% | 2.63x |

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

- Persisted scans: 3873; predictions: 36713; observations: 2343958.
- Matured sampled outcomes across 1/6/24/48h: 106028; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 780 (sampled only; not a success-rate estimate).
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

**Writer:** 48940484409 · **Generation:** 3873 · **Legacy run:** 48940484409
**Main quote time:** 2026-12-12T06:21:02.378631+00:00 · **Legacy report time:** 2026-12-12T06:21:52.640088+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 744.07 | 96.29 | +0.20% | 4.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 60.19 | 69.04 | +0.20% | 1.94x | STRONG 70/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1459.7 | 68.61 | +0.11% | 1.78x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | AVAX/USD | 5.886 | 67.56 | +0.02% | 1.42x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 5 | PONS/USD | 0.1331 | 66.28 | +2.07% | 0.45x | MODERATE 53/100 | EXTREME 94/100 | Do nothing |
| 6 | SYRUP/USD | 0.07129 | 62.47 | -0.53% | 0.58x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 7 | XBT/USD | 47540.9 | 60.56 | +0.14% | 0.58x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5851 | 59.55 | +0.26% | 0.54x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 3.8209 | 59.30 | +0.23% | 2.63x | STRONG 85/100 | HIGH 60/100 | Watch |
| 10 | SOL/USD | 57.93 | 58.33 | +0.07% | 0.60x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.269108 | 57.86 | +0.03% | 2.21x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD ⭐ | 0.0477726 | 56.27 | +0.10% | 1.06x | MODERATE 63/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 746.07 | 97.33 | +0.20% | 4.28x | 25902 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD | 4.7667 | 73.73 | +0.07% | 4.54x | 1871 | MODERATE 67/100 | VERY_HIGH 82/100 | Watch |
| 3 | ETH/USD ⭐ | 1460.63 | 65.13 | +0.11% | 1.78x | 37103 | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0477726 | 60.77 | +0.10% | 1.06x | 5359 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, ETH/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
