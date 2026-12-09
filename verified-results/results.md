# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T08:50:48.731833+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48263759025
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2878985fb6c7a26432dc8769bbd99c851cdd43bd (atomic ledger/results publication)
**Ledger generation:** 3523 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1443.21 | 77.774 | 62.233 | +1.04% | +0.11% | 12.27x | 0.1 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 48403.6 | 74.337 | 71.416 | +2.35% | +0.13% | 1.23x | 0.0 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LINK/USD | 7.30095 | 73.026 | 56.361 | +0.48% | +0.33% | 3.21x | 3.9 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PONS/USD | 0.1209 | 71.830 | 72.157 | +11.84% | +0.67% | 0.63x | 8.3 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0488344 | 69.024 | 52.858 | +0.64% | +0.23% | 5.57x | 0.2 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79956 | 66.722 | 64.622 | +1.40% | +0.25% | 1.09x | 0.4 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 60.41 | 66.610 | 62.735 | +1.22% | +0.28% | 1.25x | 1.7 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HYPE/USD | 60.66 | 63.255 | 69.988 | +2.26% | +0.02% | 0.32x | 1.6 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ADA/USD | 0.128822 | 62.514 | 55.913 | +1.02% | +0.36% | 1.48x | 2.9 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | APE/USD | 0.04262 | 60.408 | 65.157 | +5.84% | -1.11% | 1.08x | 16.5 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.23549 | 60.254 | 66.168 | +4.70% | -0.39% | 0.61x | 8.1 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04778 | 57.994 | 39.406 | +0.44% | +0.72% | 6.13x | 4.2 | 2026-12-09T08:50:40.398540+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 72.157 | 0.1209 | +0.67% | 0.63x |
| 2 | XBT/USD | 71.416 | 48403.6 | +0.13% | 1.23x |
| 3 | HYPE/USD | 69.988 | 60.66 | +0.02% | 0.32x |
| 4 | ONDO/USD | 66.168 | 0.23549 | -0.39% | 0.61x |
| 5 | APE/USD | 65.157 | 0.04262 | -1.11% | 1.08x |
| 6 | XRP/USD | 64.622 | 0.79956 | +0.25% | 1.09x |
| 7 | SOL/USD | 62.735 | 60.41 | +0.28% | 1.25x |
| 8 | ETH/USD | 62.233 | 1443.21 | +0.11% | 12.27x |
| 9 | LINK/USD | 56.361 | 7.30095 | +0.33% | 3.21x |
| 10 | ADA/USD | 55.913 | 0.128822 | +0.36% | 1.48x |
| 11 | XDG/USD | 52.858 | 0.0488344 | +0.23% | 5.57x |
| 12 | HBAR/USD | 39.406 | 0.04778 | +0.72% | 6.13x |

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

- Persisted scans: 3523; predictions: 33004; observations: 2135390.
- Matured sampled outcomes across 1/6/24/48h: 93151; gap abstentions: 35737. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48263759025 · **Generation:** 3523 · **Legacy run:** 48263759025
**Main quote time:** 2026-12-09T08:50:48.731833+00:00 · **Legacy report time:** 2026-12-09T08:51:19.766117+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1443.21 | 77.77 | +0.11% | 12.27x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 48403.6 | 74.34 | +0.13% | 1.23x | STRONG 72/100 | HIGH 62/100 | Watch |
| 3 | LINK/USD | 7.30095 | 73.03 | +0.33% | 3.21x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | PONS/USD | 0.1209 | 71.83 | +0.67% | 0.63x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 5 | XDG/USD | 0.0488344 | 69.02 | +0.23% | 5.57x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.79956 | 66.72 | +0.25% | 1.09x | STRONG 78/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD ⭐ | 60.41 | 66.61 | +0.28% | 1.25x | STRONG 78/100 | HIGH 62/100 | Watch |
| 8 | HYPE/USD | 60.66 | 63.26 | +0.02% | 0.32x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | ADA/USD | 0.128822 | 62.51 | +0.36% | 1.48x | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | APE/USD | 0.04262 | 60.41 | -1.11% | 1.08x | WEAK 35/100 | VERY_HIGH 83/100 | Watch |
| 11 | ONDO/USD | 0.23549 | 60.25 | -0.39% | 0.61x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | HBAR/USD | 0.04778 | 57.99 | +0.72% | 6.13x | STRONG 84/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48388.7 | 81.03 | +0.13% | 1.23x | 135063 | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | ANTS/USD | 0.338 | 80.50 | +2.17% | 1.31x | 13795 | STRONG 85/100 | HIGH 60/100 | Watch |
| 3 | ETH/USD ⭐ | 1442.22 | 71.81 | +0.11% | 12.27x | 45516 | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.79925 | 67.93 | +0.25% | 1.09x | 27299 | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD ⭐ | 60.42 | 65.40 | +0.28% | 1.25x | 39993 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD, XRP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
