# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T01:01:44.567762+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46549710742
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** a5db7bf0c19a2e0e5de10b76c793e80ba98c2cad (atomic ledger/results publication)
**Ledger generation:** 2517 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LUNA/USD | 4.74e-05 | 39.547 | 34.456 | +0.59% | +0.59% | 1.21x | 2.1 | 2026-12-01T01:01:39.148018+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | SYRUP/USD | 0.07152 | 36.231 | 36.356 | +2.11% | +0.90% | 0.54x | 19.6 | 2026-12-01T01:01:39.148018+00:00 | Not calibrated | WEAK 43/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | LIGHTER/USD | 2.896 | 34.038 | 18.693 | +0.42% | +0.07% | 5.25x | 34.7 | 2026-12-01T01:01:39.148018+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | SPACE/USD | 0.005991 | 21.290 | 30.178 | +0.34% | -0.32% | 0.27x | 8.3 | 2026-12-01T01:01:39.148018+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00089802 | 18.580 | 19.386 | +0.85% | +0.59% | 0.63x | 39.6 | 2026-12-01T01:01:39.148018+00:00 | Not calibrated | WEAK 24/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SYRUP/USD | 36.356 | 0.07152 | +0.90% | 0.54x |
| 2 | LUNA/USD | 34.456 | 4.74e-05 | +0.59% | 1.21x |
| 3 | SPACE/USD | 30.178 | 0.005991 | -0.32% | 0.27x |
| 4 | AKE/USD | 19.386 | 0.00089802 | +0.59% | 0.63x |
| 5 | LIGHTER/USD | 18.693 | 2.896 | +0.07% | 5.25x |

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

- Persisted scans: 2517; predictions: 22443; observations: 1525317.
- Matured sampled outcomes across 1/6/24/48h: 58884; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46549710742 · **Generation:** 2517 · **Legacy run:** 46549710742
**Main quote time:** 2026-12-01T01:01:44.567762+00:00 · **Legacy report time:** 2026-12-01T01:02:54.864375+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LUNA/USD ⭐ | 4.74e-05 | 39.55 | +0.59% | 1.21x | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |
| 2 | SYRUP/USD | 0.07152 | 36.23 | +0.90% | 0.54x | WEAK 43/100 | EXTREME 88/100 | Do nothing |
| 3 | LIGHTER/USD ⭐ | 2.896 | 34.04 | +0.07% | 5.25x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 4 | SPACE/USD | 0.005991 | 21.29 | -0.32% | 0.27x | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | AKE/USD | 0.00089802 | 18.58 | +0.59% | 0.63x | WEAK 24/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.896 | 37.08 | +0.07% | 5.25x | 2742 | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 2 | PUMP/USD | 0.002806 | 35.40 | +0.72% | 1.19x | 4792 | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | TRUMP/USD | 0.7474 | 34.40 | +0.58% | 2.21x | 4344 | STRONG 72/100 | HIGH 60/100 | Watch |
| 4 | LUNA/USD ⭐ | 4.739e-05 | 22.93 | +0.59% | 1.21x | 1514 | MODERATE 46/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** LUNA/USD, LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
