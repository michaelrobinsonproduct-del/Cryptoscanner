# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T06:41:25.571412+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52916788302
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d638e23144502d95020ed650ed81eeab554a33d4 (atomic ledger/results publication)
**Ledger generation:** 6025 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1051.68 | 109.454 | 96.766 | +8.04% | +1.45% | 1.54x | 6.5 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1647.54 | 93.118 | 78.228 | +3.32% | -0.02% | 3.01x | 0.1 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04437 | 93.006 | 73.922 | +3.19% | +0.82% | 3.23x | 6.8 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 70 | 91.476 | 94.090 | +5.79% | -0.37% | 0.92x | 2.9 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.10402 | 89.230 | 98.077 | +6.87% | -0.38% | 0.31x | 3.8 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DASH/USD | 36.581 | 87.037 | 95.765 | +6.92% | -0.48% | 0.37x | 8.5 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XBT/USD | 51140.8 | 85.035 | 71.714 | +2.39% | -0.04% | 2.35x | 0.0 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 41.57 | 79.009 | 78.374 | +3.51% | +0.10% | 1.02x | 2.4 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.6293 | 77.923 | 73.984 | +3.15% | +0.52% | 1.14x | 6.1 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0482075 | 63.959 | 70.759 | +2.50% | +0.00% | 0.32x | 1.1 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 398.84 | 49.351 | 50.380 | +0.60% | +0.52% | 0.64x | 6.3 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AUD/USD | 0.64936 | 47.990 | 39.584 | +0.34% | +0.03% | 1.82x | 0.5 | 2026-12-31T06:41:17.454469+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.077 | 0.10402 | -0.38% | 0.31x |
| 2 | ZEC/USD | 96.766 | 1051.68 | +1.45% | 1.54x |
| 3 | DASH/USD | 95.765 | 36.581 | -0.48% | 0.37x |
| 4 | HYPE/USD | 94.090 | 70 | -0.37% | 0.92x |
| 5 | LTC/USD | 78.374 | 41.57 | +0.10% | 1.02x |
| 6 | ETH/USD | 78.228 | 1647.54 | -0.02% | 3.01x |
| 7 | NEAR/USD | 73.984 | 2.6293 | +0.52% | 1.14x |
| 8 | NIGHT/USD | 73.922 | 0.04437 | +0.82% | 3.23x |
| 9 | XBT/USD | 71.714 | 51140.8 | -0.04% | 2.35x |
| 10 | XDG/USD | 70.759 | 0.0482075 | +0.00% | 0.32x |
| 11 | XMR/USD | 50.380 | 398.84 | +0.52% | 0.64x |
| 12 | AUD/USD | 39.584 | 0.64936 | +0.03% | 1.82x |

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

- Persisted scans: 6025; predictions: 58320; observations: 3638665.
- Matured sampled outcomes across 1/6/24/48h: 178911; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1205 (sampled only; not a success-rate estimate).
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

**Writer:** 52916788302 · **Generation:** 6025 · **Legacy run:** 52916788302
**Main quote time:** 2026-12-31T06:41:25.571412+00:00 · **Legacy report time:** 2026-12-31T06:42:03.550091+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1051.68 | 109.45 | +1.45% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1647.54 | 93.12 | -0.02% | 3.01x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04437 | 93.01 | +0.82% | 3.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 70 | 91.48 | -0.37% | 0.92x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | CC/USD | 0.10402 | 89.23 | -0.38% | 0.31x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | DASH/USD | 36.581 | 87.04 | -0.48% | 0.37x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD | 51140.8 | 85.03 | -0.04% | 2.35x | STRONG 73/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD ⭐ | 41.57 | 79.01 | +0.10% | 1.02x | STRONG 75/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD ⭐ | 2.6293 | 77.92 | +0.52% | 1.14x | STRONG 84/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD | 0.0482075 | 63.96 | +0.00% | 0.32x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 398.84 | 49.35 | +0.52% | 0.64x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | AUD/USD | 0.64936 | 47.99 | +0.03% | 1.82x | MODERATE 59/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04443 | 97.86 | +0.82% | 3.23x | 25202 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1051.08 | 95.30 | +1.45% | 1.54x | 49327 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD | 0.0825 | 93.49 | +1.43% | 2.05x | 21637 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 4 | QNT/USD | 117.66 | 90.69 | +0.54% | 10.09x | 3576 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 41.6 | 90.57 | +0.10% | 1.02x | 18984 | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.6333 | 80.80 | +0.52% | 1.14x | 31918 | STRONG 85/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, NIGHT/USD, LTC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
