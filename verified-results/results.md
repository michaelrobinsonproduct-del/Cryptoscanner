# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T06:13:15.382557+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50452256031
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bbee9ffcf4f50b36625bf48a1e3e251ddc1fe041 (atomic ledger/results publication)
**Ledger generation:** 4654 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03966 | 110.131 | 94.618 | +10.54% | +0.10% | 8.59x | 5.0 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1563.91 | 91.544 | 77.757 | +3.26% | -0.02% | 2.39x | 0.1 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 60.13 | 86.119 | 83.775 | +4.23% | -0.05% | 1.26x | 1.7 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ADA/USD | 0.135699 | 85.143 | 73.944 | +3.51% | +0.02% | 2.11x | 4.4 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 172.9552 | 84.501 | 87.874 | +5.32% | -0.94% | 1.13x | 8.7 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XDG/USD | 0.049699 | 84.300 | 73.036 | +3.78% | +0.22% | 2.02x | 0.3 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.6132 | 77.680 | 80.155 | +3.83% | -0.15% | 0.83x | 3.3 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 47060.6 | 73.943 | 75.829 | +2.98% | +0.01% | 0.81x | 0.0 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.4396 | 72.792 | 78.199 | +3.64% | -0.37% | 0.64x | 4.5 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79244 | 69.830 | 75.164 | +2.91% | -0.05% | 0.49x | 0.4 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XLM/USD | 0.121083 | 69.118 | 71.665 | +2.58% | +0.22% | 0.64x | 2.7 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PEPE/USD | 4.12e-06 | 68.740 | 77.604 | +4.07% | -0.41% | 0.32x | 4.9 | 2026-12-19T06:13:07.351190+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 94.618 | 0.03966 | +0.10% | 8.59x |
| 2 | TAO/USD | 87.874 | 172.9552 | -0.94% | 1.13x |
| 3 | SOL/USD | 83.775 | 60.13 | -0.05% | 1.26x |
| 4 | SUI/USD | 80.155 | 0.6132 | -0.15% | 0.83x |
| 5 | NEAR/USD | 78.199 | 2.4396 | -0.37% | 0.64x |
| 6 | ETH/USD | 77.757 | 1563.91 | -0.02% | 2.39x |
| 7 | PEPE/USD | 77.604 | 4.12e-06 | -0.41% | 0.32x |
| 8 | XBT/USD | 75.829 | 47060.6 | +0.01% | 0.81x |
| 9 | XRP/USD | 75.164 | 0.79244 | -0.05% | 0.49x |
| 10 | ADA/USD | 73.944 | 0.135699 | +0.02% | 2.11x |
| 11 | XDG/USD | 73.036 | 0.049699 | +0.22% | 2.02x |
| 12 | XLM/USD | 71.665 | 0.121083 | +0.22% | 0.64x |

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

- Persisted scans: 4654; predictions: 45712; observations: 2812447.
- Matured sampled outcomes across 1/6/24/48h: 135418; gap abstentions: 43567. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50452256031 · **Generation:** 4654 · **Legacy run:** 50452256031
**Main quote time:** 2026-12-19T06:13:15.382557+00:00 · **Legacy report time:** 2026-12-19T06:13:43.910666+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03966 | 110.13 | +0.10% | 8.59x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1563.91 | 91.54 | -0.02% | 2.39x | STRONG 76/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 60.13 | 86.12 | -0.05% | 1.26x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD | 0.135699 | 85.14 | +0.02% | 2.11x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 172.9552 | 84.50 | -0.94% | 1.13x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 6 | XDG/USD ⭐ | 0.049699 | 84.30 | +0.22% | 2.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.6132 | 77.68 | -0.15% | 0.83x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 47060.6 | 73.94 | +0.01% | 0.81x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD | 2.4396 | 72.79 | -0.37% | 0.64x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD | 0.79244 | 69.83 | -0.05% | 0.49x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | XLM/USD | 0.121083 | 69.12 | +0.22% | 0.64x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 12 | PEPE/USD | 4.12e-06 | 68.74 | -0.41% | 0.32x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03962 | 100.00 | +0.10% | 8.59x | 20658 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0496616 | 95.48 | +0.22% | 2.02x | 8000 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
