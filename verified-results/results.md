# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T09:24:13.774374+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47788789740
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0995375adfaf07d367dec33d862d3794af733de6 (atomic ledger/results publication)
**Ledger generation:** 3370 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 316.96 | 117.586 | 96.912 | +6.28% | +1.45% | 2.34x | 4.1 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.82e-06 | 102.051 | 97.381 | +8.86% | -0.24% | 1.58x | 5.2 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1511.51 | 94.543 | 94.505 | +5.65% | +0.41% | 0.80x | 0.1 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.80835 | 90.644 | 90.071 | +5.09% | -0.02% | 1.07x | 1.1 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0505186 | 90.461 | 76.552 | +3.10% | -0.22% | 3.45x | 0.4 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 48488.4 | 86.575 | 86.720 | +4.53% | +0.03% | 0.97x | 0.0 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | STX/USD | 0.223 | 79.156 | 72.835 | +8.62% | +1.69% | 0.79x | 9.0 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 8 | TAO/USD | 159.7032 | 72.447 | 72.827 | +2.92% | +0.19% | 0.87x | 5.3 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | VVV/USD | 24.511 | 72.147 | 76.624 | +4.45% | +0.04% | 0.53x | 6.9 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.0468 | 71.796 | 65.861 | +3.13% | -0.02% | 1.60x | 2.1 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 62.69 | 69.620 | 71.831 | +2.52% | +0.29% | 0.64x | 1.6 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6025 | 68.553 | 72.313 | +2.71% | -0.05% | 0.65x | 3.3 | 2026-12-07T09:24:04.979532+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 97.381 | 3.82e-06 | -0.24% | 1.58x |
| 2 | XMR/USD | 96.912 | 316.96 | +1.45% | 2.34x |
| 3 | ETH/USD | 94.505 | 1511.51 | +0.41% | 0.80x |
| 4 | XRP/USD | 90.071 | 0.80835 | -0.02% | 1.07x |
| 5 | XBT/USD | 86.720 | 48488.4 | +0.03% | 0.97x |
| 6 | VVV/USD | 76.624 | 24.511 | +0.04% | 0.53x |
| 7 | XDG/USD | 76.552 | 0.0505186 | -0.22% | 3.45x |
| 8 | STX/USD | 72.835 | 0.223 | +1.69% | 0.79x |
| 9 | TAO/USD | 72.827 | 159.7032 | +0.19% | 0.87x |
| 10 | SUI/USD | 72.313 | 0.6025 | -0.05% | 0.65x |
| 11 | SOL/USD | 71.831 | 62.69 | +0.29% | 0.64x |
| 12 | NIGHT/USD | 65.861 | 0.0468 | -0.02% | 1.60x |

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

- Persisted scans: 3370; predictions: 31364; observations: 2044024.
- Matured sampled outcomes across 1/6/24/48h: 88877; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47788789740 · **Generation:** 3370 · **Legacy run:** 47788789740
**Main quote time:** 2026-12-07T09:24:13.774374+00:00 · **Legacy report time:** 2026-12-07T09:24:54.549668+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 316.96 | 117.59 | +1.45% | 2.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 3.82e-06 | 102.05 | -0.24% | 1.58x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1511.51 | 94.54 | +0.41% | 0.80x | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD | 0.80835 | 90.64 | -0.02% | 1.07x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 5 | XDG/USD | 0.0505186 | 90.46 | -0.22% | 3.45x | STRONG 75/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 48488.4 | 86.58 | +0.03% | 0.97x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 7 | STX/USD | 0.223 | 79.16 | +1.69% | 0.79x | STRONG 70/100 | HIGH 67/100 | Watch |
| 8 | TAO/USD | 159.7032 | 72.45 | +0.19% | 0.87x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | VVV/USD | 24.511 | 72.15 | +0.04% | 0.53x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | NIGHT/USD | 0.0468 | 71.80 | -0.02% | 1.60x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 62.69 | 69.62 | +0.29% | 0.64x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.6025 | 68.55 | -0.05% | 0.65x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 317.35 | 94.72 | +1.45% | 2.34x | 13302 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | AVAX/USD | 5.834 | 74.33 | +0.14% | 1.50x | 4574 | STRONG 72/100 | HIGH 55/100 | Watch |
| 3 | ATOM/USD | 1.0877 | 72.46 | +0.06% | 1.30x | 3741 | MODERATE 56/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
