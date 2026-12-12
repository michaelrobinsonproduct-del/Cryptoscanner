# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T11:20:24.165005+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48967498259
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8240dd38d0b1448b7701294818141ada4edd6948 (atomic ledger/results publication)
**Ledger generation:** 3894 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1463.54 | 77.875 | 62.088 | +1.02% | +0.16% | 2.64x | 0.1 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 743.92 | 77.015 | 79.796 | +3.76% | +0.12% | 0.66x | 3.1 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.1 | 72.062 | 56.730 | +0.48% | +0.07% | 6.93x | 3.3 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 47741.3 | 71.308 | 67.050 | +1.72% | +0.25% | 1.30x | 0.0 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 57.97 | 66.636 | 62.446 | +1.19% | +0.05% | 1.39x | 1.7 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7805 | 64.040 | 60.732 | +0.83% | +0.01% | 1.32x | 0.1 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.831 | 55.899 | 57.484 | +2.66% | +0.09% | 0.80x | 3.4 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | UNI/USD | 3.8004 | 54.132 | 42.992 | +0.77% | -0.13% | 2.18x | 0.3 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.7886 | 52.099 | 54.214 | +2.68% | -0.00% | 0.79x | 17.5 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5825 | 47.079 | 53.911 | +0.92% | +0.07% | 0.28x | 1.7 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.047664 | 46.202 | 44.662 | +0.81% | -0.07% | 1.19x | 0.2 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.270834 | 45.833 | 47.956 | +1.19% | -0.03% | 0.80x | 2.3 | 2026-12-12T11:20:16.461869+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 79.796 | 743.92 | +0.12% | 0.66x |
| 2 | XBT/USD | 67.050 | 47741.3 | +0.25% | 1.30x |
| 3 | SOL/USD | 62.446 | 57.97 | +0.05% | 1.39x |
| 4 | ETH/USD | 62.088 | 1463.54 | +0.16% | 2.64x |
| 5 | XRP/USD | 60.732 | 0.7805 | +0.01% | 1.32x |
| 6 | AVAX/USD | 57.484 | 5.831 | +0.09% | 0.80x |
| 7 | HYPE/USD | 56.730 | 60.1 | +0.07% | 6.93x |
| 8 | DGAI/USD | 54.214 | 0.7886 | -0.00% | 0.79x |
| 9 | SUI/USD | 53.911 | 0.5825 | +0.07% | 0.28x |
| 10 | TRX/USD | 47.956 | 0.270834 | -0.03% | 0.80x |
| 11 | XDG/USD | 44.662 | 0.047664 | -0.07% | 1.19x |
| 12 | UNI/USD | 42.992 | 3.8004 | -0.13% | 2.18x |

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

- Persisted scans: 3894; predictions: 36965; observations: 2356579.
- Matured sampled outcomes across 1/6/24/48h: 107005; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 808 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48967498259 · **Generation:** 3894 · **Legacy run:** 48967498259
**Main quote time:** 2026-12-12T11:20:24.165005+00:00 · **Legacy report time:** 2026-12-12T11:21:06.062304+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1463.54 | 77.87 | +0.16% | 2.64x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 743.92 | 77.02 | +0.12% | 0.66x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD ⭐ | 60.1 | 72.06 | +0.07% | 6.93x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 47741.3 | 71.31 | +0.25% | 1.30x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 57.97 | 66.64 | +0.05% | 1.39x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD | 0.7805 | 64.04 | +0.01% | 1.32x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | AVAX/USD | 5.831 | 55.90 | +0.09% | 0.80x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | UNI/USD | 3.8004 | 54.13 | -0.13% | 2.18x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | DGAI/USD | 0.7886 | 52.10 | -0.00% | 0.79x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | SUI/USD | 0.5825 | 47.08 | +0.07% | 0.28x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.047664 | 46.20 | -0.07% | 1.19x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | TRX/USD | 0.270834 | 45.83 | -0.03% | 0.80x | WEAK 28/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD | 0.082243 | 85.80 | +2.29% | 3.84x | 3550 | STRONG 83/100 | EXTREME 89/100 | Do nothing |
| 2 | XBT/USD ⭐ | 47730.1 | 74.30 | +0.25% | 1.30x | 146838 | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1463.53 | 71.10 | +0.16% | 2.64x | 33800 | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 57.96 | 64.31 | +0.05% | 1.39x | 33786 | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 60.08 | 58.96 | +0.07% | 6.93x | 10298 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, HYPE/USD, XBT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
