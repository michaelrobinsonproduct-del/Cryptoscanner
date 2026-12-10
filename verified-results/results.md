# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T11:16:05.672768+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48532514770
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 13604906761e3f97cdcb7ea0bc58aa1fd3ad67ee (atomic ledger/results publication)
**Ledger generation:** 3669 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 577; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.83 | 96.880 | 77.743 | +3.92% | +0.83% | 3.53x | 7.7 | 2026-12-10T11:15:58.493927+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 802.68 | 79.029 | 58.467 | +1.00% | +1.11% | 6.27x | 7.1 | 2026-12-10T11:15:58.493927+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AAVE/USD | 94 | 77.609 | 59.394 | +1.45% | +0.64% | 36.72x | 5.3 | 2026-12-10T11:15:58.493927+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | DOT/USD | 0.543 | 62.219 | 52.435 | +0.84% | +0.56% | 1.70x | 3.7 | 2026-12-10T11:15:58.493927+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 150.9013 | 58.997 | 55.129 | +0.52% | +0.70% | 1.03x | 7.0 | 2026-12-10T11:15:58.493927+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XDC/USD | 0.02434 | 50.654 | 34.831 | +1.71% | +0.16% | 34.00x | 20.5 | 2026-12-10T11:15:58.493927+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | FET/USD | 0.0887 | 49.485 | 46.773 | +2.07% | +1.03% | 0.76x | 22.6 | 2026-12-10T11:15:58.493927+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4852 | 41.233 | 47.669 | +3.24% | +0.34% | 0.18x | 15.5 | 2026-12-10T11:15:58.493927+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 77.743 | 25.83 | +0.83% | 3.53x |
| 2 | AAVE/USD | 59.394 | 94 | +0.64% | 36.72x |
| 3 | ZEC/USD | 58.467 | 802.68 | +1.11% | 6.27x |
| 4 | TAO/USD | 55.129 | 150.9013 | +0.70% | 1.03x |
| 5 | DOT/USD | 52.435 | 0.543 | +0.56% | 1.70x |
| 6 | PEARL/USD | 47.669 | 1.4852 | +0.34% | 0.18x |
| 7 | FET/USD | 46.773 | 0.0887 | +1.03% | 0.76x |
| 8 | XDC/USD | 34.831 | 0.02434 | +0.16% | 34.00x |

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

- Persisted scans: 3669; predictions: 34448; observations: 2222604.
- Matured sampled outcomes across 1/6/24/48h: 97150; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48532514770 · **Generation:** 3669 · **Legacy run:** 48532514770
**Main quote time:** 2026-12-10T11:16:05.672768+00:00 · **Legacy report time:** 2026-12-10T11:16:45.498103+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.83 | 96.88 | +0.83% | 3.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 802.68 | 79.03 | +1.11% | 6.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 94 | 77.61 | +0.64% | 36.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DOT/USD ⭐ | 0.543 | 62.22 | +0.56% | 1.70x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 150.9013 | 59.00 | +0.70% | 1.03x | STRONG 74/100 | HIGH 62/100 | Watch |
| 6 | XDC/USD ⭐ | 0.02434 | 50.65 | +0.16% | 34.00x | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 7 | FET/USD | 0.0887 | 49.49 | +1.03% | 0.76x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 8 | PEARL/USD | 1.4852 | 41.23 | +0.34% | 0.18x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.799 | 95.13 | +0.83% | 3.53x | 11360 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 805.94 | 65.29 | +1.11% | 6.27x | 30722 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 94 | 64.66 | +0.64% | 36.72x | 7418 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | DOT/USD ⭐ | 0.5428 | 58.42 | +0.56% | 1.70x | 10396 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 5 | XDC/USD ⭐ | 0.02442 | 56.94 | +0.16% | 34.00x | 4126 | STRONG 78/100 | HIGH 66/100 | Watch |
| 6 | TAO/USD ⭐ | 151.0154 | 46.74 | +0.70% | 1.03x | 9514 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, ZEC/USD, AAVE/USD, DOT/USD, TAO/USD, XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
