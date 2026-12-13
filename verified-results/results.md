# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T15:45:35.736795+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49129055789
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 74d4d175d35e9b80f3ef0d1eff7a2f73b5eb32fe (atomic ledger/results publication)
**Ledger generation:** 4018 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5252 | 85.802 | 67.935 | +2.10% | +0.57% | 2.97x | 3.6 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.48 | 84.514 | 79.229 | +3.69% | +0.33% | 1.37x | 3.3 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 3 | KAS/USD | 0.02443 | 82.511 | 72.215 | +9.65% | -0.16% | 2.11x | 20.5 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ZEC/USD | 728.95 | 74.801 | 67.608 | +2.10% | +0.38% | 1.53x | 4.1 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | UNI/USD | 3.9754 | 71.172 | 71.837 | +4.99% | +0.56% | 0.66x | 6.0 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETC/USD | 5.026 | 69.950 | 76.640 | +8.09% | -0.12% | 0.39x | 6.0 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | SOL/USD | 57.63 | 68.823 | 60.753 | +0.95% | +0.37% | 1.62x | 1.7 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78255 | 67.920 | 59.325 | +0.69% | +0.19% | 1.76x | 1.0 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.117 | 64.759 | 67.861 | +6.33% | +0.33% | 0.52x | 18.9 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | ETH/USD | 1482.97 | 62.841 | 67.194 | +1.75% | +0.24% | 0.44x | 0.1 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.85763 | 62.538 | 64.964 | +3.83% | -0.53% | 1.02x | 13.1 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5532 | 59.570 | 50.499 | +2.81% | -0.13% | 1.97x | 1.8 | 2026-12-13T15:45:28.000916+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 79.229 | 61.48 | +0.33% | 1.37x |
| 2 | ETC/USD | 76.640 | 5.026 | -0.12% | 0.39x |
| 3 | KAS/USD | 72.215 | 0.02443 | -0.16% | 2.11x |
| 4 | UNI/USD | 71.837 | 3.9754 | +0.56% | 0.66x |
| 5 | NEAR/USD | 67.935 | 2.5252 | +0.57% | 2.97x |
| 6 | LIGHTER/USD | 67.861 | 2.117 | +0.33% | 0.52x |
| 7 | ZEC/USD | 67.608 | 728.95 | +0.38% | 1.53x |
| 8 | ETH/USD | 67.194 | 1482.97 | +0.24% | 0.44x |
| 9 | DGAI/USD | 64.964 | 0.85763 | -0.53% | 1.02x |
| 10 | SOL/USD | 60.753 | 57.63 | +0.37% | 1.62x |
| 11 | XRP/USD | 59.325 | 0.78255 | +0.19% | 1.76x |
| 12 | DOT/USD | 50.499 | 0.5532 | -0.13% | 1.97x |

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

- Persisted scans: 4018; predictions: 38444; observations: 2431192.
- Matured sampled outcomes across 1/6/24/48h: 112915; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 957 (sampled only; not a success-rate estimate).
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

**Writer:** 49129055789 · **Generation:** 4018 · **Legacy run:** 49129055789
**Main quote time:** 2026-12-13T15:45:35.736795+00:00 · **Legacy report time:** 2026-12-13T15:46:12.398441+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5252 | 85.80 | +0.57% | 2.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 61.48 | 84.51 | +0.33% | 1.37x | STRONG 97/100 | HIGH 55/100 | Watch |
| 3 | KAS/USD | 0.02443 | 82.51 | -0.16% | 2.11x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 4 | ZEC/USD ⭐ | 728.95 | 74.80 | +0.38% | 1.53x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | UNI/USD | 3.9754 | 71.17 | +0.56% | 0.66x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETC/USD | 5.026 | 69.95 | -0.12% | 0.39x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 7 | SOL/USD | 57.63 | 68.82 | +0.37% | 1.62x | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.78255 | 67.92 | +0.19% | 1.76x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 9 | LIGHTER/USD | 2.117 | 64.76 | +0.33% | 0.52x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 10 | ETH/USD | 1482.97 | 62.84 | +0.24% | 0.44x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | DGAI/USD | 0.85763 | 62.54 | -0.53% | 1.02x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 12 | DOT/USD | 0.5532 | 59.57 | -0.13% | 1.97x | MODERATE 50/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.47 | 95.31 | +0.33% | 1.37x | 7582 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5276 | 79.27 | +0.57% | 2.97x | 10280 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 728.28 | 72.13 | +0.38% | 1.53x | 10794 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, HYPE/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
