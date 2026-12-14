# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T05:02:17.932736+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49215544462
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c5a82763b3d18f576be51b4bc99714b585cc8804 (atomic ledger/results publication)
**Ledger generation:** 4072 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1044 | 76.461 | 57.611 | +3.67% | +0.77% | 11.04x | 9.6 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 58.01 | 74.507 | 61.207 | +1.01% | +0.19% | 2.23x | 1.7 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | MON/USD | 0.00705 | 66.884 | 50.460 | +4.29% | +0.28% | 4.75x | 28.4 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04816 | 62.790 | 44.653 | +2.01% | +0.63% | 6.21x | 4.2 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 5 | UNI/USD | 3.9939 | 61.642 | 46.767 | +0.96% | -0.03% | 6.60x | 4.0 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.535 | 60.012 | 61.495 | +1.15% | +0.50% | 0.60x | 3.2 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03858 | 59.277 | 48.487 | +1.42% | +0.10% | 2.03x | 2.6 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5803 | 56.556 | 40.778 | +0.54% | +0.16% | 3.61x | 1.7 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2461 | 56.259 | 58.991 | +4.59% | +0.41% | 0.52x | 8.1 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02727 | 55.089 | 55.256 | +3.73% | +0.59% | 0.69x | 7.3 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.09598 | 54.626 | 60.987 | +3.26% | +0.12% | 0.31x | 9.4 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1475.79 | 53.307 | 57.118 | +0.45% | +0.25% | 0.49x | 2.1 | 2026-12-14T05:02:09.834444+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 61.495 | 2.535 | +0.50% | 0.60x |
| 2 | SOL/USD | 61.207 | 58.01 | +0.19% | 2.23x |
| 3 | ALGO/USD | 60.987 | 0.09598 | +0.12% | 0.31x |
| 4 | TIA/USD | 58.991 | 0.2461 | +0.41% | 0.52x |
| 5 | ENA/USD | 57.611 | 0.1044 | +0.77% | 11.04x |
| 6 | ETH/USD | 57.118 | 1475.79 | +0.25% | 0.49x |
| 7 | XPL/USD | 55.256 | 0.02727 | +0.59% | 0.69x |
| 8 | MON/USD | 50.460 | 0.00705 | +0.28% | 4.75x |
| 9 | NIGHT/USD | 48.487 | 0.03858 | +0.10% | 2.03x |
| 10 | UNI/USD | 46.767 | 3.9939 | -0.03% | 6.60x |
| 11 | HBAR/USD | 44.653 | 0.04816 | +0.63% | 6.21x |
| 12 | SUI/USD | 40.778 | 0.5803 | +0.16% | 3.61x |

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

- Persisted scans: 4072; predictions: 39062; observations: 2463700.
- Matured sampled outcomes across 1/6/24/48h: 115634; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49215544462 · **Generation:** 4072 · **Legacy run:** 49215544462
**Main quote time:** 2026-12-14T05:02:17.932736+00:00 · **Legacy report time:** 2026-12-14T05:03:07.932765+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1044 | 76.46 | +0.77% | 11.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 58.01 | 74.51 | +0.19% | 2.23x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | MON/USD ⭐ | 0.00705 | 66.88 | +0.28% | 4.75x | STRONG 88/100 | VERY_HIGH 72/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.04816 | 62.79 | +0.63% | 6.21x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 5 | UNI/USD | 3.9939 | 61.64 | -0.03% | 6.60x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 6 | NEAR/USD | 2.535 | 60.01 | +0.50% | 0.60x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.03858 | 59.28 | +0.10% | 2.03x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD | 0.5803 | 56.56 | +0.16% | 3.61x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | TIA/USD | 0.2461 | 56.26 | +0.41% | 0.52x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 10 | XPL/USD | 0.02727 | 55.09 | +0.59% | 0.69x | MODERATE 58/100 | VERY_HIGH 75/100 | Watch |
| 11 | ALGO/USD | 0.09598 | 54.63 | +0.12% | 0.31x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1475.79 | 53.31 | +0.25% | 0.49x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00704 | 81.64 | +0.28% | 4.75x | 2881 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1047 | 77.95 | +0.77% | 11.04x | 1918 | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 57.86 | 63.04 | +0.19% | 2.23x | 25882 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.04813 | 61.59 | +0.63% | 6.21x | 2408 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 5 | KAS/USD | 0.02455 | 60.48 | +0.57% | 4.69x | 3253 | STRONG 80/100 | HIGH 66/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.03851 | 56.95 | +0.10% | 2.03x | 15106 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, SOL/USD, MON/USD, HBAR/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
