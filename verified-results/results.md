# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T19:02:50.484593+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46721150064
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a198e781fedc75382038a12c3ce512661fbb396f (atomic ledger/results publication)
**Ledger generation:** 2625 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3109 | 103.079 | 90.971 | +5.53% | -0.58% | 2.85x | 5.4 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.11 | 102.451 | 88.821 | +5.97% | -0.27% | 3.94x | 9.1 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ARB/USD | 0.121 | 90.358 | 71.994 | +5.49% | +0.67% | 4.18x | 8.3 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.002986 | 87.996 | 96.649 | +6.53% | -0.27% | 0.27x | 6.7 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | VVV/USD | 25.215 | 82.625 | 73.129 | +3.45% | -1.10% | 5.77x | 7.9 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | STRONG 71/100 | HIGH 65/100 | Watch | WATCH |
| 6 | XRP/USD | 0.95838 | 81.556 | 67.203 | +1.75% | -0.13% | 3.99x | 0.1 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 871.26 | 80.897 | 76.212 | +3.35% | -0.99% | 1.96x | 4.5 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6842 | 78.497 | 69.229 | +2.24% | -0.44% | 2.15x | 2.9 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 73.73 | 74.606 | 66.296 | +1.71% | -0.15% | 1.91x | 1.4 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ADA/USD | 0.151299 | 71.635 | 68.394 | +2.80% | -0.17% | 1.41x | 4.6 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 60766 | 70.795 | 69.430 | +2.06% | -0.08% | 1.17x | 0.0 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XLM/USD | 0.126407 | 69.716 | 64.858 | +1.85% | -0.26% | 1.61x | 2.5 | 2026-12-01T19:02:43.848763+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 96.649 | 0.002986 | -0.27% | 0.27x |
| 2 | NEAR/USD | 90.971 | 3.3109 | -0.58% | 2.85x |
| 3 | ENA/USD | 88.821 | 0.11 | -0.27% | 3.94x |
| 4 | ZEC/USD | 76.212 | 871.26 | -0.99% | 1.96x |
| 5 | VVV/USD | 73.129 | 25.215 | -1.10% | 5.77x |
| 6 | ARB/USD | 71.994 | 0.121 | +0.67% | 4.18x |
| 7 | XBT/USD | 69.430 | 60766 | -0.08% | 1.17x |
| 8 | SUI/USD | 69.229 | 0.6842 | -0.44% | 2.15x |
| 9 | ADA/USD | 68.394 | 0.151299 | -0.17% | 1.41x |
| 10 | XRP/USD | 67.203 | 0.95838 | -0.13% | 3.99x |
| 11 | SOL/USD | 66.296 | 73.73 | -0.15% | 1.91x |
| 12 | XLM/USD | 64.858 | 0.126407 | -0.26% | 1.61x |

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

- Persisted scans: 2625; predictions: 23696; observations: 1591211.
- Matured sampled outcomes across 1/6/24/48h: 63296; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 222 (sampled only; not a success-rate estimate).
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

**Writer:** 46721150064 · **Generation:** 2625 · **Legacy run:** 46721150064
**Main quote time:** 2026-12-01T19:02:50.484593+00:00 · **Legacy report time:** 2026-12-01T19:03:34.202878+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3109 | 103.08 | -0.58% | 2.85x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD | 0.11 | 102.45 | -0.27% | 3.94x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ARB/USD | 0.121 | 90.36 | +0.67% | 4.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD | 0.002986 | 88.00 | -0.27% | 0.27x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | VVV/USD | 25.215 | 82.62 | -1.10% | 5.77x | STRONG 71/100 | HIGH 65/100 | Watch |
| 6 | XRP/USD | 0.95838 | 81.56 | -0.13% | 3.99x | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 871.26 | 80.90 | -0.99% | 1.96x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.6842 | 78.50 | -0.44% | 2.15x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 73.73 | 74.61 | -0.15% | 1.91x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | ADA/USD | 0.151299 | 71.63 | -0.17% | 1.41x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 60766 | 70.80 | -0.08% | 1.17x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 12 | XLM/USD | 0.126407 | 69.72 | -0.26% | 1.61x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.05207 | 82.40 | +0.21% | 3.67x | 6645 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
