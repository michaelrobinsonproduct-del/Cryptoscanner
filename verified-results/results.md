# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T02:21:58.371630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50712875910
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 643c1e125ea37979f2811b204d88cc4913b1bf04 (atomic ledger/results publication)
**Ledger generation:** 4836 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 68.27 | 90.266 | 64.680 | +1.59% | +2.12% | 14.37x | 2.9 | 2026-12-21T02:21:52.567969+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10741 | 70.688 | 56.339 | +1.05% | -0.13% | 2.66x | 12.1 | 2026-12-21T02:21:52.567969+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05436 | 67.007 | 51.584 | +0.97% | +1.26% | 1.91x | 14.8 | 2026-12-21T02:21:52.567969+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MON/USD | 0.00815 | 46.653 | 31.652 | +1.49% | +0.00% | 3.95x | 24.6 | 2026-12-21T02:21:52.567969+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | DCR/USD | 7.484 | 45.297 | 29.226 | +0.55% | +0.21% | 11.52x | 10.7 | 2026-12-21T02:21:52.567969+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | TON/USD | 0.766 | 36.147 | 33.126 | +1.19% | +0.39% | 1.11x | 13.1 | 2026-12-21T02:21:52.567969+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00040074 | 26.889 | 22.457 | +1.20% | +0.39% | 1.25x | 35.6 | 2026-12-21T02:21:52.567969+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07637 | 22.480 | 29.041 | +0.34% | -0.01% | 0.35x | 10.5 | 2026-12-21T02:21:52.567969+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 64.680 | 68.27 | +2.12% | 14.37x |
| 2 | ALGO/USD | 56.339 | 0.10741 | -0.13% | 2.66x |
| 3 | STRK/USD | 51.584 | 0.05436 | +1.26% | 1.91x |
| 4 | TON/USD | 33.126 | 0.766 | +0.39% | 1.11x |
| 5 | MON/USD | 31.652 | 0.00815 | +0.00% | 3.95x |
| 6 | DCR/USD | 29.226 | 7.484 | +0.21% | 11.52x |
| 7 | CC/USD | 29.041 | 0.07637 | -0.01% | 0.35x |
| 8 | AKE/USD | 22.457 | 0.00040074 | +0.39% | 1.25x |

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

- Persisted scans: 4836; predictions: 47533; observations: 2922065.
- Matured sampled outcomes across 1/6/24/48h: 140570; gap abstentions: 46393. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50712875910 · **Generation:** 4836 · **Legacy run:** 50712875910
**Main quote time:** 2026-12-21T02:21:58.371630+00:00 · **Legacy report time:** 2026-12-21T02:22:33.104792+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 68.27 | 90.27 | +2.12% | 14.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.10741 | 70.69 | -0.13% | 2.66x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 3 | STRK/USD ⭐ | 0.05436 | 67.01 | +1.26% | 1.91x | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 4 | MON/USD | 0.00815 | 46.65 | +0.00% | 3.95x | MODERATE 58/100 | VERY_HIGH 72/100 | Watch |
| 5 | DCR/USD ⭐ | 7.484 | 45.30 | +0.21% | 11.52x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 6 | TON/USD | 0.766 | 36.15 | +0.39% | 1.11x | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |
| 7 | AKE/USD ⭐ | 0.00040074 | 26.89 | +0.39% | 1.25x | WEAK 43/100 | VERY_HIGH 72/100 | Watch |
| 8 | CC/USD | 0.07637 | 22.48 | -0.01% | 0.35x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 68.3 | 77.20 | +2.12% | 14.37x | 8886 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05432 | 53.44 | +1.26% | 1.91x | 9473 | STRONG 77/100 | HIGH 61/100 | Consider small entry |
| 3 | SUI/USD | 0.5859 | 51.86 | +0.33% | 1.08x | 5994 | MODERATE 61/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD | 169.6012 | 50.49 | +0.42% | 5.14x | 8179 | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 669.28 | 45.07 | +0.60% | 1.04x | 16112 | MODERATE 58/100 | HIGH 62/100 | Watch |
| 6 | AKE/USD ⭐ | 0.00040074 | 39.70 | +0.39% | 1.25x | 5276 | MODERATE 55/100 | VERY_HIGH 72/100 | Watch |
| 7 | DCR/USD ⭐ | 7.484 | 34.41 | +0.21% | 11.52x | 2247 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** HYPE/USD, STRK/USD, DCR/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
