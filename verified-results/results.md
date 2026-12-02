# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T12:24:19.424467+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46879950824
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 858643074606fdc22eb87b614e6c6dbefa279184 (atomic ledger/results publication)
**Ledger generation:** 2727 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00922 | 90.214 | 82.894 | +6.96% | -0.43% | 1.95x | 10.9 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.0201 | 72.139 | 70.947 | +6.41% | +0.81% | 0.72x | 31.2 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | QNT/USD | 149.38 | 67.483 | 64.570 | +4.17% | -0.24% | 1.41x | 6.7 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1681.58 | 66.134 | 63.366 | +1.20% | +0.21% | 1.17x | 0.1 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 60022.3 | 63.673 | 59.523 | +0.65% | +0.15% | 1.34x | 0.0 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRX/USD | 0.293462 | 60.524 | 51.682 | +1.80% | -0.13% | 1.95x | 0.0 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TAO/USD | 182.4402 | 59.205 | 53.665 | +0.45% | +0.20% | 1.45x | 2.8 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XAUT/USD | 3629 | 55.776 | 40.389 | +1.11% | +0.08% | 6.12x | 0.3 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.469e-06 | 55.490 | 39.479 | +0.38% | +0.20% | 4.91x | 11.5 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LINK/USD | 8.98707 | 53.800 | 58.058 | +0.91% | +0.01% | 0.57x | 3.6 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0592465 | 53.528 | 57.912 | +0.96% | +0.27% | 0.43x | 1.7 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6733 | 53.282 | 58.321 | +0.90% | +0.07% | 0.46x | 1.5 | 2026-12-02T12:24:11.344291+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 82.894 | 0.00922 | -0.43% | 1.95x |
| 2 | PIEVERSE/USD | 70.947 | 3.0201 | +0.81% | 0.72x |
| 3 | QNT/USD | 64.570 | 149.38 | -0.24% | 1.41x |
| 4 | ETH/USD | 63.366 | 1681.58 | +0.21% | 1.17x |
| 5 | XBT/USD | 59.523 | 60022.3 | +0.15% | 1.34x |
| 6 | SUI/USD | 58.321 | 0.6733 | +0.07% | 0.46x |
| 7 | LINK/USD | 58.058 | 8.98707 | +0.01% | 0.57x |
| 8 | XDG/USD | 57.912 | 0.0592465 | +0.27% | 0.43x |
| 9 | TAO/USD | 53.665 | 182.4402 | +0.20% | 1.45x |
| 10 | TRX/USD | 51.682 | 0.293462 | -0.13% | 1.95x |
| 11 | XAUT/USD | 40.389 | 3629 | +0.08% | 6.12x |
| 12 | PEPE/USD | 39.479 | 3.469e-06 | +0.20% | 4.91x |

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

- Persisted scans: 2727; predictions: 24790; observations: 1653533.
- Matured sampled outcomes across 1/6/24/48h: 67849; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 309 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46879950824 · **Generation:** 2727 · **Legacy run:** 46879950824
**Main quote time:** 2026-12-02T12:24:19.424467+00:00 · **Legacy report time:** 2026-12-02T12:25:12.971458+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00922 | 90.21 | -0.43% | 1.95x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 2 | PIEVERSE/USD | 3.0201 | 72.14 | +0.81% | 0.72x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 3 | QNT/USD | 149.38 | 67.48 | -0.24% | 1.41x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1681.58 | 66.13 | +0.21% | 1.17x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD ⭐ | 60022.3 | 63.67 | +0.15% | 1.34x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | TRX/USD | 0.293462 | 60.52 | -0.13% | 1.95x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 7 | TAO/USD | 182.4402 | 59.20 | +0.20% | 1.45x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 8 | XAUT/USD | 3629 | 55.78 | +0.08% | 6.12x | STRONG 73/100 | HIGH 60/100 | Watch |
| 9 | PEPE/USD | 3.469e-06 | 55.49 | +0.20% | 4.91x | STRONG 78/100 | HIGH 61/100 | Watch |
| 10 | LINK/USD | 8.98707 | 53.80 | +0.01% | 0.57x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0592465 | 53.53 | +0.27% | 0.43x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.6733 | 53.28 | +0.07% | 0.46x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.917 | 66.68 | +0.41% | 3.11x | 4284 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 60018.6 | 60.54 | +0.09% | 1.15x | 142590 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
