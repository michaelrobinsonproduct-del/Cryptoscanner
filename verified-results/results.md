# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T11:07:08.143942+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46632890955
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** d11b0702968f790e623d3d9bcab692f7653c4a3b (atomic ledger/results publication)
**Ledger generation:** 2578 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.049 | 113.941 | 98.462 | +6.87% | +0.10% | 2.86x | 3.1 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1714.21 | 92.333 | 76.318 | +3.05% | +0.20% | 2.80x | 0.1 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TRUMP/USD | 0.7902 | 89.668 | 77.252 | +5.97% | -0.52% | 2.80x | 5.1 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.2935 | 88.331 | 88.285 | +4.97% | +0.16% | 0.93x | 3.0 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TAO/USD | 188.0511 | 88.188 | 72.351 | +2.91% | +0.17% | 2.56x | 6.0 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ADA/USD | 0.151916 | 85.813 | 73.356 | +3.22% | +0.22% | 2.13x | 4.6 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SKY/USD | 0.0536 | 77.453 | 75.338 | +7.57% | +0.60% | 0.91x | 13.1 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 61350.9 | 77.067 | 76.306 | +3.04% | +0.12% | 1.02x | 0.0 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | QNT/USD | 147.02 | 74.615 | 74.278 | +5.05% | +0.57% | 0.75x | 4.8 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 73.77 | 72.062 | 66.683 | +1.77% | +0.12% | 1.48x | 1.4 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 11 | HYPE/USD | 70.01 | 67.604 | 75.295 | +3.00% | +0.24% | 0.11x | 1.4 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.96154 | 67.197 | 69.396 | +2.09% | -0.10% | 0.83x | 0.4 | 2026-12-01T11:06:59.391500+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 98.462 | 26.049 | +0.10% | 2.86x |
| 2 | NEAR/USD | 88.285 | 3.2935 | +0.16% | 0.93x |
| 3 | TRUMP/USD | 77.252 | 0.7902 | -0.52% | 2.80x |
| 4 | ETH/USD | 76.318 | 1714.21 | +0.20% | 2.80x |
| 5 | XBT/USD | 76.306 | 61350.9 | +0.12% | 1.02x |
| 6 | SKY/USD | 75.338 | 0.0536 | +0.60% | 0.91x |
| 7 | HYPE/USD | 75.295 | 70.01 | +0.24% | 0.11x |
| 8 | QNT/USD | 74.278 | 147.02 | +0.57% | 0.75x |
| 9 | ADA/USD | 73.356 | 0.151916 | +0.22% | 2.13x |
| 10 | TAO/USD | 72.351 | 188.0511 | +0.17% | 2.56x |
| 11 | XRP/USD | 69.396 | 0.96154 | -0.10% | 0.83x |
| 12 | SOL/USD | 66.683 | 73.77 | +0.12% | 1.48x |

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

- Persisted scans: 2578; predictions: 23132; observations: 1562524.
- Matured sampled outcomes across 1/6/24/48h: 61179; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46632890955 · **Generation:** 2578 · **Legacy run:** 46632890955
**Main quote time:** 2026-12-01T11:07:08.143942+00:00 · **Legacy report time:** 2026-12-01T11:08:03.427171+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.049 | 113.94 | +0.10% | 2.86x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1714.21 | 92.33 | +0.20% | 2.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUMP/USD | 0.7902 | 89.67 | -0.52% | 2.80x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 3.2935 | 88.33 | +0.16% | 0.93x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 5 | TAO/USD | 188.0511 | 88.19 | +0.17% | 2.56x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD ⭐ | 0.151916 | 85.81 | +0.22% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SKY/USD | 0.0536 | 77.45 | +0.60% | 0.91x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD ⭐ | 61350.9 | 77.07 | +0.12% | 1.02x | STRONG 74/100 | HIGH 62/100 | Watch |
| 9 | QNT/USD | 147.02 | 74.62 | +0.57% | 0.75x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 73.77 | 72.06 | +0.12% | 1.48x | STRONG 71/100 | HIGH 55/100 | Watch |
| 11 | HYPE/USD | 70.01 | 67.60 | +0.24% | 0.11x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.96154 | 67.20 | -0.10% | 0.83x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1713.37 | 95.68 | +0.20% | 2.80x | 50020 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 26.006 | 92.72 | +0.10% | 2.86x | 10922 | STRONG 96/100 | HIGH 61/100 | Watch |
| 3 | USELESS/USD | 0.08995 | 90.43 | +2.75% | 11.95x | 3672 | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 61319 | 88.29 | +0.12% | 1.02x | 173758 | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | ADA/USD ⭐ | 0.151806 | 81.47 | +0.22% | 2.13x | 8338 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, ETH/USD, ADA/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
