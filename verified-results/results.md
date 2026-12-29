# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T03:53:20.062110+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52443933693
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 366c764faeb2e2d22059d2ae47d55a5d0bb24ca6 (atomic ledger/results publication)
**Ledger generation:** 5750 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.2482 | 85.063 | 65.880 | +1.90% | +0.84% | 2.54x | 4.9 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 37.416 | 80.228 | 62.722 | +1.91% | +0.50% | 3.23x | 11.2 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ANTS/USD | 0.496 | 75.868 | 72.738 | +9.35% | +0.61% | 1.01x | 8.1 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ETH/USD | 1581.88 | 74.450 | 58.880 | +0.56% | +0.11% | 4.32x | 0.1 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 825.55 | 73.865 | 60.724 | +1.04% | -0.05% | 2.34x | 3.2 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11185 | 73.725 | 73.513 | +4.92% | -0.13% | 1.09x | 8.9 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LTC/USD | 40.02 | 73.142 | 57.266 | +0.50% | +0.18% | 4.04x | 2.5 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRAC/USD | 0.2334 | 72.785 | 66.794 | +6.38% | +0.43% | 1.38x | 17.1 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | AKE/USD | 0.00039991 | 70.353 | 61.981 | +7.56% | +0.77% | 1.45x | 29.2 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | XBT/USD | 49101 | 70.346 | 56.885 | +0.27% | +0.17% | 2.26x | 0.0 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 178.0262 | 69.746 | 55.054 | +0.46% | -0.06% | 27.24x | 6.3 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 12 | UNI/USD | 4.8107 | 66.927 | 65.178 | +3.75% | +1.10% | 0.62x | 5.8 | 2026-12-29T03:53:11.200674+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 73.513 | 0.11185 | -0.13% | 1.09x |
| 2 | ANTS/USD | 72.738 | 0.496 | +0.61% | 1.01x |
| 3 | TRAC/USD | 66.794 | 0.2334 | +0.43% | 1.38x |
| 4 | NEAR/USD | 65.880 | 2.2482 | +0.84% | 2.54x |
| 5 | UNI/USD | 65.178 | 4.8107 | +1.10% | 0.62x |
| 6 | VVV/USD | 62.722 | 37.416 | +0.50% | 3.23x |
| 7 | AKE/USD | 61.981 | 0.00039991 | +0.77% | 1.45x |
| 8 | ZEC/USD | 60.724 | 825.55 | -0.05% | 2.34x |
| 9 | ETH/USD | 58.880 | 1581.88 | +0.11% | 4.32x |
| 10 | LTC/USD | 57.266 | 40.02 | +0.18% | 4.04x |
| 11 | XBT/USD | 56.885 | 49101 | +0.17% | 2.26x |
| 12 | TAO/USD | 55.054 | 178.0262 | -0.06% | 27.24x |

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

- Persisted scans: 5750; predictions: 55109; observations: 3472370.
- Matured sampled outcomes across 1/6/24/48h: 167987; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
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

**Writer:** 52443933693 · **Generation:** 5750 · **Legacy run:** 52443933693
**Main quote time:** 2026-12-29T03:53:20.062110+00:00 · **Legacy report time:** 2026-12-29T03:53:58.855773+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2482 | 85.06 | +0.84% | 2.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 37.416 | 80.23 | +0.50% | 3.23x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ANTS/USD | 0.496 | 75.87 | +0.61% | 1.01x | STRONG 73/100 | HIGH 67/100 | Watch |
| 4 | ETH/USD ⭐ | 1581.88 | 74.45 | +0.11% | 4.32x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 825.55 | 73.87 | -0.05% | 2.34x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.11185 | 73.72 | -0.13% | 1.09x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 7 | LTC/USD | 40.02 | 73.14 | +0.18% | 4.04x | STRONG 82/100 | HIGH 55/100 | Watch |
| 8 | TRAC/USD ⭐ | 0.2334 | 72.78 | +0.43% | 1.38x | STRONG 86/100 | VERY_HIGH 73/100 | Watch |
| 9 | AKE/USD ⭐ | 0.00039991 | 70.35 | +0.77% | 1.45x | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 10 | XBT/USD ⭐ | 49101 | 70.35 | +0.17% | 2.26x | STRONG 90/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 178.0262 | 69.75 | -0.06% | 27.24x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 12 | UNI/USD | 4.8107 | 66.93 | +1.10% | 0.62x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2494 | 75.30 | +0.84% | 2.54x | 12643 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CRV/USD | 0.13568 | 75.11 | +0.20% | 8.27x | 3080 | STRONG 78/100 | HIGH 66/100 | Watch |
| 3 | AKE/USD ⭐ | 0.00039991 | 75.08 | +0.77% | 1.45x | 4573 | STRONG 83/100 | VERY_HIGH 79/100 | Watch |
| 4 | VVV/USD ⭐ | 37.4 | 68.86 | +0.50% | 3.23x | 14425 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1581.62 | 66.72 | +0.11% | 4.32x | 43818 | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | TRAC/USD ⭐ | 0.2335 | 64.79 | +0.43% | 1.38x | 1625 | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 7 | XBT/USD ⭐ | 49082.4 | 60.30 | +0.17% | 2.26x | 134751 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, VVV/USD, ETH/USD, TRAC/USD, AKE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
