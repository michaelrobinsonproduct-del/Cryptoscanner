# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T20:20:39.055724+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47564231405
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8823ff44de43738baedbc4c9e37cb9efd4f76de8 (atomic ledger/results publication)
**Ledger generation:** 3162 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.91 | 100.875 | 95.596 | +10.60% | +1.24% | 0.91x | 8.8 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PEPE/USD | 2.988e-06 | 93.247 | 96.653 | +7.44% | +0.50% | 0.41x | 6.7 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.04608 | 88.483 | 85.586 | +4.68% | +1.34% | 0.62x | 4.3 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XLM/USD | 0.10817 | 80.122 | 83.260 | +4.27% | +0.40% | 0.48x | 3.2 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7509 | 78.620 | 78.711 | +8.95% | +0.21% | 0.88x | 5.3 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ENA/USD | 0.0883 | 77.815 | 70.851 | +3.88% | +0.46% | 1.47x | 22.7 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 7 | CC/USD | 0.06642 | 77.186 | 66.264 | +2.90% | +1.10% | 1.54x | 9.1 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SUI/USD | 0.5576 | 69.828 | 57.636 | +0.50% | +0.83% | 1.80x | 1.8 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | UNI/USD | 3.7305 | 63.355 | 53.867 | +0.32% | +0.49% | 1.71x | 6.7 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TIA/USD | 0.235 | 43.765 | 39.566 | +0.99% | +0.64% | 1.10x | 4.3 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 11 | SEI/USD | 0.02873 | 36.166 | 32.360 | +0.31% | +1.05% | 0.85x | 10.5 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | BAT/USD | 0.05868 | 34.569 | 33.462 | +0.70% | +0.69% | 0.77x | 8.5 | 2026-12-05T20:20:31.599209+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 96.653 | 2.988e-06 | +0.50% | 0.41x |
| 2 | VVV/USD | 95.596 | 23.91 | +1.24% | 0.91x |
| 3 | HBAR/USD | 85.586 | 0.04608 | +1.34% | 0.62x |
| 4 | XLM/USD | 83.260 | 0.10817 | +0.40% | 0.48x |
| 5 | TRUMP/USD | 78.711 | 0.7509 | +0.21% | 0.88x |
| 6 | ENA/USD | 70.851 | 0.0883 | +0.46% | 1.47x |
| 7 | CC/USD | 66.264 | 0.06642 | +1.10% | 1.54x |
| 8 | SUI/USD | 57.636 | 0.5576 | +0.83% | 1.80x |
| 9 | UNI/USD | 53.867 | 3.7305 | +0.49% | 1.71x |
| 10 | TIA/USD | 39.566 | 0.235 | +0.64% | 1.10x |
| 11 | BAT/USD | 33.462 | 0.05868 | +0.69% | 0.77x |
| 12 | SEI/USD | 32.360 | 0.02873 | +1.05% | 0.85x |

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

- Persisted scans: 3162; predictions: 28907; observations: 1917680.
- Matured sampled outcomes across 1/6/24/48h: 80401; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47564231405 · **Generation:** 3162 · **Legacy run:** 47564231405
**Main quote time:** 2026-12-05T20:20:39.055724+00:00 · **Legacy report time:** 2026-12-05T20:21:08.188886+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 23.91 | 100.88 | +1.24% | 0.91x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | PEPE/USD | 2.988e-06 | 93.25 | +0.50% | 0.41x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | HBAR/USD | 0.04608 | 88.48 | +1.34% | 0.62x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 4 | XLM/USD | 0.10817 | 80.12 | +0.40% | 0.48x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRUMP/USD | 0.7509 | 78.62 | +0.21% | 0.88x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 6 | ENA/USD ⭐ | 0.0883 | 77.81 | +0.46% | 1.47x | STRONG 84/100 | HIGH 67/100 | Watch |
| 7 | CC/USD ⭐ | 0.06642 | 77.19 | +1.10% | 1.54x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD | 0.5576 | 69.83 | +0.83% | 1.80x | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | UNI/USD | 3.7305 | 63.35 | +0.49% | 1.71x | STRONG 77/100 | HIGH 55/100 | Watch |
| 10 | TIA/USD | 0.235 | 43.77 | +0.64% | 1.10x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 11 | SEI/USD | 0.02873 | 36.17 | +1.05% | 0.85x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 12 | BAT/USD | 0.05868 | 34.57 | +0.69% | 0.77x | MODERATE 47/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0883 | 86.83 | +0.46% | 1.47x | 11257 | STRONG 93/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.06642 | 80.48 | +1.10% | 1.54x | 11451 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | TON/USD | 0.787 | 79.23 | +0.90% | 1.03x | 7232 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ENA/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
