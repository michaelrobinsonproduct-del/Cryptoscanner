# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T12:16:50.169621+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53136405532
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b8cd4469dfd3aef8a50498db58a062322f7fdf90 (atomic ledger/results publication)
**Ledger generation:** 6149 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.08276 | 101.618 | 92.715 | +7.29% | -0.76% | 2.27x | 14.6 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.6878 | 94.956 | 97.023 | +7.63% | +1.10% | 0.24x | 6.0 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LINK/USD | 7.54503 | 81.576 | 65.449 | +1.95% | +0.23% | 4.05x | 6.4 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | MON/USD | 0.00916 | 77.555 | 73.870 | +5.77% | +0.11% | 1.31x | 10.9 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 72 | 77.107 | 73.816 | +2.89% | +0.69% | 0.99x | 2.8 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ADA/USD | 0.128636 | 75.813 | 77.647 | +3.24% | +0.72% | 0.46x | 0.1 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ENA/USD | 0.129 | 72.769 | 75.884 | +5.56% | +0.15% | 0.61x | 15.5 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04301 | 71.692 | 76.889 | +6.01% | +0.12% | 0.42x | 4.7 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XMR/USD | 401.99 | 69.606 | 52.933 | +1.61% | +0.33% | 2.55x | 2.2 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TIA/USD | 0.2654 | 67.919 | 73.323 | +9.44% | +0.23% | 0.35x | 7.5 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ETH/USD | 1613.03 | 66.591 | 61.778 | +0.97% | +0.09% | 1.43x | 0.1 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5593 | 60.488 | 67.109 | +1.86% | +0.23% | 0.22x | 1.8 | 2027-01-01T12:16:44.176527+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.023 | 2.6878 | +1.10% | 0.24x |
| 2 | STRK/USD | 92.715 | 0.08276 | -0.76% | 2.27x |
| 3 | ADA/USD | 77.647 | 0.128636 | +0.72% | 0.46x |
| 4 | NIGHT/USD | 76.889 | 0.04301 | +0.12% | 0.42x |
| 5 | ENA/USD | 75.884 | 0.129 | +0.15% | 0.61x |
| 6 | MON/USD | 73.870 | 0.00916 | +0.11% | 1.31x |
| 7 | HYPE/USD | 73.816 | 72 | +0.69% | 0.99x |
| 8 | TIA/USD | 73.323 | 0.2654 | +0.23% | 0.35x |
| 9 | SUI/USD | 67.109 | 0.5593 | +0.23% | 0.22x |
| 10 | LINK/USD | 65.449 | 7.54503 | +0.23% | 4.05x |
| 11 | ETH/USD | 61.778 | 1613.03 | +0.09% | 1.43x |
| 12 | XMR/USD | 52.933 | 401.99 | +0.33% | 2.55x |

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

- Persisted scans: 6149; predictions: 59679; observations: 3713735.
- Matured sampled outcomes across 1/6/24/48h: 185342; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53136405532 · **Generation:** 6149 · **Legacy run:** 53136405532
**Main quote time:** 2027-01-01T12:16:50.169621+00:00 · **Legacy report time:** 2027-01-01T12:17:25.945191+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.08276 | 101.62 | -0.76% | 2.27x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | NEAR/USD | 2.6878 | 94.96 | +1.10% | 0.24x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | LINK/USD | 7.54503 | 81.58 | +0.23% | 4.05x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | MON/USD ⭐ | 0.00916 | 77.55 | +0.11% | 1.31x | STRONG 79/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 72 | 77.11 | +0.69% | 0.99x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD | 0.128636 | 75.81 | +0.72% | 0.46x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | ENA/USD | 0.129 | 72.77 | +0.15% | 0.61x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | NIGHT/USD | 0.04301 | 71.69 | +0.12% | 0.42x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | XMR/USD | 401.99 | 69.61 | +0.33% | 2.55x | STRONG 90/100 | HIGH 55/100 | Watch |
| 10 | TIA/USD | 0.2654 | 67.92 | +0.23% | 0.35x | MODERATE 64/100 | VERY_HIGH 75/100 | Watch |
| 11 | ETH/USD | 1613.03 | 66.59 | +0.09% | 1.43x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5593 | 60.49 | +0.23% | 0.22x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD | 0.06822 | 81.05 | +0.60% | 1.15x | 3574 | STRONG 71/100 | HIGH 68/100 | Watch |
| 2 | DOT/USD | 0.5407 | 80.36 | +0.22% | 1.18x | 8565 | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | MON/USD ⭐ | 0.00916 | 76.94 | +0.11% | 1.31x | 5626 | STRONG 73/100 | HIGH 67/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
