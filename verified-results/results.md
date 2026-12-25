# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T21:56:23.351044+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51853036576
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 100ae30249c4cd41c47f81fdf39f2b6c1ebe4fb2 (atomic ledger/results publication)
**Ledger generation:** 5414 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 408.32 | 105.113 | 92.411 | +6.29% | +0.52% | 2.01x | 13.2 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.0865 | 87.374 | 72.258 | +4.85% | +0.02% | 2.64x | 1.2 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106587 | 79.850 | 80.331 | +11.20% | +0.10% | 0.90x | 5.3 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1583.1 | 78.416 | 65.147 | +1.45% | -0.35% | 22.30x | 0.1 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.70867 | 77.684 | 74.624 | +7.66% | +0.52% | 1.05x | 27.7 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.12976 | 74.525 | 61.520 | +9.43% | -0.40% | 2.58x | 37.1 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | XBT/USD | 49664.9 | 73.996 | 61.849 | +0.98% | -0.57% | 10.69x | 0.0 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81558 | 71.435 | 58.765 | +0.63% | -0.47% | 5.63x | 1.3 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ZEC/USD | 813.6 | 67.331 | 56.199 | +0.67% | -0.77% | 3.47x | 7.0 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.03756 | 65.080 | 61.069 | +3.44% | -0.85% | 1.82x | 2.7 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 11 | AAVE/USD | 95.03 | 55.626 | 42.200 | +0.74% | -0.31% | 41.42x | 2.1 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 2.619 | 49.964 | 43.391 | +1.39% | -0.87% | 2.09x | 3.8 | 2026-12-25T21:56:15.779912+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 92.411 | 408.32 | +0.52% | 2.01x |
| 2 | CAP/USD | 80.331 | 0.106587 | +0.10% | 0.90x |
| 3 | DGAI/USD | 74.624 | 0.70867 | +0.52% | 1.05x |
| 4 | CC/USD | 72.258 | 0.0865 | +0.02% | 2.64x |
| 5 | ETH/USD | 65.147 | 1583.1 | -0.35% | 22.30x |
| 6 | XBT/USD | 61.849 | 49664.9 | -0.57% | 10.69x |
| 7 | USELESS/USD | 61.520 | 0.12976 | -0.40% | 2.58x |
| 8 | NIGHT/USD | 61.069 | 0.03756 | -0.85% | 1.82x |
| 9 | XRP/USD | 58.765 | 0.81558 | -0.47% | 5.63x |
| 10 | ZEC/USD | 56.199 | 813.6 | -0.77% | 3.47x |
| 11 | LIGHTER/USD | 43.391 | 2.619 | -0.87% | 2.09x |
| 12 | AAVE/USD | 42.200 | 95.03 | -0.31% | 41.42x |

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

- Persisted scans: 5414; predictions: 52639; observations: 3269452.
- Matured sampled outcomes across 1/6/24/48h: 157187; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51853036576 · **Generation:** 5414 · **Legacy run:** 51853036576
**Main quote time:** 2026-12-25T21:56:23.351044+00:00 · **Legacy report time:** 2026-12-25T21:56:54.932707+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 408.32 | 105.11 | +0.52% | 2.01x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD | 0.0865 | 87.37 | +0.02% | 2.64x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD | 0.106587 | 79.85 | +0.10% | 0.90x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1583.1 | 78.42 | -0.35% | 22.30x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.70867 | 77.68 | +0.52% | 1.05x | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 6 | USELESS/USD | 0.12976 | 74.52 | -0.40% | 2.58x | MODERATE 52/100 | VERY_HIGH 78/100 | Watch |
| 7 | XBT/USD | 49664.9 | 74.00 | -0.57% | 10.69x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.81558 | 71.44 | -0.47% | 5.63x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | ZEC/USD | 813.6 | 67.33 | -0.77% | 3.47x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 10 | NIGHT/USD | 0.03756 | 65.08 | -0.85% | 1.82x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 11 | AAVE/USD | 95.03 | 55.63 | -0.31% | 41.42x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | LIGHTER/USD | 2.619 | 49.96 | -0.87% | 2.09x | MODERATE 55/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 408.73 | 90.60 | +0.52% | 2.01x | 12613 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.70872 | 79.82 | +0.52% | 1.05x | 41000 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XMR/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
