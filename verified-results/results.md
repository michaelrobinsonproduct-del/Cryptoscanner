# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T05:46:08.033557+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52910074775
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 790effb41fdb04809fa750dba57095a1451831b8 (atomic ledger/results publication)
**Ledger generation:** 6021 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.1027 | 96.514 | 92.159 | +5.52% | -2.13% | 4.66x | 2.9 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | STRONG 78/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | DASH/USD | 36.282 | 96.049 | 93.012 | +6.04% | -0.59% | 1.60x | 8.6 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.8 | 92.430 | 91.969 | +5.49% | -0.14% | 1.12x | 2.9 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 1036.14 | 91.605 | 97.780 | +6.45% | -0.15% | 0.46x | 4.4 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.525 | 84.272 | 77.007 | +4.95% | -1.36% | 2.41x | 7.9 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | STRONG 72/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | AERO/USD | 0.4332 | 80.868 | 73.321 | +6.99% | +0.49% | 1.51x | 11.6 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | ZAMA/USD | 0.04038 | 76.807 | 77.198 | +11.64% | +1.72% | 0.10x | 2.5 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | LTC/USD | 41.3 | 73.604 | 73.660 | +2.84% | -0.19% | 1.09x | 2.4 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 51161.4 | 73.396 | 72.003 | +2.43% | +0.12% | 1.08x | 0.0 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1645.61 | 70.656 | 77.380 | +3.20% | +0.20% | 0.23x | 0.1 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.00366 | 70.041 | 83.298 | +5.11% | -1.05% | 0.20x | 8.2 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0479743 | 68.326 | 67.968 | +2.01% | +0.02% | 1.02x | 0.1 | 2026-12-31T05:46:01.035902+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.780 | 1036.14 | -0.15% | 0.46x |
| 2 | DASH/USD | 93.012 | 36.282 | -0.59% | 1.60x |
| 3 | CC/USD | 92.159 | 0.1027 | -2.13% | 4.66x |
| 4 | HYPE/USD | 91.969 | 69.8 | -0.14% | 1.12x |
| 5 | PUMP/USD | 83.298 | 0.00366 | -1.05% | 0.20x |
| 6 | ETH/USD | 77.380 | 1645.61 | +0.20% | 0.23x |
| 7 | ZAMA/USD | 77.198 | 0.04038 | +1.72% | 0.10x |
| 8 | LIGHTER/USD | 77.007 | 2.525 | -1.36% | 2.41x |
| 9 | LTC/USD | 73.660 | 41.3 | -0.19% | 1.09x |
| 10 | AERO/USD | 73.321 | 0.4332 | +0.49% | 1.51x |
| 11 | XBT/USD | 72.003 | 51161.4 | +0.12% | 1.08x |
| 12 | XDG/USD | 67.968 | 0.0479743 | +0.02% | 1.02x |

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

- Persisted scans: 6021; predictions: 58272; observations: 3636241.
- Matured sampled outcomes across 1/6/24/48h: 178707; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1199 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52910074775 · **Generation:** 6021 · **Legacy run:** 52910074775
**Main quote time:** 2026-12-31T05:46:08.033557+00:00 · **Legacy report time:** 2026-12-31T05:46:54.422026+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.1027 | 96.51 | -2.13% | 4.66x | STRONG 78/100 | HIGH 65/100 | Do nothing |
| 2 | DASH/USD | 36.282 | 96.05 | -0.59% | 1.60x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 69.8 | 92.43 | -0.14% | 1.12x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 1036.14 | 91.61 | -0.15% | 0.46x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | LIGHTER/USD | 2.525 | 84.27 | -1.36% | 2.41x | STRONG 72/100 | HIGH 65/100 | Do nothing |
| 6 | AERO/USD ⭐ | 0.4332 | 80.87 | +0.49% | 1.51x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 7 | ZAMA/USD | 0.04038 | 76.81 | +1.72% | 0.10x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 8 | LTC/USD | 41.3 | 73.60 | -0.19% | 1.09x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD ⭐ | 51161.4 | 73.40 | +0.12% | 1.08x | STRONG 72/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1645.61 | 70.66 | +0.20% | 0.23x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | PUMP/USD | 0.00366 | 70.04 | -1.05% | 0.20x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 12 | XDG/USD | 0.0479743 | 68.33 | +0.02% | 1.02x | MODERATE 59/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.08329 | 92.90 | +1.97% | 1.50x | 21875 | STRONG 86/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 51156.9 | 81.69 | +0.12% | 1.08x | 162355 | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | AERO/USD ⭐ | 0.4332 | 75.97 | +0.49% | 1.51x | 3020 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** AERO/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
