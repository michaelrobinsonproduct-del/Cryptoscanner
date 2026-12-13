# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T03:51:16.120150+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49063058546
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c1f893ccfe43d8331883799a7b9c85ed8c609c22 (atomic ledger/results publication)
**Ledger generation:** 3967 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TNSR/USD | 0.01729 | 71.149 | 70.659 | +8.27% | -1.25% | 1.67x | 11.5 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 2 | UNI/USD | 3.9126 | 70.075 | 58.684 | +3.33% | -0.72% | 7.74x | 6.9 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.18888 | 64.345 | 50.721 | +0.87% | -0.28% | 18.66x | 1.8 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 60.18 | 62.182 | 63.507 | +1.50% | -0.58% | 1.16x | 1.7 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 48008.4 | 61.840 | 60.955 | +0.85% | -0.17% | 1.17x | 0.0 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.86652 | 59.035 | 59.172 | +4.90% | -0.19% | 1.08x | 40.0 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | WEAK 25/100 | EXTREME 90/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1472.58 | 56.568 | 62.204 | +1.03% | -0.19% | 0.53x | 0.1 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0480873 | 55.011 | 44.587 | +1.11% | -0.33% | 2.21x | 1.1 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 39.99 | 54.647 | 56.385 | +0.38% | +0.25% | 0.70x | 2.5 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 57.62 | 53.759 | 59.763 | +0.93% | -0.31% | 0.56x | 3.5 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.273983 | 52.926 | 37.571 | +0.45% | +0.07% | 4.34x | 1.7 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ZEC/USD | 719.57 | 51.590 | 58.248 | +0.78% | -0.60% | 0.63x | 4.4 | 2026-12-13T03:51:07.582172+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TNSR/USD | 70.659 | 0.01729 | -1.25% | 1.67x |
| 2 | HYPE/USD | 63.507 | 60.18 | -0.58% | 1.16x |
| 3 | ETH/USD | 62.204 | 1472.58 | -0.19% | 0.53x |
| 4 | XBT/USD | 60.955 | 48008.4 | -0.17% | 1.17x |
| 5 | SOL/USD | 59.763 | 57.62 | -0.31% | 0.56x |
| 6 | DGAI/USD | 59.172 | 0.86652 | -0.19% | 1.08x |
| 7 | UNI/USD | 58.684 | 3.9126 | -0.72% | 7.74x |
| 8 | ZEC/USD | 58.248 | 719.57 | -0.60% | 0.63x |
| 9 | LTC/USD | 56.385 | 39.99 | +0.25% | 0.70x |
| 10 | LINK/USD | 50.721 | 7.18888 | -0.28% | 18.66x |
| 11 | XDG/USD | 44.587 | 0.0480873 | -0.33% | 2.21x |
| 12 | TRX/USD | 37.571 | 0.273983 | +0.07% | 4.34x |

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

- Persisted scans: 3967; predictions: 37832; observations: 2400490.
- Matured sampled outcomes across 1/6/24/48h: 110473; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 893 (sampled only; not a success-rate estimate).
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

**Writer:** 49063058546 · **Generation:** 3967 · **Legacy run:** 49063058546
**Main quote time:** 2026-12-13T03:51:16.120150+00:00 · **Legacy report time:** 2026-12-13T03:52:06.262415+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TNSR/USD | 0.01729 | 71.15 | -1.25% | 1.67x | MODERATE 51/100 | VERY_HIGH 83/100 | Do nothing |
| 2 | UNI/USD | 3.9126 | 70.07 | -0.72% | 7.74x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 7.18888 | 64.35 | -0.28% | 18.66x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 60.18 | 62.18 | -0.58% | 1.16x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 48008.4 | 61.84 | -0.17% | 1.17x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | DGAI/USD | 0.86652 | 59.04 | -0.19% | 1.08x | WEAK 25/100 | EXTREME 90/100 | Do nothing |
| 7 | ETH/USD | 1472.58 | 56.57 | -0.19% | 0.53x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XDG/USD | 0.0480873 | 55.01 | -0.33% | 2.21x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 39.99 | 54.65 | +0.25% | 0.70x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 57.62 | 53.76 | -0.31% | 0.56x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.273983 | 52.93 | +0.07% | 4.34x | STRONG 71/100 | HIGH 60/100 | Watch |
| 12 | ZEC/USD | 719.57 | 51.59 | -0.60% | 0.63x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
