# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T07:16:48.505687+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47621871281
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** acd101c46cc3eb8135829df861bf50ecd04bae7e (atomic ledger/results publication)
**Ledger generation:** 3212 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.2e-06 | 113.926 | 94.004 | +6.45% | +0.98% | 6.45x | 6.3 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DRV/USD | 0.34859 | 94.930 | 76.130 | +5.77% | +0.76% | 21.97x | 2.3 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 261.04 | 86.916 | 88.415 | +5.46% | +0.51% | 0.60x | 9.6 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1391.26 | 86.867 | 88.370 | +4.77% | +0.20% | 0.75x | 0.1 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEAQ/USD | 0.02029 | 82.328 | 71.017 | +7.53% | -0.74% | 17.34x | 9.9 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0458917 | 79.079 | 75.865 | +3.15% | +0.41% | 1.12x | 2.4 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 58.63 | 78.558 | 79.041 | +3.68% | +0.27% | 0.81x | 3.4 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5668 | 77.297 | 61.355 | +1.03% | +0.35% | 2.42x | 1.8 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | TAO/USD | 148.2982 | 76.500 | 71.601 | +2.89% | +0.51% | 1.23x | 7.3 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BCH/USD | 165.96 | 75.400 | 76.866 | +5.13% | +0.06% | 0.82x | 8.4 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 43664.7 | 72.983 | 65.350 | +1.48% | +0.28% | 1.62x | 0.0 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | UNI/USD | 3.8358 | 72.192 | 69.270 | +2.43% | +0.53% | 1.03x | 5.5 | 2026-12-06T07:16:40.870395+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 94.004 | 3.2e-06 | +0.98% | 6.45x |
| 2 | XMR/USD | 88.415 | 261.04 | +0.51% | 0.60x |
| 3 | ETH/USD | 88.370 | 1391.26 | +0.20% | 0.75x |
| 4 | SOL/USD | 79.041 | 58.63 | +0.27% | 0.81x |
| 5 | BCH/USD | 76.866 | 165.96 | +0.06% | 0.82x |
| 6 | DRV/USD | 76.130 | 0.34859 | +0.76% | 21.97x |
| 7 | XDG/USD | 75.865 | 0.0458917 | +0.41% | 1.12x |
| 8 | TAO/USD | 71.601 | 148.2982 | +0.51% | 1.23x |
| 9 | PEAQ/USD | 71.017 | 0.02029 | -0.74% | 17.34x |
| 10 | UNI/USD | 69.270 | 3.8358 | +0.53% | 1.03x |
| 11 | XBT/USD | 65.350 | 43664.7 | +0.28% | 1.62x |
| 12 | SUI/USD | 61.355 | 0.5668 | +0.35% | 2.42x |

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

- Persisted scans: 3212; predictions: 29505; observations: 1948030.
- Matured sampled outcomes across 1/6/24/48h: 82650; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 496 (sampled only; not a success-rate estimate).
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

**Writer:** 47621871281 · **Generation:** 3212 · **Legacy run:** 47621871281
**Main quote time:** 2026-12-06T07:16:48.505687+00:00 · **Legacy report time:** 2026-12-06T07:17:24.087386+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.2e-06 | 113.93 | +0.98% | 6.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DRV/USD ⭐ | 0.34859 | 94.93 | +0.76% | 21.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD | 261.04 | 86.92 | +0.51% | 0.60x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD | 1391.26 | 86.87 | +0.20% | 0.75x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEAQ/USD | 0.02029 | 82.33 | -0.74% | 17.34x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0458917 | 79.08 | +0.41% | 1.12x | STRONG 85/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 58.63 | 78.56 | +0.27% | 0.81x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD | 0.5668 | 77.30 | +0.35% | 2.42x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 9 | TAO/USD ⭐ | 148.2982 | 76.50 | +0.51% | 1.23x | STRONG 83/100 | HIGH 62/100 | Watch |
| 10 | BCH/USD | 165.96 | 75.40 | +0.06% | 0.82x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD ⭐ | 43664.7 | 72.98 | +0.28% | 1.62x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 12 | UNI/USD ⭐ | 3.8358 | 72.19 | +0.53% | 1.03x | STRONG 81/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.34859 | 94.83 | +0.76% | 21.97x | 6541 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.201e-06 | 94.24 | +0.98% | 6.45x | 10420 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0458876 | 80.30 | +0.41% | 1.12x | 25478 | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD ⭐ | 148.2982 | 74.20 | +0.51% | 1.23x | 19307 | STRONG 77/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD ⭐ | 43673.9 | 73.31 | +0.28% | 1.62x | 304532 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD ⭐ | 3.8345 | 72.53 | +0.53% | 1.03x | 20944 | STRONG 81/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PEPE/USD, DRV/USD, XDG/USD, TAO/USD, XBT/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
