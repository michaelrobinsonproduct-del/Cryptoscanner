# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T23:12:38.581510+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46767031603
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a693d139966493cf4342b473b8810a5bd0215fe2 (atomic ledger/results publication)
**Ledger generation:** 2650 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8299 | 107.226 | 97.587 | +11.29% | +0.12% | 1.90x | 4.8 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | WLFI/USD | 0.0143 | 84.064 | 71.761 | +9.33% | +0.49% | 1.98x | 21.0 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | XTEN/USD | 0.1455 | 79.838 | 68.747 | +9.48% | +0.69% | 1.76x | 41.4 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.09281 | 71.746 | 75.584 | +11.18% | -0.02% | 0.63x | 20.5 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | WEAK 31/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.7238 | 68.278 | 60.863 | +3.76% | -0.01% | 1.75x | 0.6 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 6 | NEAR/USD | 3.2013 | 67.541 | 67.830 | +2.03% | +0.30% | 0.82x | 2.8 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 59734.4 | 65.957 | 57.301 | +0.33% | +0.12% | 1.81x | 0.0 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 8 | BNB/USD | 564.89 | 65.878 | 50.338 | +2.02% | +0.11% | 3.28x | 1.6 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ADA/USD | 0.148369 | 63.080 | 54.443 | +0.81% | +0.58% | 1.57x | 2.6 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 10 | CAP/USD | 0.094987 | 60.999 | 69.525 | +5.68% | +0.01% | 0.14x | 6.1 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | XRP/USD | 0.94734 | 54.667 | 58.998 | +0.58% | +0.18% | 0.48x | 0.1 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | OP/USD | 0.07202 | 38.919 | 40.458 | +1.39% | +0.18% | 0.76x | 4.2 | 2026-12-01T23:12:29.519444+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 97.587 | 0.8299 | +0.12% | 1.90x |
| 2 | USELESS/USD | 75.584 | 0.09281 | -0.02% | 0.63x |
| 3 | WLFI/USD | 71.761 | 0.0143 | +0.49% | 1.98x |
| 4 | CAP/USD | 69.525 | 0.094987 | +0.01% | 0.14x |
| 5 | XTEN/USD | 68.747 | 0.1455 | +0.69% | 1.76x |
| 6 | NEAR/USD | 67.830 | 3.2013 | +0.30% | 0.82x |
| 7 | PEARL/USD | 60.863 | 1.7238 | -0.01% | 1.75x |
| 8 | XRP/USD | 58.998 | 0.94734 | +0.18% | 0.48x |
| 9 | XBT/USD | 57.301 | 59734.4 | +0.12% | 1.81x |
| 10 | ADA/USD | 54.443 | 0.148369 | +0.58% | 1.57x |
| 11 | BNB/USD | 50.338 | 564.89 | +0.11% | 3.28x |
| 12 | OP/USD | 40.458 | 0.07202 | +0.18% | 0.76x |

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

- Persisted scans: 2650; predictions: 23996; observations: 1606486.
- Matured sampled outcomes across 1/6/24/48h: 64439; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 255 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46767031603 · **Generation:** 2650 · **Legacy run:** 46767031603
**Main quote time:** 2026-12-01T23:12:38.581510+00:00 · **Legacy report time:** 2026-12-01T23:13:31.897178+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8299 | 107.23 | +0.12% | 1.90x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | WLFI/USD ⭐ | 0.0143 | 84.06 | +0.49% | 1.98x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 3 | XTEN/USD | 0.1455 | 79.84 | +0.69% | 1.76x | STRONG 70/100 | VERY_HIGH 77/100 | Watch |
| 4 | USELESS/USD | 0.09281 | 71.75 | -0.02% | 0.63x | WEAK 31/100 | EXTREME 88/100 | Do nothing |
| 5 | PEARL/USD | 1.7238 | 68.28 | -0.01% | 1.75x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 6 | NEAR/USD | 3.2013 | 67.54 | +0.30% | 0.82x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 59734.4 | 65.96 | +0.12% | 1.81x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 8 | BNB/USD ⭐ | 564.89 | 65.88 | +0.11% | 3.28x | STRONG 88/100 | HIGH 55/100 | Watch |
| 9 | ADA/USD | 0.148369 | 63.08 | +0.58% | 1.57x | STRONG 77/100 | HIGH 55/100 | Watch |
| 10 | CAP/USD | 0.094987 | 61.00 | +0.01% | 0.14x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 11 | XRP/USD | 0.94734 | 54.67 | +0.18% | 0.48x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | OP/USD | 0.07202 | 38.92 | +0.18% | 0.76x | WEAK 39/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8292 | 88.98 | +0.12% | 1.90x | 14536 | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | WLFI/USD ⭐ | 0.01431 | 80.80 | +0.49% | 1.98x | 7999 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | QNT/USD | 143.31 | 69.54 | +0.24% | 5.07x | 5120 | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | BNB/USD ⭐ | 564.94 | 69.26 | +0.11% | 3.28x | 3954 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRUMP/USD, WLFI/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
