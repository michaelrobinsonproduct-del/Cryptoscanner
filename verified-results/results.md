# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T02:32:51.888970+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52433456152
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** df4819054b2ce42d70268a2c1c13331cc1b2a9eb (atomic ledger/results publication)
**Ledger generation:** 5742 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003548 | 70.500 | 59.181 | +1.55% | -0.42% | 2.34x | 5.7 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00040315 | 69.506 | 53.961 | +8.43% | +1.31% | 1.90x | 44.7 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | MODERATE 65/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | ZEC/USD | 819.61 | 61.387 | 55.072 | +0.32% | +0.62% | 1.32x | 4.3 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | JTO/USD | 0.17481 | 58.548 | 51.955 | +3.56% | +0.97% | 1.18x | 8.0 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | VVV/USD | 37.21 | 57.818 | 58.769 | +1.35% | -0.29% | 1.05x | 11.3 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.10926 | 56.839 | 56.587 | +2.49% | +0.53% | 0.76x | 7.3 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.04591 | 56.756 | 46.150 | +1.03% | +0.37% | 1.87x | 4.4 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2165 | 55.803 | 53.203 | +0.47% | +0.76% | 0.88x | 6.8 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04121 | 53.721 | 45.779 | +0.91% | +0.51% | 1.54x | 7.3 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.02911 | 49.782 | 33.224 | +0.59% | +0.31% | 186.95x | 3.4 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1261 | 42.800 | 46.631 | +1.37% | +0.72% | 0.26x | 7.9 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.6816 | 42.682 | 45.455 | +0.96% | +0.25% | 0.60x | 3.8 | 2026-12-29T02:32:43.413659+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 59.181 | 0.003548 | -0.42% | 2.34x |
| 2 | VVV/USD | 58.769 | 37.21 | -0.29% | 1.05x |
| 3 | ALGO/USD | 56.587 | 0.10926 | +0.53% | 0.76x |
| 4 | ZEC/USD | 55.072 | 819.61 | +0.62% | 1.32x |
| 5 | AKE/USD | 53.961 | 0.00040315 | +1.31% | 1.90x |
| 6 | NEAR/USD | 53.203 | 2.2165 | +0.76% | 0.88x |
| 7 | JTO/USD | 51.955 | 0.17481 | +0.97% | 1.18x |
| 8 | ENA/USD | 46.631 | 0.1261 | +0.72% | 0.26x |
| 9 | HBAR/USD | 46.150 | 0.04591 | +0.37% | 1.87x |
| 10 | NIGHT/USD | 45.779 | 0.04121 | +0.51% | 1.54x |
| 11 | UNI/USD | 45.455 | 4.6816 | +0.25% | 0.60x |
| 12 | ZAMA/USD | 33.224 | 0.02911 | +0.31% | 186.95x |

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

- Persisted scans: 5742; predictions: 55013; observations: 3467530.
- Matured sampled outcomes across 1/6/24/48h: 167818; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52433456152 · **Generation:** 5742 · **Legacy run:** 52433456152
**Main quote time:** 2026-12-29T02:32:51.888970+00:00 · **Legacy report time:** 2026-12-29T02:33:18.100871+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003548 | 70.50 | -0.42% | 2.34x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | AKE/USD ⭐ | 0.00040315 | 69.51 | +1.31% | 1.90x | STRONG 75/100 | EXTREME 89/100 | Do nothing |
| 3 | ZEC/USD ⭐ | 819.61 | 61.39 | +0.62% | 1.32x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | JTO/USD ⭐ | 0.17481 | 58.55 | +0.97% | 1.18x | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 5 | VVV/USD | 37.21 | 57.82 | -0.29% | 1.05x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | ALGO/USD | 0.10926 | 56.84 | +0.53% | 0.76x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | HBAR/USD ⭐ | 0.04591 | 56.76 | +0.37% | 1.87x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 8 | NEAR/USD | 2.2165 | 55.80 | +0.76% | 0.88x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | NIGHT/USD ⭐ | 0.04121 | 53.72 | +0.51% | 1.54x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 10 | ZAMA/USD | 0.02911 | 49.78 | +0.31% | 186.95x | STRONG 80/100 | HIGH 67/100 | Watch |
| 11 | ENA/USD | 0.1261 | 42.80 | +0.72% | 0.26x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.6816 | 42.68 | +0.25% | 0.60x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00040315 | 78.30 | +1.31% | 1.90x | 3576 | STRONG 79/100 | VERY_HIGH 79/100 | Watch |
| 2 | JTO/USD ⭐ | 0.17481 | 64.70 | +0.97% | 1.18x | 2130 | STRONG 72/100 | VERY_HIGH 80/100 | Watch |
| 3 | HBAR/USD ⭐ | 0.04591 | 56.32 | +0.37% | 1.87x | 5675 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.04126 | 56.04 | +0.51% | 1.54x | 28632 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD | 0.05532 | 49.83 | +0.84% | 1.12x | 7700 | MODERATE 55/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD ⭐ | 819.61 | 48.43 | +0.62% | 1.32x | 22370 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** AKE/USD, ZEC/USD, JTO/USD, HBAR/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
