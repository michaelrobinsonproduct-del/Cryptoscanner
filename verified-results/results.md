# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T03:29:35.899175+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51500086118
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4eaf32358d60d9e65fbb1f7efa4524c47a27858 (atomic ledger/results publication)
**Ledger generation:** 5229 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 170.4892 | 74.259 | 59.507 | +1.02% | -0.05% | 12.52x | 5.3 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.77627 | 67.172 | 56.615 | +0.26% | +0.17% | 1.97x | 0.4 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1529.02 | 56.927 | 57.020 | +0.29% | -0.07% | 1.03x | 0.1 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XTEN/USD | 0.1735 | 53.586 | 41.704 | +3.21% | +1.23% | 1.58x | 23.1 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03659 | 46.007 | 41.796 | +0.41% | +0.05% | 1.39x | 2.7 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CC/USD | 0.07997 | 45.829 | 39.813 | +1.23% | -0.12% | 1.66x | 8.8 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ONDO/USD | 0.16353 | 43.827 | 41.480 | +1.20% | +0.10% | 1.18x | 11.6 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.11845 | 36.441 | 37.419 | +2.03% | +0.42% | 0.69x | 24.6 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | WEAK 38/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.382 | 27.804 | 36.875 | +0.55% | +0.05% | 0.07x | 4.8 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 10 | KAS/USD | 0.02288 | 16.392 | 25.634 | +0.35% | +0.04% | 0.05x | 17.5 | 2026-12-24T03:29:28.800789+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 59.507 | 170.4892 | -0.05% | 12.52x |
| 2 | ETH/USD | 57.020 | 1529.02 | -0.07% | 1.03x |
| 3 | XRP/USD | 56.615 | 0.77627 | +0.17% | 1.97x |
| 4 | NIGHT/USD | 41.796 | 0.03659 | +0.05% | 1.39x |
| 5 | XTEN/USD | 41.704 | 0.1735 | +1.23% | 1.58x |
| 6 | ONDO/USD | 41.480 | 0.16353 | +0.10% | 1.18x |
| 7 | CC/USD | 39.813 | 0.07997 | -0.12% | 1.66x |
| 8 | USELESS/USD | 37.419 | 0.11845 | +0.42% | 0.69x |
| 9 | UNI/USD | 36.875 | 4.382 | +0.05% | 0.07x |
| 10 | KAS/USD | 25.634 | 0.02288 | +0.04% | 0.05x |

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

- Persisted scans: 5229; predictions: 50498; observations: 3157904.
- Matured sampled outcomes across 1/6/24/48h: 149073; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1078 (sampled only; not a success-rate estimate).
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

**Writer:** 51500086118 · **Generation:** 5229 · **Legacy run:** 51500086118
**Main quote time:** 2026-12-24T03:29:35.899175+00:00 · **Legacy report time:** 2026-12-24T03:30:14.575193+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 170.4892 | 74.26 | -0.05% | 12.52x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD ⭐ | 0.77627 | 67.17 | +0.17% | 1.97x | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1529.02 | 56.93 | -0.07% | 1.03x | WEAK 38/100 | HIGH 68/100 | Watch |
| 4 | XTEN/USD | 0.1735 | 53.59 | +1.23% | 1.58x | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03659 | 46.01 | +0.05% | 1.39x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 6 | CC/USD ⭐ | 0.07997 | 45.83 | -0.12% | 1.66x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 7 | ONDO/USD | 0.16353 | 43.83 | +0.10% | 1.18x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | USELESS/USD ⭐ | 0.11845 | 36.44 | +0.42% | 0.69x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 9 | UNI/USD | 4.382 | 27.80 | +0.05% | 0.07x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 10 | KAS/USD | 0.02288 | 16.39 | +0.04% | 0.05x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.7759 | 58.99 | +0.17% | 2.37x | 20292 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.11804 | 54.69 | +1.33% | 2.32x | 3425 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 3 | AUD/USD | 0.65131 | 50.20 | +0.07% | 3.41x | 4225 | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.07981 | 45.71 | +0.45% | 1.43x | 5456 | STRONG 78/100 | HIGH 60/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03659 | 43.20 | +0.08% | 1.08x | 14392 | MODERATE 57/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XRP/USD, NIGHT/USD, CC/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
