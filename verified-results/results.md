# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T03:27:42.407997+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50216271701
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bce028d53a6b47e0ae5b4c2405638c419c0e768e (atomic ledger/results publication)
**Ledger generation:** 4551 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03557 | 58.673 | 55.522 | +1.63% | +0.37% | 1.13x | 5.6 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 2 | WLD/USD | 0.2274 | 57.154 | 58.282 | +2.76% | +0.66% | 0.56x | 8.8 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2447 | 56.921 | 57.673 | +0.67% | +0.41% | 0.72x | 4.0 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | AUD/USD | 0.64639 | 56.046 | 41.209 | +0.28% | -0.03% | 5.60x | 0.9 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.117 | 55.236 | 59.814 | +1.30% | +0.34% | 0.37x | 8.6 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5624 | 54.610 | 58.741 | +0.79% | +0.48% | 0.35x | 3.6 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ADA/USD | 0.127889 | 54.324 | 57.707 | +0.73% | +0.37% | 0.48x | 4.9 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.52652 | 53.544 | 61.130 | +1.04% | +0.26% | 0.11x | 2.3 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | VVV/USD | 26.45 | 45.949 | 50.989 | +1.40% | +0.40% | 0.30x | 9.8 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5785 | 43.861 | 50.114 | +1.56% | +0.54% | 0.11x | 1.7 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.20706 | 41.003 | 35.903 | +0.59% | +0.05% | 1.49x | 5.3 | 2026-12-18T03:27:33.708625+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 61.130 | 7.52652 | +0.26% | 0.11x |
| 2 | ENA/USD | 59.814 | 0.117 | +0.34% | 0.37x |
| 3 | SUI/USD | 58.741 | 0.5624 | +0.48% | 0.35x |
| 4 | WLD/USD | 58.282 | 0.2274 | +0.66% | 0.56x |
| 5 | ADA/USD | 57.707 | 0.127889 | +0.37% | 0.48x |
| 6 | NEAR/USD | 57.673 | 2.2447 | +0.41% | 0.72x |
| 7 | NIGHT/USD | 55.522 | 0.03557 | +0.37% | 1.13x |
| 8 | VVV/USD | 50.989 | 26.45 | +0.40% | 0.30x |
| 9 | DOT/USD | 50.114 | 0.5785 | +0.54% | 0.11x |
| 10 | AUD/USD | 41.209 | 0.64639 | -0.03% | 5.60x |
| 11 | ONDO/USD | 35.903 | 0.20706 | +0.05% | 1.49x |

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

- Persisted scans: 4551; predictions: 44483; observations: 2750548.
- Matured sampled outcomes across 1/6/24/48h: 132587; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50216271701 · **Generation:** 4551 · **Legacy run:** 50216271701
**Main quote time:** 2026-12-18T03:27:42.407997+00:00 · **Legacy report time:** 2026-12-18T03:28:19.771071+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03557 | 58.67 | +0.37% | 1.13x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | WLD/USD | 0.2274 | 57.15 | +0.66% | 0.56x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD | 2.2447 | 56.92 | +0.41% | 0.72x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | AUD/USD | 0.64639 | 56.05 | -0.03% | 5.60x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD | 0.117 | 55.24 | +0.34% | 0.37x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | SUI/USD | 0.5624 | 54.61 | +0.48% | 0.35x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | ADA/USD | 0.127889 | 54.32 | +0.37% | 0.48x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.52652 | 53.54 | +0.26% | 0.11x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | VVV/USD | 26.45 | 45.95 | +0.40% | 0.30x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5785 | 43.86 | +0.54% | 0.11x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | ONDO/USD | 0.20706 | 41.00 | +0.05% | 1.49x | MODERATE 56/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03559 | 63.40 | +0.37% | 1.13x | 16975 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
