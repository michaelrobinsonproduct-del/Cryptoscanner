# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T14:41:03.004968+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52123595642
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 36f0c8b8fe50c7823fc1b44f124bde4fe6fbaae2 (atomic ledger/results publication)
**Ledger generation:** 5580 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1598.22 | 77.910 | 63.884 | +1.27% | +0.63% | 2.09x | 0.1 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 814.19 | 71.768 | 60.747 | +1.31% | +1.00% | 1.60x | 6.9 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 60.68 | 71.117 | 62.230 | +1.27% | +0.56% | 1.61x | 3.3 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 42.82 | 69.219 | 54.453 | +1.52% | -0.05% | 6.02x | 4.7 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 50019 | 67.465 | 65.226 | +1.46% | +0.63% | 0.91x | 0.0 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03937 | 63.538 | 57.412 | +2.69% | +0.82% | 1.20x | 2.5 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.70775 | 60.920 | 57.897 | +2.71% | +0.60% | 1.00x | 8.1 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.6114 | 56.432 | 58.212 | +5.18% | +0.00% | 0.82x | 21.6 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | SUI/USD | 0.577 | 50.821 | 49.657 | +1.19% | +0.42% | 0.91x | 3.5 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04734 | 50.362 | 42.296 | +1.72% | +0.83% | 1.39x | 4.2 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 11 | UNI/USD | 4.6344 | 49.047 | 54.771 | +1.99% | +0.47% | 0.19x | 6.9 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.90813 | 47.750 | 43.721 | +1.18% | +0.60% | 1.10x | 6.6 | 2026-12-27T14:40:55.690126+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 65.226 | 50019 | +0.63% | 0.91x |
| 2 | ETH/USD | 63.884 | 1598.22 | +0.63% | 2.09x |
| 3 | SOL/USD | 62.230 | 60.68 | +0.56% | 1.61x |
| 4 | ZEC/USD | 60.747 | 814.19 | +1.00% | 1.60x |
| 5 | PIEVERSE/USD | 58.212 | 4.6114 | +0.00% | 0.82x |
| 6 | DGAI/USD | 57.897 | 0.70775 | +0.60% | 1.00x |
| 7 | NIGHT/USD | 57.412 | 0.03937 | +0.82% | 1.20x |
| 8 | UNI/USD | 54.771 | 4.6344 | +0.47% | 0.19x |
| 9 | LTC/USD | 54.453 | 42.82 | -0.05% | 6.02x |
| 10 | SUI/USD | 49.657 | 0.577 | +0.42% | 0.91x |
| 11 | LINK/USD | 43.721 | 7.90813 | +0.60% | 1.10x |
| 12 | HBAR/USD | 42.296 | 0.04734 | +0.83% | 1.39x |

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

- Persisted scans: 5580; predictions: 53832; observations: 3369615.
- Matured sampled outcomes across 1/6/24/48h: 163196; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52123595642 · **Generation:** 5580 · **Legacy run:** 52123595642
**Main quote time:** 2026-12-27T14:41:03.004968+00:00 · **Legacy report time:** 2026-12-27T14:41:27.731705+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1598.22 | 77.91 | +0.63% | 2.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 814.19 | 71.77 | +1.00% | 1.60x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 60.68 | 71.12 | +0.56% | 1.61x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 42.82 | 69.22 | -0.05% | 6.02x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 50019 | 67.47 | +0.63% | 0.91x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.03937 | 63.54 | +0.82% | 1.20x | STRONG 77/100 | HIGH 62/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.70775 | 60.92 | +0.60% | 1.00x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | PIEVERSE/USD | 4.6114 | 56.43 | +0.00% | 0.82x | WEAK 38/100 | VERY_HIGH 79/100 | Watch |
| 9 | SUI/USD | 0.577 | 50.82 | +0.42% | 0.91x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | HBAR/USD | 0.04734 | 50.36 | +0.83% | 1.39x | STRONG 70/100 | HIGH 60/100 | Watch |
| 11 | UNI/USD | 4.6344 | 49.05 | +0.47% | 0.19x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.90813 | 47.75 | +0.60% | 1.10x | MODERATE 59/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03932 | 71.77 | +0.82% | 1.20x | 23932 | STRONG 81/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD ⭐ | 1597.27 | 70.42 | +0.63% | 2.09x | 29957 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 60.63 | 67.04 | +0.56% | 1.61x | 22516 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.70765 | 63.91 | +0.60% | 1.00x | 37626 | STRONG 72/100 | HIGH 68/100 | Watch |
| 5 | ZEC/USD ⭐ | 814.04 | 61.86 | +1.00% | 1.60x | 14586 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, ZEC/USD, SOL/USD, NIGHT/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
