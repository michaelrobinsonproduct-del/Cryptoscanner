# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T17:39:18.008900+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48119921515
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5e73ede837bb494eb7e4fd70b617b3180671d3bb (atomic ledger/results publication)
**Ledger generation:** 3433 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.0958 | 91.811 | 76.801 | +8.74% | +1.94% | 1.53x | 20.9 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SYRUP/USD | 0.07254 | 86.797 | 61.948 | +6.21% | +1.97% | 2.64x | 24.8 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.729e-06 | 85.315 | 72.911 | +3.87% | +1.30% | 1.59x | 2.7 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 334.67 | 84.680 | 91.354 | +5.96% | +0.07% | 0.30x | 10.8 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | AAVE/USD | 90.74 | 77.333 | 80.204 | +6.90% | +0.26% | 0.59x | 7.7 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XDC/USD | 0.02541 | 69.763 | 56.135 | +3.38% | -0.27% | 10.41x | 7.9 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004099 | 68.522 | 68.152 | +8.64% | +0.20% | 0.94x | 17.1 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | LTC/USD | 35.41 | 64.201 | 61.181 | +1.08% | +0.23% | 1.19x | 2.8 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79517 | 62.300 | 61.126 | +1.06% | +0.72% | 0.76x | 2.6 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 59.88 | 59.775 | 62.568 | +1.32% | +0.71% | 0.37x | 3.3 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HYPE/USD | 58.48 | 55.369 | 60.916 | +1.21% | +0.15% | 0.37x | 5.1 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.9425 | 53.867 | 55.164 | +0.51% | +0.60% | 0.57x | 6.8 | 2026-12-08T17:39:11.737671+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 91.354 | 334.67 | +0.07% | 0.30x |
| 2 | AAVE/USD | 80.204 | 90.74 | +0.26% | 0.59x |
| 3 | ENA/USD | 76.801 | 0.0958 | +1.94% | 1.53x |
| 4 | PEPE/USD | 72.911 | 3.729e-06 | +1.30% | 1.59x |
| 5 | BILL/USD | 68.152 | 0.004099 | +0.20% | 0.94x |
| 6 | SOL/USD | 62.568 | 59.88 | +0.71% | 0.37x |
| 7 | SYRUP/USD | 61.948 | 0.07254 | +1.97% | 2.64x |
| 8 | LTC/USD | 61.181 | 35.41 | +0.23% | 1.19x |
| 9 | XRP/USD | 61.126 | 0.79517 | +0.72% | 0.76x |
| 10 | HYPE/USD | 60.916 | 58.48 | +0.15% | 0.37x |
| 11 | XDC/USD | 56.135 | 0.02541 | -0.27% | 10.41x |
| 12 | NEAR/USD | 55.164 | 2.9425 | +0.60% | 0.57x |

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

- Persisted scans: 3433; predictions: 32116; observations: 2081971.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34470. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48119921515 · **Generation:** 3433 · **Legacy run:** 48119921515
**Main quote time:** 2026-12-08T17:39:18.008900+00:00 · **Legacy report time:** 2026-12-08T17:39:46.410529+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0958 | 91.81 | +1.94% | 1.53x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 2 | SYRUP/USD | 0.07254 | 86.80 | +1.97% | 2.64x | STRONG 88/100 | VERY_HIGH 79/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.729e-06 | 85.32 | +1.30% | 1.59x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD | 334.67 | 84.68 | +0.07% | 0.30x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 5 | AAVE/USD | 90.74 | 77.33 | +0.26% | 0.59x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 6 | XDC/USD | 0.02541 | 69.76 | -0.27% | 10.41x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 7 | BILL/USD | 0.004099 | 68.52 | +0.20% | 0.94x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 8 | LTC/USD | 35.41 | 64.20 | +0.23% | 1.19x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.79517 | 62.30 | +0.72% | 0.76x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 59.88 | 59.77 | +0.71% | 0.37x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | HYPE/USD | 58.48 | 55.37 | +0.15% | 0.37x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | NEAR/USD | 2.9425 | 53.87 | +0.60% | 0.57x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.737e-06 | 86.55 | +1.30% | 1.59x | 5694 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.0956 | 85.29 | +1.94% | 1.53x | 3612 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | AKE/USD | 0.00058943 | 82.78 | +1.10% | 2.94x | 7107 | STRONG 81/100 | VERY_HIGH 82/100 | Watch |
| 4 | KAS/USD | 0.02732 | 72.75 | +0.59% | 5.10x | 4331 | STRONG 86/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ENA/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
