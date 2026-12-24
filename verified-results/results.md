# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T13:00:19.081559+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51589274746
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dda7fe0d2e1544a450ca095ffad73008cc605ada (atomic ledger/results publication)
**Ledger generation:** 5274 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.963 | 99.090 | 84.492 | +4.82% | +0.84% | 2.04x | 8.6 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 753.17 | 98.496 | 93.898 | +5.82% | +0.53% | 1.19x | 3.7 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ENA/USD | 0.133 | 96.661 | 82.037 | +5.56% | -0.08% | 5.12x | 15.0 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003001 | 85.702 | 85.847 | +7.49% | -0.10% | 1.04x | 6.7 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 48467.5 | 82.320 | 76.775 | +3.11% | +0.03% | 1.54x | 0.0 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.21 | 80.374 | 65.374 | +1.59% | +0.00% | 3.17x | 1.4 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1568.14 | 71.056 | 74.951 | +2.86% | +0.11% | 0.56x | 0.1 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | STRK/USD | 0.05973 | 70.256 | 77.095 | +8.52% | -0.65% | 0.64x | 15.1 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.487 | 69.959 | 76.165 | +7.80% | -0.72% | 0.74x | 8.0 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | INJ/USD | 5.287 | 68.862 | 72.025 | +5.82% | -0.11% | 0.74x | 7.5 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | SOL/USD | 60.59 | 66.348 | 71.095 | +2.42% | +0.20% | 0.43x | 1.7 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78738 | 59.912 | 66.789 | +1.69% | -0.02% | 0.32x | 0.1 | 2026-12-24T13:00:12.611078+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 93.898 | 753.17 | +0.53% | 1.19x |
| 2 | PUMP/USD | 85.847 | 0.003001 | -0.10% | 1.04x |
| 3 | VVV/USD | 84.492 | 33.963 | +0.84% | 2.04x |
| 4 | ENA/USD | 82.037 | 0.133 | -0.08% | 5.12x |
| 5 | STRK/USD | 77.095 | 0.05973 | -0.65% | 0.64x |
| 6 | XBT/USD | 76.775 | 48467.5 | +0.03% | 1.54x |
| 7 | LIGHTER/USD | 76.165 | 2.487 | -0.72% | 0.74x |
| 8 | ETH/USD | 74.951 | 1568.14 | +0.11% | 0.56x |
| 9 | INJ/USD | 72.025 | 5.287 | -0.11% | 0.74x |
| 10 | SOL/USD | 71.095 | 60.59 | +0.20% | 0.43x |
| 11 | XRP/USD | 66.789 | 0.78738 | -0.02% | 0.32x |
| 12 | HYPE/USD | 65.374 | 69.21 | +0.00% | 3.17x |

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

- Persisted scans: 5274; predictions: 51030; observations: 3185035.
- Matured sampled outcomes across 1/6/24/48h: 150892; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1110 (sampled only; not a success-rate estimate).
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

**Writer:** 51589274746 · **Generation:** 5274 · **Legacy run:** 51589274746
**Main quote time:** 2026-12-24T13:00:19.081559+00:00 · **Legacy report time:** 2026-12-24T13:01:08.627453+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.963 | 99.09 | +0.84% | 2.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 753.17 | 98.50 | +0.53% | 1.19x | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD | 0.133 | 96.66 | -0.08% | 5.12x | STRONG 73/100 | HIGH 67/100 | Watch |
| 4 | PUMP/USD | 0.003001 | 85.70 | -0.10% | 1.04x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 48467.5 | 82.32 | +0.03% | 1.54x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 69.21 | 80.37 | +0.00% | 3.17x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1568.14 | 71.06 | +0.11% | 0.56x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | STRK/USD | 0.05973 | 70.26 | -0.65% | 0.64x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 9 | LIGHTER/USD | 2.487 | 69.96 | -0.72% | 0.74x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 10 | INJ/USD | 5.287 | 68.86 | -0.11% | 0.74x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 11 | SOL/USD | 60.59 | 66.35 | +0.20% | 0.43x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.78738 | 59.91 | -0.02% | 0.32x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 755.25 | 91.77 | +0.53% | 1.19x | 39429 | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD ⭐ | 34.001 | 91.68 | +0.84% | 2.04x | 10536 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
