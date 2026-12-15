# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T22:23:41.396055+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49661786290
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** be7d2054d35e312ed193514078504d863d73779a (atomic ledger/results publication)
**Ledger generation:** 4302 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10077 | 92.497 | 96.027 | +10.74% | +0.10% | 0.60x | 7.9 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | VVV/USD | 23.415 | 85.318 | 89.713 | +8.81% | -0.34% | 0.73x | 9.4 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.199 | 79.312 | 69.579 | +10.50% | -0.45% | 2.20x | 18.2 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3442 | 76.140 | 68.326 | +2.12% | -0.17% | 1.87x | 3.0 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 145.3662 | 75.183 | 58.631 | +0.71% | +0.31% | 37.48x | 2.7 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.75362 | 73.973 | 62.672 | +1.11% | +0.17% | 2.05x | 0.1 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 62.77 | 73.657 | 75.460 | +3.04% | -0.52% | 1.08x | 1.6 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1402.88 | 68.088 | 64.739 | +1.40% | +0.23% | 1.22x | 0.1 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 9 | CRV/USD | 0.12289 | 67.140 | 69.130 | +5.40% | +0.20% | 0.70x | 10.6 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | DRV/USD | 0.30781 | 65.385 | 65.192 | +7.96% | -0.30% | 1.17x | 23.4 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07312 | 64.291 | 69.708 | +4.53% | +0.12% | 0.40x | 4.1 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.04677 | 63.388 | 69.391 | +2.28% | +0.30% | 0.25x | 3.1 | 2026-12-15T22:23:34.690522+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.027 | 0.10077 | +0.10% | 0.60x |
| 2 | VVV/USD | 89.713 | 23.415 | -0.34% | 0.73x |
| 3 | HYPE/USD | 75.460 | 62.77 | -0.52% | 1.08x |
| 4 | CC/USD | 69.708 | 0.07312 | +0.12% | 0.40x |
| 5 | LIGHTER/USD | 69.579 | 2.199 | -0.45% | 2.20x |
| 6 | LINK/USD | 69.391 | 7.04677 | +0.30% | 0.25x |
| 7 | CRV/USD | 69.130 | 0.12289 | +0.20% | 0.70x |
| 8 | NEAR/USD | 68.326 | 2.3442 | -0.17% | 1.87x |
| 9 | DRV/USD | 65.192 | 0.30781 | -0.30% | 1.17x |
| 10 | ETH/USD | 64.739 | 1402.88 | +0.23% | 1.22x |
| 11 | XRP/USD | 62.672 | 0.75362 | +0.17% | 2.05x |
| 12 | TAO/USD | 58.631 | 145.3662 | +0.31% | 37.48x |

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

- Persisted scans: 4302; predictions: 41536; observations: 2601419.
- Matured sampled outcomes across 1/6/24/48h: 122729; gap abstentions: 38510. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49661786290 · **Generation:** 4302 · **Legacy run:** 49661786290
**Main quote time:** 2026-12-15T22:23:41.396055+00:00 · **Legacy report time:** 2026-12-15T22:24:09.140645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10077 | 92.50 | +0.10% | 0.60x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 2 | VVV/USD | 23.415 | 85.32 | -0.34% | 0.73x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 3 | LIGHTER/USD | 2.199 | 79.31 | -0.45% | 2.20x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 4 | NEAR/USD | 2.3442 | 76.14 | -0.17% | 1.87x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 145.3662 | 75.18 | +0.31% | 37.48x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.75362 | 73.97 | +0.17% | 2.05x | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD | 62.77 | 73.66 | -0.52% | 1.08x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD | 1402.88 | 68.09 | +0.23% | 1.22x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 9 | CRV/USD | 0.12289 | 67.14 | +0.20% | 0.70x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 10 | DRV/USD | 0.30781 | 65.39 | -0.30% | 1.17x | WEAK 33/100 | EXTREME 85/100 | Do nothing |
| 11 | CC/USD | 0.07312 | 64.29 | +0.12% | 0.40x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.04677 | 63.39 | +0.30% | 0.25x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD | 0.121233 | 76.01 | +0.26% | 2.04x | 7177 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
