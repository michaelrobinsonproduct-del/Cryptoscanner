# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T00:39:25.976796+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47237250242
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5d90bd765c5f878c22b433b20c4c606a7f7e8428 (atomic ledger/results publication)
**Ledger generation:** 2929 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0568946 | 79.322 | 59.939 | +0.99% | +0.88% | 3.48x | 3.9 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.5639 | 79.247 | 57.431 | +0.83% | +1.36% | 4.21x | 6.8 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.6554 | 78.394 | 59.289 | +0.83% | +0.92% | 2.45x | 3.1 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 8.66465 | 76.028 | 58.740 | +0.92% | +0.46% | 4.43x | 5.4 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | INJ/USD | 6.326 | 75.051 | 57.425 | +0.57% | +1.26% | 2.13x | 3.2 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | BNB/USD | 522.64 | 74.986 | 59.232 | +0.81% | +1.02% | 2.07x | 2.9 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ALGO/USD | 0.09559 | 70.168 | 60.789 | +1.72% | +1.78% | 1.05x | 12.6 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZEC/USD | 954.19 | 69.818 | 60.615 | +1.15% | +2.36% | 0.74x | 4.9 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.26958 | 68.740 | 47.851 | +0.94% | +1.18% | 3.37x | 4.5 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XRP/USD | 0.85857 | 68.521 | 61.725 | +1.05% | +1.56% | 0.90x | 1.3 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 69.25 | 65.514 | 60.087 | +0.83% | +0.83% | 1.13x | 1.4 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 12 | QNT/USD | 136.66 | 62.792 | 56.096 | +0.47% | +0.62% | 1.36x | 4.4 | 2026-12-04T00:39:19.633822+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 61.725 | 0.85857 | +1.56% | 0.90x |
| 2 | ALGO/USD | 60.789 | 0.09559 | +1.78% | 1.05x |
| 3 | ZEC/USD | 60.615 | 954.19 | +2.36% | 0.74x |
| 4 | SOL/USD | 60.087 | 69.25 | +0.83% | 1.13x |
| 5 | XDG/USD | 59.939 | 0.0568946 | +0.88% | 3.48x |
| 6 | SUI/USD | 59.289 | 0.6554 | +0.92% | 2.45x |
| 7 | BNB/USD | 59.232 | 522.64 | +1.02% | 2.07x |
| 8 | LINK/USD | 58.740 | 8.66465 | +0.46% | 4.43x |
| 9 | UNI/USD | 57.431 | 4.5639 | +1.36% | 4.21x |
| 10 | INJ/USD | 57.425 | 6.326 | +1.26% | 2.13x |
| 11 | QNT/USD | 56.096 | 136.66 | +0.62% | 1.36x |
| 12 | ONDO/USD | 47.851 | 0.26958 | +1.18% | 3.37x |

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

- Persisted scans: 2929; predictions: 26825; observations: 1776722.
- Matured sampled outcomes across 1/6/24/48h: 73879; gap abstentions: 28804. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47237250242 · **Generation:** 2929 · **Legacy run:** 47237250242
**Main quote time:** 2026-12-04T00:39:25.976796+00:00 · **Legacy report time:** 2026-12-04T00:40:25.033784+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0568946 | 79.32 | +0.88% | 3.48x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 4.5639 | 79.25 | +1.36% | 4.21x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD | 0.6554 | 78.39 | +0.92% | 2.45x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD | 8.66465 | 76.03 | +0.46% | 4.43x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | INJ/USD ⭐ | 6.326 | 75.05 | +1.26% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD ⭐ | 522.64 | 74.99 | +1.02% | 2.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ALGO/USD | 0.09559 | 70.17 | +1.78% | 1.05x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 8 | ZEC/USD | 954.19 | 69.82 | +2.36% | 0.74x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 9 | ONDO/USD | 0.26958 | 68.74 | +1.18% | 3.37x | STRONG 89/100 | HIGH 55/100 | Watch |
| 10 | XRP/USD | 0.85857 | 68.52 | +1.56% | 0.90x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD ⭐ | 69.25 | 65.51 | +0.83% | 1.13x | STRONG 78/100 | HIGH 62/100 | Watch |
| 12 | QNT/USD | 136.66 | 62.79 | +0.62% | 1.36x | STRONG 76/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 6.329 | 59.97 | +0.49% | 2.34x | 16254 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | BNB/USD ⭐ | 521.45 | 58.37 | +0.29% | 2.27x | 11613 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 69.24 | 57.31 | +0.14% | 1.22x | 98616 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD | 65.4 | 54.69 | +0.09% | 1.49x | 61447 | MODERATE 62/100 | HIGH 55/100 | Watch |

**Same-run overlap:** INJ/USD, BNB/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
