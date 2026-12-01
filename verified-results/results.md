# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T14:27:24.914886+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46667032690
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 637a72474ab06646e5b46883d2b400073fe80602 (atomic ledger/results publication)
**Ledger generation:** 2598 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.5 | 100.220 | 79.637 | +3.72% | +1.12% | 28.36x | 2.8 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.225 | 87.625 | 73.281 | +2.79% | +0.42% | 2.22x | 2.5 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.1084 | 83.329 | 76.170 | +4.43% | +0.00% | 1.72x | 9.2 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.01407 | 83.170 | 69.137 | +7.57% | +2.33% | 1.24x | 21.4 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | ETH/USD | 1694.4 | 78.261 | 67.982 | +1.86% | +0.18% | 1.94x | 0.1 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8291 | 76.278 | 79.961 | +11.18% | -0.44% | 0.85x | 10.9 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | SKY/USD | 0.0532 | 72.882 | 78.695 | +6.76% | -0.45% | 0.64x | 5.6 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | VVV/USD | 25.271 | 72.490 | 76.763 | +3.68% | -0.52% | 0.83x | 7.9 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SOL/USD | 72.99 | 71.194 | 59.143 | +0.69% | +0.21% | 2.10x | 1.4 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SYRUP/USD | 0.07719 | 68.180 | 63.581 | +10.21% | +0.98% | 0.97x | 27.2 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | XBT/USD | 60450 | 67.499 | 65.714 | +1.53% | +0.18% | 1.09x | 0.0 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 12 | BNB/USD | 560.25 | 59.640 | 44.337 | +1.18% | +0.06% | 3.02x | 1.4 | 2026-12-01T14:27:18.241777+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 79.961 | 0.8291 | -0.44% | 0.85x |
| 2 | HYPE/USD | 79.637 | 70.5 | +1.12% | 28.36x |
| 3 | SKY/USD | 78.695 | 0.0532 | -0.45% | 0.64x |
| 4 | VVV/USD | 76.763 | 25.271 | -0.52% | 0.83x |
| 5 | ENA/USD | 76.170 | 0.1084 | +0.00% | 1.72x |
| 6 | NEAR/USD | 73.281 | 3.225 | +0.42% | 2.22x |
| 7 | WLFI/USD | 69.137 | 0.01407 | +2.33% | 1.24x |
| 8 | ETH/USD | 67.982 | 1694.4 | +0.18% | 1.94x |
| 9 | XBT/USD | 65.714 | 60450 | +0.18% | 1.09x |
| 10 | SYRUP/USD | 63.581 | 0.07719 | +0.98% | 0.97x |
| 11 | SOL/USD | 59.143 | 72.99 | +0.21% | 2.10x |
| 12 | BNB/USD | 44.337 | 560.25 | +0.06% | 3.02x |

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

- Persisted scans: 2598; predictions: 23372; observations: 1574724.
- Matured sampled outcomes across 1/6/24/48h: 62004; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46667032690 · **Generation:** 2598 · **Legacy run:** 46667032690
**Main quote time:** 2026-12-01T14:27:24.914886+00:00 · **Legacy report time:** 2026-12-01T14:28:24.822357+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.5 | 100.22 | +1.12% | 28.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.225 | 87.63 | +0.42% | 2.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD | 0.1084 | 83.33 | +0.00% | 1.72x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | WLFI/USD ⭐ | 0.01407 | 83.17 | +2.33% | 1.24x | STRONG 77/100 | VERY_HIGH 79/100 | Watch |
| 5 | ETH/USD ⭐ | 1694.4 | 78.26 | +0.18% | 1.94x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | TRUMP/USD | 0.8291 | 76.28 | -0.44% | 0.85x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 7 | SKY/USD | 0.0532 | 72.88 | -0.45% | 0.64x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 8 | VVV/USD | 25.271 | 72.49 | -0.52% | 0.83x | WEAK 41/100 | HIGH 68/100 | Watch |
| 9 | SOL/USD | 72.99 | 71.19 | +0.21% | 2.10x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 10 | SYRUP/USD | 0.07719 | 68.18 | +0.98% | 0.97x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 11 | XBT/USD ⭐ | 60450 | 67.50 | +0.18% | 1.09x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 12 | BNB/USD | 560.25 | 59.64 | +0.06% | 3.02x | STRONG 75/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.58 | 100.00 | +1.12% | 28.36x | 23312 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.2335 | 88.07 | +0.42% | 2.22x | 17968 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | USELESS/USD | 0.09563 | 85.01 | +0.60% | 6.10x | 4253 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 4 | WLFI/USD ⭐ | 0.01394 | 80.81 | +2.33% | 1.24x | 4303 | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 5 | ETH/USD ⭐ | 1695.53 | 78.11 | +0.18% | 1.94x | 49738 | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD | 0.149704 | 68.07 | +0.07% | 1.70x | 8116 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 7 | QNT/USD | 144.15 | 67.92 | +0.21% | 1.71x | 5681 | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD ⭐ | 60401.3 | 66.22 | +0.18% | 1.09x | 175154 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, NEAR/USD, WLFI/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
