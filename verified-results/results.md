# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T09:17:13.560110+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49091029007
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9a238795065826afbfc5156b8844f19b72b52446 (atomic ledger/results publication)
**Ledger generation:** 3990 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.558 | 88.011 | 74.044 | +5.79% | -0.21% | 2.92x | 9.3 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1484.37 | 82.327 | 67.866 | +1.84% | +0.06% | 2.42x | 0.1 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 57.87 | 79.305 | 63.700 | +1.37% | +0.12% | 6.86x | 1.7 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | UNI/USD | 3.9723 | 79.170 | 71.196 | +4.91% | -0.20% | 1.90x | 6.0 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 48182.5 | 78.195 | 63.516 | +1.22% | -0.06% | 2.60x | 0.0 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78599 | 77.192 | 62.871 | +1.13% | -0.14% | 13.78x | 0.1 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 40.48 | 73.956 | 63.773 | +1.61% | +0.05% | 1.99x | 4.9 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0487224 | 71.652 | 56.717 | +2.45% | -0.01% | 24.75x | 1.8 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | KAS/USD | 0.02476 | 68.506 | 72.984 | +11.13% | +0.65% | 0.23x | 20.3 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 4.5482 | 65.189 | 65.241 | +6.56% | -1.27% | 1.63x | 25.8 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 60.99 | 64.784 | 73.414 | +2.87% | -0.07% | 0.17x | 3.3 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ICNT/USD | 0.3081 | 62.287 | 69.976 | +8.79% | -0.26% | 0.36x | 19.5 | 2026-12-13T09:17:05.701336+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.044 | 23.558 | -0.21% | 2.92x |
| 2 | HYPE/USD | 73.414 | 60.99 | -0.07% | 0.17x |
| 3 | KAS/USD | 72.984 | 0.02476 | +0.65% | 0.23x |
| 4 | UNI/USD | 71.196 | 3.9723 | -0.20% | 1.90x |
| 5 | ICNT/USD | 69.976 | 0.3081 | -0.26% | 0.36x |
| 6 | ETH/USD | 67.866 | 1484.37 | +0.06% | 2.42x |
| 7 | PIEVERSE/USD | 65.241 | 4.5482 | -1.27% | 1.63x |
| 8 | LTC/USD | 63.773 | 40.48 | +0.05% | 1.99x |
| 9 | SOL/USD | 63.700 | 57.87 | +0.12% | 6.86x |
| 10 | XBT/USD | 63.516 | 48182.5 | -0.06% | 2.60x |
| 11 | XRP/USD | 62.871 | 0.78599 | -0.14% | 13.78x |
| 12 | XDG/USD | 56.717 | 0.0487224 | -0.01% | 24.75x |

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

- Persisted scans: 3990; predictions: 38108; observations: 2414336.
- Matured sampled outcomes across 1/6/24/48h: 111571; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 926 (sampled only; not a success-rate estimate).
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

**Writer:** 49091029007 · **Generation:** 3990 · **Legacy run:** 49091029007
**Main quote time:** 2026-12-13T09:17:13.560110+00:00 · **Legacy report time:** 2026-12-13T09:18:06.325569+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 23.558 | 88.01 | -0.21% | 2.92x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD ⭐ | 1484.37 | 82.33 | +0.06% | 2.42x | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 57.87 | 79.30 | +0.12% | 6.86x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD | 3.9723 | 79.17 | -0.20% | 1.90x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 48182.5 | 78.20 | -0.06% | 2.60x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.78599 | 77.19 | -0.14% | 13.78x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 40.48 | 73.96 | +0.05% | 1.99x | STRONG 72/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD | 0.0487224 | 71.65 | -0.01% | 24.75x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | KAS/USD | 0.02476 | 68.51 | +0.65% | 0.23x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 10 | PIEVERSE/USD | 4.5482 | 65.19 | -1.27% | 1.63x | WEAK 43/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | HYPE/USD | 60.99 | 64.78 | -0.07% | 0.17x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | ICNT/USD | 0.3081 | 62.29 | -0.26% | 0.36x | WEAK 31/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1484.37 | 79.83 | +0.06% | 2.42x | 27414 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
