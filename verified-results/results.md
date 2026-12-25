# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T21:25:47.968920+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51849561790
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a219a7ba4dfb98c0a36e9b2576de36d936c0729e (atomic ledger/results publication)
**Ledger generation:** 5412 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 404.3 | 101.575 | 91.575 | +5.24% | +0.32% | 1.84x | 0.2 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.70309 | 86.534 | 84.531 | +6.82% | +0.02% | 1.19x | 7.5 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106596 | 76.913 | 80.803 | +11.21% | -0.01% | 0.61x | 4.2 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03786 | 73.383 | 66.830 | +4.27% | +0.29% | 1.51x | 2.6 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | CC/USD | 0.08628 | 67.487 | 70.303 | +4.58% | +0.15% | 0.64x | 1.2 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4911 | 63.575 | 56.882 | +3.15% | +0.25% | 1.54x | 2.0 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.1283 | 62.959 | 69.659 | +8.20% | +0.56% | 0.05x | 20.3 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1576.26 | 61.292 | 61.190 | +1.02% | +0.13% | 0.95x | 1.8 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 49471 | 53.946 | 59.089 | +0.59% | +0.10% | 0.43x | 0.0 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81326 | 52.379 | 57.313 | +0.35% | +0.12% | 0.45x | 0.2 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 464.81 | 51.292 | 36.496 | +0.30% | -0.04% | 2.66x | 2.2 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TAO/USD | 170.0906 | 46.976 | 44.029 | +0.88% | +0.24% | 1.18x | 7.3 | 2026-12-25T21:25:41.219229+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 91.575 | 404.3 | +0.32% | 1.84x |
| 2 | DGAI/USD | 84.531 | 0.70309 | +0.02% | 1.19x |
| 3 | CAP/USD | 80.803 | 0.106596 | -0.01% | 0.61x |
| 4 | CC/USD | 70.303 | 0.08628 | +0.15% | 0.64x |
| 5 | USELESS/USD | 69.659 | 0.1283 | +0.56% | 0.05x |
| 6 | NIGHT/USD | 66.830 | 0.03786 | +0.29% | 1.51x |
| 7 | ETH/USD | 61.190 | 1576.26 | +0.13% | 0.95x |
| 8 | XBT/USD | 59.089 | 49471 | +0.10% | 0.43x |
| 9 | XRP/USD | 57.313 | 0.81326 | +0.12% | 0.45x |
| 10 | PEARL/USD | 56.882 | 1.4911 | +0.25% | 1.54x |
| 11 | TAO/USD | 44.029 | 170.0906 | +0.24% | 1.18x |
| 12 | BNB/USD | 36.496 | 464.81 | -0.04% | 2.66x |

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

- Persisted scans: 5412; predictions: 52615; observations: 3268246.
- Matured sampled outcomes across 1/6/24/48h: 157077; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51849561790 · **Generation:** 5412 · **Legacy run:** 51849561790
**Main quote time:** 2026-12-25T21:25:47.968920+00:00 · **Legacy report time:** 2026-12-25T21:26:13.695114+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 404.3 | 101.58 | +0.32% | 1.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.70309 | 86.53 | +0.02% | 1.19x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | CAP/USD | 0.106596 | 76.91 | -0.01% | 0.61x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03786 | 73.38 | +0.29% | 1.51x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | CC/USD | 0.08628 | 67.49 | +0.15% | 0.64x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEARL/USD ⭐ | 1.4911 | 63.57 | +0.25% | 1.54x | STRONG 87/100 | HIGH 60/100 | Consider small entry |
| 7 | USELESS/USD | 0.1283 | 62.96 | +0.56% | 0.05x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 8 | ETH/USD | 1576.26 | 61.29 | +0.13% | 0.95x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD | 49471 | 53.95 | +0.10% | 0.43x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.81326 | 52.38 | +0.12% | 0.45x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 464.81 | 51.29 | -0.04% | 2.66x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 12 | TAO/USD | 170.0906 | 46.98 | +0.24% | 1.18x | MODERATE 58/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 404.3 | 92.44 | +0.32% | 1.84x | 12301 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03785 | 82.30 | +0.29% | 1.51x | 15557 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | PEARL/USD ⭐ | 1.4891 | 72.87 | +0.25% | 1.54x | 8955 | STRONG 91/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XMR/USD, NIGHT/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
