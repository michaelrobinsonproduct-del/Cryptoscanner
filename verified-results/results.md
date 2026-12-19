# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T12:03:19.243264+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50484175667
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6ef5280735c1741175201f2faffae6982792b8dc (atomic ledger/results publication)
**Ledger generation:** 4678 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.186e-06 | 93.347 | 91.334 | +5.73% | -0.36% | 1.38x | 2.4 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 60.37 | 90.599 | 86.690 | +4.65% | +0.48% | 1.15x | 1.7 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TAO/USD | 180.6804 | 89.145 | 95.787 | +10.02% | +0.33% | 0.17x | 8.4 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03904 | 88.746 | 92.656 | +8.81% | -0.38% | 0.80x | 5.1 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1562.52 | 84.376 | 77.115 | +3.16% | -0.20% | 1.83x | 0.1 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79916 | 81.818 | 81.399 | +3.78% | +0.06% | 1.01x | 0.1 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 47124.1 | 78.237 | 76.801 | +3.12% | +0.08% | 1.10x | 0.0 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6176 | 76.858 | 85.381 | +4.57% | -0.13% | 0.21x | 3.2 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2575 | 75.150 | 81.839 | +9.76% | -0.12% | 0.39x | 7.8 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0501819 | 74.807 | 81.300 | +4.79% | -0.27% | 0.49x | 1.1 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | LTC/USD | 43.1 | 70.682 | 75.956 | +3.16% | +0.02% | 0.46x | 2.3 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XMR/USD | 367.79 | 70.487 | 73.251 | +2.74% | -0.52% | 0.98x | 1.9 | 2026-12-19T12:03:10.953791+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.787 | 180.6804 | +0.33% | 0.17x |
| 2 | NIGHT/USD | 92.656 | 0.03904 | -0.38% | 0.80x |
| 3 | PEPE/USD | 91.334 | 4.186e-06 | -0.36% | 1.38x |
| 4 | SOL/USD | 86.690 | 60.37 | +0.48% | 1.15x |
| 5 | SUI/USD | 85.381 | 0.6176 | -0.13% | 0.21x |
| 6 | WLD/USD | 81.839 | 0.2575 | -0.12% | 0.39x |
| 7 | XRP/USD | 81.399 | 0.79916 | +0.06% | 1.01x |
| 8 | XDG/USD | 81.300 | 0.0501819 | -0.27% | 0.49x |
| 9 | ETH/USD | 77.115 | 1562.52 | -0.20% | 1.83x |
| 10 | XBT/USD | 76.801 | 47124.1 | +0.08% | 1.10x |
| 11 | LTC/USD | 75.956 | 43.1 | +0.02% | 0.46x |
| 12 | XMR/USD | 73.251 | 367.79 | -0.52% | 0.98x |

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

- Persisted scans: 4678; predictions: 46000; observations: 2826891.
- Matured sampled outcomes across 1/6/24/48h: 135982; gap abstentions: 44167. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50484175667 · **Generation:** 4678 · **Legacy run:** 50484175667
**Main quote time:** 2026-12-19T12:03:19.243264+00:00 · **Legacy report time:** 2026-12-19T12:03:51.383750+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 4.186e-06 | 93.35 | -0.36% | 1.38x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD ⭐ | 60.37 | 90.60 | +0.48% | 1.15x | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD | 180.6804 | 89.14 | +0.33% | 0.17x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.03904 | 88.75 | -0.38% | 0.80x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1562.52 | 84.38 | -0.20% | 1.83x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD ⭐ | 0.79916 | 81.82 | +0.06% | 1.01x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD ⭐ | 47124.1 | 78.24 | +0.08% | 1.10x | STRONG 74/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD | 0.6176 | 76.86 | -0.13% | 0.21x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 9 | WLD/USD | 0.2575 | 75.15 | -0.12% | 0.39x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 10 | XDG/USD | 0.0501819 | 74.81 | -0.27% | 0.49x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | LTC/USD | 43.1 | 70.68 | +0.02% | 0.46x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | XMR/USD | 367.79 | 70.49 | -0.52% | 0.98x | WEAK 40/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.31 | 98.73 | +0.48% | 1.15x | 42117 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79897 | 97.05 | +0.06% | 1.01x | 44396 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | SKY/USD | 0.04783 | 91.73 | +0.62% | 6.21x | 3137 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 47096.7 | 89.28 | +0.08% | 1.10x | 171735 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD, XRP/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
