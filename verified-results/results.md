# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T13:37:41.303612+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46657781845
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** c24dc913d0b5e10153097c6e260986416cea11b0 (atomic ledger/results publication)
**Ledger generation:** 2593 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2298 | 86.401 | 73.890 | +2.94% | -0.50% | 4.14x | 3.4 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8154 | 86.095 | 76.117 | +9.35% | +0.73% | 1.63x | 17.2 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 25.344 | 85.839 | 79.277 | +3.98% | -0.08% | 1.70x | 7.1 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1091 | 81.522 | 81.179 | +5.11% | -0.27% | 1.17x | 9.2 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.37 | 81.472 | 67.977 | +2.06% | -0.30% | 2.66x | 2.9 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 60630.7 | 81.134 | 67.839 | +1.84% | -0.34% | 3.21x | 0.0 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SKY/USD | 0.05463 | 77.424 | 77.556 | +9.63% | -0.82% | 1.40x | 11.0 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 8 | STX/USD | 0.2772 | 75.303 | 64.370 | +5.44% | -0.57% | 2.38x | 10.8 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | ADA/USD | 0.150693 | 71.687 | 66.572 | +2.39% | -0.03% | 1.52x | 3.7 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1700.02 | 67.644 | 70.347 | +2.20% | -0.32% | 0.89x | 0.1 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.07588 | 64.691 | 65.992 | +8.34% | -0.20% | 0.97x | 22.5 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | WEAK 27/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | SOL/USD | 73.24 | 62.573 | 61.560 | +1.03% | -0.23% | 1.22x | 1.4 | 2026-12-01T13:37:32.538815+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 81.179 | 0.1091 | -0.27% | 1.17x |
| 2 | VVV/USD | 79.277 | 25.344 | -0.08% | 1.70x |
| 3 | SKY/USD | 77.556 | 0.05463 | -0.82% | 1.40x |
| 4 | TRUMP/USD | 76.117 | 0.8154 | +0.73% | 1.63x |
| 5 | NEAR/USD | 73.890 | 3.2298 | -0.50% | 4.14x |
| 6 | ETH/USD | 70.347 | 1700.02 | -0.32% | 0.89x |
| 7 | HYPE/USD | 67.977 | 69.37 | -0.30% | 2.66x |
| 8 | XBT/USD | 67.839 | 60630.7 | -0.34% | 3.21x |
| 9 | ADA/USD | 66.572 | 0.150693 | -0.03% | 1.52x |
| 10 | SYRUP/USD | 65.992 | 0.07588 | -0.20% | 0.97x |
| 11 | STX/USD | 64.370 | 0.2772 | -0.57% | 2.38x |
| 12 | SOL/USD | 61.560 | 73.24 | -0.23% | 1.22x |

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

- Persisted scans: 2593; predictions: 23312; observations: 1571674.
- Matured sampled outcomes across 1/6/24/48h: 61761; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 203 (sampled only; not a success-rate estimate).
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

**Writer:** 46657781845 · **Generation:** 2593 · **Legacy run:** 46657781845
**Main quote time:** 2026-12-01T13:37:41.303612+00:00 · **Legacy report time:** 2026-12-01T13:38:51.034800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.2298 | 86.40 | -0.50% | 4.14x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8154 | 86.09 | +0.73% | 1.63x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | VVV/USD | 25.344 | 85.84 | -0.08% | 1.70x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.1091 | 81.52 | -0.27% | 1.17x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | HYPE/USD | 69.37 | 81.47 | -0.30% | 2.66x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 60630.7 | 81.13 | -0.34% | 3.21x | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | SKY/USD | 0.05463 | 77.42 | -0.82% | 1.40x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 8 | STX/USD | 0.2772 | 75.30 | -0.57% | 2.38x | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |
| 9 | ADA/USD | 0.150693 | 71.69 | -0.03% | 1.52x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1700.02 | 67.64 | -0.32% | 0.89x | WEAK 39/100 | HIGH 68/100 | Watch |
| 11 | SYRUP/USD | 0.07588 | 64.69 | -0.20% | 0.97x | WEAK 27/100 | EXTREME 85/100 | Do nothing |
| 12 | SOL/USD | 73.24 | 62.57 | -0.23% | 1.22x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006207 | 86.37 | +3.55% | 4.95x | 4201 | STRONG 88/100 | EXTREME 89/100 | Do nothing |
| 2 | TRUMP/USD ⭐ | 0.8273 | 80.63 | +0.73% | 1.63x | 7786 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
