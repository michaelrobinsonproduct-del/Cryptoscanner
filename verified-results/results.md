# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T11:53:47.624068+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46875010622
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 27663169f9a862a96d3675c13c46be010e88f3eb (atomic ledger/results publication)
**Ledger generation:** 2724 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00933 | 80.451 | 82.678 | +8.24% | -0.21% | 0.88x | 10.7 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.0395 | 76.943 | 71.077 | +7.09% | -1.32% | 2.24x | 31.0 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | TON/USD | 1.002 | 75.281 | 52.643 | +3.30% | +1.53% | 22.70x | 10.0 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | STRONG 93/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 8.98851 | 72.373 | 58.435 | +0.93% | +0.18% | 2.30x | 2.9 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0591887 | 68.171 | 57.635 | +0.87% | +0.29% | 1.91x | 0.9 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | QNT/USD | 150.7 | 68.171 | 68.250 | +5.09% | +0.46% | 0.76x | 12.6 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1681.07 | 67.497 | 63.151 | +1.17% | +0.36% | 1.25x | 0.1 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6733 | 62.576 | 57.557 | +0.90% | +0.52% | 1.24x | 3.0 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TREAD/USD | 1.4488 | 58.203 | 43.644 | +1.90% | +0.92% | 2.00x | 1.4 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 10 | XBT/USD | 59982 | 57.863 | 59.049 | +0.58% | +0.25% | 0.76x | 0.0 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TAO/USD | 182.4292 | 54.325 | 52.815 | +0.44% | +0.58% | 0.86x | 4.8 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XMR/USD | 389.36 | 51.513 | 53.678 | +0.31% | +0.97% | 0.30x | 6.9 | 2026-12-02T11:53:39.209390+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 82.678 | 0.00933 | -0.21% | 0.88x |
| 2 | PIEVERSE/USD | 71.077 | 3.0395 | -1.32% | 2.24x |
| 3 | QNT/USD | 68.250 | 150.7 | +0.46% | 0.76x |
| 4 | ETH/USD | 63.151 | 1681.07 | +0.36% | 1.25x |
| 5 | XBT/USD | 59.049 | 59982 | +0.25% | 0.76x |
| 6 | LINK/USD | 58.435 | 8.98851 | +0.18% | 2.30x |
| 7 | XDG/USD | 57.635 | 0.0591887 | +0.29% | 1.91x |
| 8 | SUI/USD | 57.557 | 0.6733 | +0.52% | 1.24x |
| 9 | XMR/USD | 53.678 | 389.36 | +0.97% | 0.30x |
| 10 | TAO/USD | 52.815 | 182.4292 | +0.58% | 0.86x |
| 11 | TON/USD | 52.643 | 1.002 | +1.53% | 22.70x |
| 12 | TREAD/USD | 43.644 | 1.4488 | +0.92% | 2.00x |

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

- Persisted scans: 2724; predictions: 24754; observations: 1651700.
- Matured sampled outcomes across 1/6/24/48h: 67707; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 306 (sampled only; not a success-rate estimate).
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

**Writer:** 46875010622 · **Generation:** 2724 · **Legacy run:** 46875010622
**Main quote time:** 2026-12-02T11:53:47.624068+00:00 · **Legacy report time:** 2026-12-02T11:54:52.229002+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00933 | 80.45 | -0.21% | 0.88x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 2 | PIEVERSE/USD | 3.0395 | 76.94 | -1.32% | 2.24x | MODERATE 58/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | TON/USD ⭐ | 1.002 | 75.28 | +1.53% | 22.70x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 8.98851 | 72.37 | +0.18% | 2.30x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0591887 | 68.17 | +0.29% | 1.91x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | QNT/USD | 150.7 | 68.17 | +0.46% | 0.76x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD ⭐ | 1681.07 | 67.50 | +0.36% | 1.25x | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD ⭐ | 0.6733 | 62.58 | +0.52% | 1.24x | STRONG 76/100 | HIGH 62/100 | Watch |
| 9 | TREAD/USD | 1.4488 | 58.20 | +0.92% | 2.00x | STRONG 74/100 | HIGH 67/100 | Watch |
| 10 | XBT/USD | 59982 | 57.86 | +0.25% | 0.76x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | TAO/USD | 182.4292 | 54.33 | +0.58% | 0.86x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 12 | XMR/USD | 389.36 | 51.51 | +0.97% | 0.30x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD ⭐ | 0.997 | 70.38 | +1.53% | 22.70x | 2600 | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1681.31 | 68.18 | +0.36% | 1.25x | 45398 | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0591622 | 62.67 | +0.29% | 1.91x | 6559 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.6733 | 61.00 | +0.52% | 1.24x | 5048 | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | LINK/USD ⭐ | 8.98838 | 58.21 | +0.18% | 2.30x | 6264 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TON/USD, LINK/USD, XDG/USD, ETH/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
