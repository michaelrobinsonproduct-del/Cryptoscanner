# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T05:00:03.686600+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51513031858
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 80a3d2efe1a58dfc1ef3e53773298519739e746e (atomic ledger/results publication)
**Ledger generation:** 5237 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 170.9219 | 77.400 | 61.577 | +1.28% | +0.16% | 4.26x | 4.7 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 47142.5 | 72.782 | 57.043 | +0.29% | +0.15% | 2.95x | 0.0 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 68.51 | 70.567 | 57.444 | +0.56% | +0.12% | 2.25x | 2.9 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 713.63 | 70.229 | 55.187 | +0.27% | +0.61% | 2.20x | 3.4 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XTEN/USD | 0.1759 | 67.927 | 48.916 | +4.64% | +0.80% | 15.62x | 28.5 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | ETH/USD | 1529.9 | 64.010 | 57.424 | +0.35% | +0.11% | 1.60x | 0.1 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78061 | 59.372 | 60.668 | +0.82% | +0.07% | 0.84x | 0.1 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.16357 | 56.161 | 43.076 | +1.23% | +0.16% | 2.23x | 9.2 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.08089 | 55.586 | 51.230 | +2.39% | +0.70% | 1.09x | 2.5 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 10 | UNI/USD | 4.3836 | 52.149 | 37.172 | +0.59% | -0.00% | 4.86x | 4.8 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0499286 | 51.651 | 57.672 | +0.38% | +0.05% | 0.37x | 0.0 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.73406 | 51.272 | 39.217 | +0.30% | -0.08% | 2.25x | 3.5 | 2026-12-24T04:59:58.061679+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 61.577 | 170.9219 | +0.16% | 4.26x |
| 2 | XRP/USD | 60.668 | 0.78061 | +0.07% | 0.84x |
| 3 | XDG/USD | 57.672 | 0.0499286 | +0.05% | 0.37x |
| 4 | HYPE/USD | 57.444 | 68.51 | +0.12% | 2.25x |
| 5 | ETH/USD | 57.424 | 1529.9 | +0.11% | 1.60x |
| 6 | XBT/USD | 57.043 | 47142.5 | +0.15% | 2.95x |
| 7 | ZEC/USD | 55.187 | 713.63 | +0.61% | 2.20x |
| 8 | CC/USD | 51.230 | 0.08089 | +0.70% | 1.09x |
| 9 | XTEN/USD | 48.916 | 0.1759 | +0.80% | 15.62x |
| 10 | ONDO/USD | 43.076 | 0.16357 | +0.16% | 2.23x |
| 11 | LINK/USD | 39.217 | 7.73406 | -0.08% | 2.25x |
| 12 | UNI/USD | 37.172 | 4.3836 | -0.00% | 4.86x |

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

- Persisted scans: 5237; predictions: 50586; observations: 3162724.
- Matured sampled outcomes across 1/6/24/48h: 149360; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1087 (sampled only; not a success-rate estimate).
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

**Writer:** 51513031858 · **Generation:** 5237 · **Legacy run:** 51513031858
**Main quote time:** 2026-12-24T05:00:03.686600+00:00 · **Legacy report time:** 2026-12-24T05:00:45.928166+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 170.9219 | 77.40 | +0.16% | 4.26x | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 47142.5 | 72.78 | +0.15% | 2.95x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 68.51 | 70.57 | +0.12% | 2.25x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD ⭐ | 713.63 | 70.23 | +0.61% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XTEN/USD ⭐ | 0.1759 | 67.93 | +0.80% | 15.62x | STRONG 89/100 | VERY_HIGH 79/100 | Watch |
| 6 | ETH/USD | 1529.9 | 64.01 | +0.11% | 1.60x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD | 0.78061 | 59.37 | +0.07% | 0.84x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 8 | ONDO/USD ⭐ | 0.16357 | 56.16 | +0.16% | 2.23x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | CC/USD ⭐ | 0.08089 | 55.59 | +0.70% | 1.09x | STRONG 73/100 | HIGH 67/100 | Watch |
| 10 | UNI/USD | 4.3836 | 52.15 | -0.00% | 4.86x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 11 | XDG/USD | 0.0499286 | 51.65 | +0.05% | 0.37x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.73406 | 51.27 | -0.08% | 2.25x | MODERATE 56/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1759 | 63.23 | +0.80% | 15.62x | 529 | STRONG 87/100 | VERY_HIGH 79/100 | Watch |
| 2 | ZEC/USD ⭐ | 713.04 | 58.91 | +0.49% | 4.28x | 37424 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.08085 | 53.81 | +0.09% | 1.00x | 5680 | MODERATE 62/100 | HIGH 67/100 | Watch |
| 4 | ONDO/USD ⭐ | 0.16367 | 48.29 | +0.16% | 2.23x | 8320 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, XTEN/USD, ONDO/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
