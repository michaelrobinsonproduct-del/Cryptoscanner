# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T02:25:18.473499+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48918462562
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f6855ee3bc7be83f40d4a1f89f9b3b326de5b01c (atomic ledger/results publication)
**Ledger generation:** 3856 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SYRUP/USD | 0.07039 | 69.566 | 59.722 | +4.87% | +0.50% | 1.73x | 11.3 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | TRX/USD | 0.26859 | 60.387 | 45.390 | +0.35% | -0.00% | 5.89x | 0.8 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 47363.2 | 59.747 | 61.410 | +0.92% | -0.21% | 0.94x | 0.0 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1454.22 | 49.974 | 57.584 | +0.37% | -0.20% | 0.34x | 0.1 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SOL/USD | 57.44 | 49.413 | 55.962 | +0.26% | -0.21% | 0.45x | 1.7 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 719.72 | 48.601 | 56.881 | +0.39% | -0.32% | 0.33x | 1.7 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0474289 | 45.774 | 49.131 | +0.31% | -0.18% | 0.76x | 2.8 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.0978 | 43.451 | 47.338 | +1.56% | +0.00% | 0.61x | 10.2 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04676 | 42.177 | 35.195 | +0.28% | +0.21% | 1.59x | 4.3 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.6363 | 35.231 | 32.163 | +0.57% | +0.31% | 1.15x | 17.8 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.721 | 29.407 | 38.597 | +0.72% | -0.23% | 0.19x | 5.2 | 2026-12-12T02:25:09.063544+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 61.410 | 47363.2 | -0.21% | 0.94x |
| 2 | SYRUP/USD | 59.722 | 0.07039 | +0.50% | 1.73x |
| 3 | ETH/USD | 57.584 | 1454.22 | -0.20% | 0.34x |
| 4 | ZEC/USD | 56.881 | 719.72 | -0.32% | 0.33x |
| 5 | SOL/USD | 55.962 | 57.44 | -0.21% | 0.45x |
| 6 | XDG/USD | 49.131 | 0.0474289 | -0.18% | 0.76x |
| 7 | ENA/USD | 47.338 | 0.0978 | +0.00% | 0.61x |
| 8 | TRX/USD | 45.390 | 0.26859 | -0.00% | 5.89x |
| 9 | AVAX/USD | 38.597 | 5.721 | -0.23% | 0.19x |
| 10 | HBAR/USD | 35.195 | 0.04676 | +0.21% | 1.59x |
| 11 | PEARL/USD | 32.163 | 1.6363 | +0.31% | 1.15x |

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

- Persisted scans: 3856; predictions: 36509; observations: 2333741.
- Matured sampled outcomes across 1/6/24/48h: 105190; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 766 (sampled only; not a success-rate estimate).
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

**Writer:** 48918462562 · **Generation:** 3856 · **Legacy run:** 48918462562
**Main quote time:** 2026-12-12T02:25:18.473499+00:00 · **Legacy report time:** 2026-12-12T02:26:04.758933+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07039 | 69.57 | +0.50% | 1.73x | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 2 | TRX/USD | 0.26859 | 60.39 | -0.00% | 5.89x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 47363.2 | 59.75 | -0.21% | 0.94x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1454.22 | 49.97 | -0.20% | 0.34x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SOL/USD | 57.44 | 49.41 | -0.21% | 0.45x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ZEC/USD | 719.72 | 48.60 | -0.32% | 0.33x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XDG/USD | 0.0474289 | 45.77 | -0.18% | 0.76x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 8 | ENA/USD | 0.0978 | 43.45 | +0.00% | 0.61x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | HBAR/USD | 0.04676 | 42.18 | +0.21% | 1.59x | MODERATE 66/100 | HIGH 60/100 | Watch |
| 10 | PEARL/USD | 1.6363 | 35.23 | +0.31% | 1.15x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | AVAX/USD | 5.721 | 29.41 | -0.23% | 0.19x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07053 | 71.17 | +0.50% | 1.73x | 2155 | STRONG 86/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
