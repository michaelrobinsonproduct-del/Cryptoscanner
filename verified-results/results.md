# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T04:07:07.941979+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46573106816
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 3f3954a7635482268343b38dd3c6172fb6d435c1 (atomic ledger/results publication)
**Ledger generation:** 2536 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 16s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.424 | 105.135 | 97.918 | +8.41% | +2.62% | 0.41x | 4.2 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.3331 | 99.967 | 96.089 | +6.23% | +1.42% | 0.68x | 5.1 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ADA/USD | 0.151702 | 85.128 | 70.043 | +3.07% | +0.02% | 5.01x | 4.6 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.844e-06 | 84.578 | 84.217 | +6.78% | +0.66% | 0.71x | 10.4 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0603943 | 84.035 | 67.730 | +1.87% | +0.26% | 3.33x | 0.7 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 73.86 | 83.095 | 67.552 | +1.89% | +0.11% | 3.35x | 1.4 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LINK/USD | 9.39097 | 83.030 | 68.132 | +2.08% | -0.02% | 10.86x | 2.8 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 60519.3 | 81.815 | 66.529 | +1.65% | +0.06% | 3.98x | 0.0 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002998 | 81.183 | 88.254 | +6.96% | +0.27% | 0.16x | 13.4 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.799 | 75.554 | 76.095 | +7.15% | +0.83% | 0.53x | 11.3 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6847 | 71.083 | 70.483 | +2.32% | -0.28% | 1.20x | 1.5 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ETH/USD | 1703.39 | 66.913 | 71.765 | +2.40% | +0.11% | 0.46x | 0.1 | 2026-12-01T04:06:52.104296+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 97.918 | 26.424 | +2.62% | 0.41x |
| 2 | NEAR/USD | 96.089 | 3.3331 | +1.42% | 0.68x |
| 3 | PUMP/USD | 88.254 | 0.002998 | +0.27% | 0.16x |
| 4 | PEPE/USD | 84.217 | 3.844e-06 | +0.66% | 0.71x |
| 5 | TRUMP/USD | 76.095 | 0.799 | +0.83% | 0.53x |
| 6 | ETH/USD | 71.765 | 1703.39 | +0.11% | 0.46x |
| 7 | SUI/USD | 70.483 | 0.6847 | -0.28% | 1.20x |
| 8 | ADA/USD | 70.043 | 0.151702 | +0.02% | 5.01x |
| 9 | LINK/USD | 68.132 | 9.39097 | -0.02% | 10.86x |
| 10 | XDG/USD | 67.730 | 0.0603943 | +0.26% | 3.33x |
| 11 | SOL/USD | 67.552 | 73.86 | +0.11% | 3.35x |
| 12 | XBT/USD | 66.529 | 60519.3 | +0.06% | 3.98x |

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

- Persisted scans: 2536; predictions: 22628; observations: 1536905.
- Matured sampled outcomes across 1/6/24/48h: 59524; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46573106816 · **Generation:** 2536 · **Legacy run:** 46573106816
**Main quote time:** 2026-12-01T04:07:07.941979+00:00 · **Legacy report time:** 2026-12-01T04:08:16.431305+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.424 | 105.13 | +2.62% | 0.41x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD | 3.3331 | 99.97 | +1.42% | 0.68x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 3 | ADA/USD | 0.151702 | 85.13 | +0.02% | 5.01x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD | 3.844e-06 | 84.58 | +0.66% | 0.71x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0603943 | 84.04 | +0.26% | 3.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 73.86 | 83.09 | +0.11% | 3.35x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | LINK/USD | 9.39097 | 83.03 | -0.02% | 10.86x | STRONG 72/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 60519.3 | 81.82 | +0.06% | 3.98x | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | PUMP/USD | 0.002998 | 81.18 | +0.27% | 0.16x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 10 | TRUMP/USD | 0.799 | 75.55 | +0.83% | 0.53x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.6847 | 71.08 | -0.28% | 1.20x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 12 | ETH/USD | 1703.39 | 66.91 | +0.11% | 0.46x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 5.0082 | 94.10 | +0.24% | 2.90x | 5048 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD | 0.026375 | 86.61 | +1.74% | 1.31x | 3438 | STRONG 88/100 | HIGH 67/100 | Watch |
| 3 | USELESS/USD | 0.09065 | 86.01 | +2.91% | 1.92x | 2905 | STRONG 83/100 | HIGH 61/100 | Consider small entry |
| 4 | QNT/USD | 144.38 | 82.06 | +0.77% | 14.52x | 5890 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0603571 | 81.76 | +0.26% | 3.33x | 8209 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
