# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T13:00:14.824526+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52754227281
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 949de66f0c6a7025c29a673a651ba22f797c17c3 (atomic ledger/results publication)
**Ledger generation:** 5942 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09983 | 113.670 | 96.201 | +11.44% | +0.49% | 2.90x | 5.0 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 953.4 | 97.026 | 97.481 | +10.24% | +0.04% | 0.94x | 5.0 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4559 | 95.126 | 99.186 | +7.74% | -0.44% | 0.81x | 1.6 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04267 | 94.593 | 85.732 | +4.56% | -1.23% | 2.80x | 2.3 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | STRONG 77/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.11749 | 92.394 | 76.585 | +3.39% | +0.16% | 4.20x | 4.3 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003522 | 88.365 | 92.615 | +7.48% | -1.27% | 1.21x | 5.7 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | UNI/USD | 4.6592 | 86.837 | 71.730 | +3.24% | +0.02% | 2.99x | 3.6 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1253 | 75.591 | 75.428 | +7.28% | -0.08% | 1.06x | 16.0 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | XBT/USD | 48629 | 69.688 | 63.823 | +1.26% | -0.08% | 1.63x | 0.0 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1576.16 | 66.063 | 73.181 | +2.60% | -0.08% | 0.33x | 0.1 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 60.26 | 65.285 | 65.502 | +1.62% | -0.08% | 1.02x | 1.7 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02528 | 62.276 | 72.108 | +6.85% | -0.24% | 0.14x | 7.9 | 2026-12-30T13:00:08.821142+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.186 | 2.4559 | -0.44% | 0.81x |
| 2 | ZEC/USD | 97.481 | 953.4 | +0.04% | 0.94x |
| 3 | CC/USD | 96.201 | 0.09983 | +0.49% | 2.90x |
| 4 | PENGU/USD | 92.615 | 0.003522 | -1.27% | 1.21x |
| 5 | NIGHT/USD | 85.732 | 0.04267 | -1.23% | 2.80x |
| 6 | ALGO/USD | 76.585 | 0.11749 | +0.16% | 4.20x |
| 7 | ENA/USD | 75.428 | 0.1253 | -0.08% | 1.06x |
| 8 | ETH/USD | 73.181 | 1576.16 | -0.08% | 0.33x |
| 9 | XPL/USD | 72.108 | 0.02528 | -0.24% | 0.14x |
| 10 | UNI/USD | 71.730 | 4.6592 | +0.02% | 2.99x |
| 11 | SOL/USD | 65.502 | 60.26 | -0.08% | 1.02x |
| 12 | XBT/USD | 63.823 | 48629 | -0.08% | 1.63x |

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

- Persisted scans: 5942; predictions: 57334; observations: 3588449.
- Matured sampled outcomes across 1/6/24/48h: 174836; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52754227281 · **Generation:** 5942 · **Legacy run:** 52754227281
**Main quote time:** 2026-12-30T13:00:14.824526+00:00 · **Legacy report time:** 2026-12-30T13:01:02.385584+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09983 | 113.67 | +0.49% | 2.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 953.4 | 97.03 | +0.04% | 0.94x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD | 2.4559 | 95.13 | -0.44% | 0.81x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD | 0.04267 | 94.59 | -1.23% | 2.80x | STRONG 77/100 | HIGH 65/100 | Do nothing |
| 5 | ALGO/USD ⭐ | 0.11749 | 92.39 | +0.16% | 4.20x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | PENGU/USD | 0.003522 | 88.37 | -1.27% | 1.21x | MODERATE 54/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | UNI/USD | 4.6592 | 86.84 | +0.02% | 2.99x | STRONG 88/100 | HIGH 55/100 | Watch |
| 8 | ENA/USD | 0.1253 | 75.59 | -0.08% | 1.06x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 9 | XBT/USD | 48629 | 69.69 | -0.08% | 1.63x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1576.16 | 66.06 | -0.08% | 0.33x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 60.26 | 65.29 | -0.08% | 1.02x | WEAK 43/100 | HIGH 68/100 | Watch |
| 12 | XPL/USD | 0.02528 | 62.28 | -0.24% | 0.14x | WEAK 36/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09983 | 100.00 | +0.49% | 2.90x | 16946 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.11731 | 85.59 | +0.16% | 4.20x | 14767 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
