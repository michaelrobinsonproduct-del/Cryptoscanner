# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T04:17:14.662254+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46574305999
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 02e0221db0d1c9bee1865fcc25d5e51685d3d13e (atomic ledger/results publication)
**Ledger generation:** 2537 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.171 | 105.914 | 95.604 | +7.37% | +0.50% | 1.78x | 8.8 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.2957 | 99.492 | 88.168 | +5.04% | -0.74% | 3.58x | 4.3 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SENT/USD | 0.026542 | 97.644 | 70.984 | +6.23% | +2.51% | 2.41x | 6.8 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | XTEN/USD | 0.142 | 89.855 | 80.261 | +6.85% | +1.14% | 1.39x | 35.4 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002996 | 85.705 | 89.941 | +6.89% | +0.03% | 0.56x | 10.0 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ADA/USD | 0.151475 | 84.521 | 69.550 | +2.92% | -0.01% | 4.66x | 3.3 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0602584 | 80.787 | 66.282 | +1.64% | -0.10% | 4.22x | 0.4 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 73.72 | 80.387 | 66.199 | +1.70% | -0.16% | 5.60x | 1.4 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 9.37233 | 80.118 | 66.678 | +1.87% | -0.31% | 3.24x | 2.9 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 60434.2 | 77.540 | 65.528 | +1.51% | -0.06% | 2.23x | 0.0 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.815e-06 | 76.291 | 84.942 | +5.97% | -0.26% | 0.27x | 2.6 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.95327 | 71.838 | 62.880 | +1.21% | -0.27% | 2.03x | 1.2 | 2026-12-01T04:17:06.315787+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.604 | 26.171 | +0.50% | 1.78x |
| 2 | PUMP/USD | 89.941 | 0.002996 | +0.03% | 0.56x |
| 3 | NEAR/USD | 88.168 | 3.2957 | -0.74% | 3.58x |
| 4 | PEPE/USD | 84.942 | 3.815e-06 | -0.26% | 0.27x |
| 5 | XTEN/USD | 80.261 | 0.142 | +1.14% | 1.39x |
| 6 | SENT/USD | 70.984 | 0.026542 | +2.51% | 2.41x |
| 7 | ADA/USD | 69.550 | 0.151475 | -0.01% | 4.66x |
| 8 | LINK/USD | 66.678 | 9.37233 | -0.31% | 3.24x |
| 9 | XDG/USD | 66.282 | 0.0602584 | -0.10% | 4.22x |
| 10 | SOL/USD | 66.199 | 73.72 | -0.16% | 5.60x |
| 11 | XBT/USD | 65.528 | 60434.2 | -0.06% | 2.23x |
| 12 | XRP/USD | 62.880 | 0.95327 | -0.27% | 2.03x |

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

- Persisted scans: 2537; predictions: 22640; observations: 1537515.
- Matured sampled outcomes across 1/6/24/48h: 59565; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46574305999 · **Generation:** 2537 · **Legacy run:** 46574305999
**Main quote time:** 2026-12-01T04:17:14.662254+00:00 · **Legacy report time:** 2026-12-01T04:18:17.087698+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.171 | 105.91 | +0.50% | 1.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 3.2957 | 99.49 | -0.74% | 3.58x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | SENT/USD ⭐ | 0.026542 | 97.64 | +2.51% | 2.41x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | XTEN/USD | 0.142 | 89.85 | +1.14% | 1.39x | STRONG 75/100 | HIGH 67/100 | Watch |
| 5 | PUMP/USD | 0.002996 | 85.70 | +0.03% | 0.56x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 6 | ADA/USD | 0.151475 | 84.52 | -0.01% | 4.66x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | XDG/USD | 0.0602584 | 80.79 | -0.10% | 4.22x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 73.72 | 80.39 | -0.16% | 5.60x | STRONG 70/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 9.37233 | 80.12 | -0.31% | 3.24x | STRONG 70/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 60434.2 | 77.54 | -0.06% | 2.23x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 11 | PEPE/USD | 3.815e-06 | 76.29 | -0.26% | 0.27x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.95327 | 71.84 | -0.27% | 2.03x | MODERATE 66/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.199 | 89.62 | +0.50% | 1.78x | 10313 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | USELESS/USD | 0.09082 | 86.21 | +1.30% | 4.90x | 2912 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 3 | SENT/USD ⭐ | 0.026548 | 83.63 | +2.51% | 2.41x | 3536 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | SYRUP/USD | 0.07448 | 81.03 | +0.61% | 3.68x | 2980 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 5 | ICNT/USD | 0.3226 | 72.89 | +0.72% | 1.34x | 2300 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** VVV/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
