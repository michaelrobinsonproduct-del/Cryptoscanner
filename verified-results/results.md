# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T17:47:13.364816+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51396895518
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98008c7a1f3523156055a2372a590d041da08a9d (atomic ledger/results publication)
**Ledger generation:** 5178 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2627 | 85.981 | 68.493 | +5.46% | +0.50% | 3.55x | 11.4 | 2026-12-23T17:47:07.761619+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 30.378 | 70.402 | 66.753 | +2.76% | +1.06% | 0.83x | 8.9 | 2026-12-23T17:47:07.761619+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1264 | 69.882 | 65.071 | +3.95% | +2.03% | 0.47x | 15.8 | 2026-12-23T17:47:07.761619+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | MON/USD | 0.00825 | 55.279 | 58.532 | +3.25% | -0.36% | 0.86x | 12.1 | 2026-12-23T17:47:07.761619+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | LIGHTER/USD | 2.36 | 40.567 | 39.720 | +1.55% | +1.42% | 0.38x | 12.7 | 2026-12-23T17:47:07.761619+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | XPL/USD | 0.02441 | 31.193 | 33.153 | +0.87% | +1.04% | 0.29x | 8.2 | 2026-12-23T17:47:07.761619+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02259 | 27.073 | 33.586 | +1.35% | +0.40% | 0.15x | 22.2 | 2026-12-23T17:47:07.761619+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | XTEN/USD | 0.1677 | 13.211 | 15.974 | +0.42% | +0.78% | 0.33x | 35.9 | 2026-12-23T17:47:07.761619+00:00 | Not calibrated | WEAK 22/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLD/USD | 68.493 | 0.2627 | +0.50% | 3.55x |
| 2 | VVV/USD | 66.753 | 30.378 | +1.06% | 0.83x |
| 3 | ENA/USD | 65.071 | 0.1264 | +2.03% | 0.47x |
| 4 | MON/USD | 58.532 | 0.00825 | -0.36% | 0.86x |
| 5 | LIGHTER/USD | 39.720 | 2.36 | +1.42% | 0.38x |
| 6 | KAS/USD | 33.586 | 0.02259 | +0.40% | 0.15x |
| 7 | XPL/USD | 33.153 | 0.02441 | +1.04% | 0.29x |
| 8 | XTEN/USD | 15.974 | 0.1677 | +0.78% | 0.33x |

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

- Persisted scans: 5178; predictions: 50013; observations: 3127230.
- Matured sampled outcomes across 1/6/24/48h: 147489; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1064 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51396895518 · **Generation:** 5178 · **Legacy run:** 51396895518
**Main quote time:** 2026-12-23T17:47:13.364816+00:00 · **Legacy report time:** 2026-12-23T17:47:57.582606+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2627 | 85.98 | +0.50% | 3.55x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD | 30.378 | 70.40 | +1.06% | 0.83x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD | 0.1264 | 69.88 | +2.03% | 0.47x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 4 | MON/USD | 0.00825 | 55.28 | -0.36% | 0.86x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | LIGHTER/USD | 2.36 | 40.57 | +1.42% | 0.38x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 6 | XPL/USD | 0.02441 | 31.19 | +1.04% | 0.29x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 7 | KAS/USD | 0.02259 | 27.07 | +0.40% | 0.15x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 8 | XTEN/USD | 0.1677 | 13.21 | +0.78% | 0.33x | WEAK 22/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2644 | 83.12 | +0.50% | 3.55x | 4489 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | TRX/USD | 0.283274 | 48.74 | +0.32% | 2.92x | 4577 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
