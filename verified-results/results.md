# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T06:36:38.293771+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46591510281
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 35accb2c062d0a8c2dfa3e99991ccead8f4ad70c (atomic ledger/results publication)
**Ledger generation:** 2551 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.094 | 114.536 | 95.585 | +7.05% | +0.79% | 2.62x | 8.8 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | USELESS/USD | 0.09068 | 83.506 | 76.958 | +8.62% | +0.14% | 1.58x | 10.0 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.1399 | 80.192 | 83.950 | +5.27% | -1.06% | 1.15x | 14.3 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | SENT/USD | 0.026411 | 79.307 | 67.715 | +5.71% | +1.19% | 1.56x | 6.1 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | NEAR/USD | 3.2525 | 75.152 | 78.195 | +3.67% | -0.22% | 0.81x | 4.9 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 72.96 | 73.511 | 58.853 | +0.65% | -0.07% | 6.39x | 1.4 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002914 | 71.791 | 75.771 | +3.96% | -0.51% | 0.86x | 3.4 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SKY/USD | 0.05227 | 66.294 | 65.170 | +4.90% | -0.19% | 1.21x | 11.5 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | ETH/USD | 1694.82 | 65.484 | 68.159 | +1.88% | +0.13% | 0.67x | 0.1 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7844 | 62.956 | 68.326 | +5.19% | +0.76% | 0.08x | 10.2 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | HYPE/USD | 68.88 | 62.522 | 63.646 | +1.34% | +0.10% | 0.84x | 1.5 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.718e-06 | 60.783 | 64.542 | +3.28% | -0.21% | 0.73x | 5.4 | 2026-12-01T06:36:30.192601+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.585 | 26.094 | +0.79% | 2.62x |
| 2 | XTEN/USD | 83.950 | 0.1399 | -1.06% | 1.15x |
| 3 | NEAR/USD | 78.195 | 3.2525 | -0.22% | 0.81x |
| 4 | USELESS/USD | 76.958 | 0.09068 | +0.14% | 1.58x |
| 5 | PUMP/USD | 75.771 | 0.002914 | -0.51% | 0.86x |
| 6 | TRUMP/USD | 68.326 | 0.7844 | +0.76% | 0.08x |
| 7 | ETH/USD | 68.159 | 1694.82 | +0.13% | 0.67x |
| 8 | SENT/USD | 67.715 | 0.026411 | +1.19% | 1.56x |
| 9 | SKY/USD | 65.170 | 0.05227 | -0.19% | 1.21x |
| 10 | PEPE/USD | 64.542 | 3.718e-06 | -0.21% | 0.73x |
| 11 | HYPE/USD | 63.646 | 68.88 | +0.10% | 0.84x |
| 12 | SOL/USD | 58.853 | 72.96 | -0.07% | 6.39x |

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

- Persisted scans: 2551; predictions: 22808; observations: 1546055.
- Matured sampled outcomes across 1/6/24/48h: 60146; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46591510281 · **Generation:** 2551 · **Legacy run:** 46591510281
**Main quote time:** 2026-12-01T06:36:38.293771+00:00 · **Legacy report time:** 2026-12-01T06:37:24.343590+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.094 | 114.54 | +0.79% | 2.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.09068 | 83.51 | +0.14% | 1.58x | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | XTEN/USD | 0.1399 | 80.19 | -1.06% | 1.15x | MODERATE 45/100 | VERY_HIGH 78/100 | Watch |
| 4 | SENT/USD ⭐ | 0.026411 | 79.31 | +1.19% | 1.56x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 5 | NEAR/USD | 3.2525 | 75.15 | -0.22% | 0.81x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 72.96 | 73.51 | -0.07% | 6.39x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD | 0.002914 | 71.79 | -0.51% | 0.86x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | SKY/USD | 0.05227 | 66.29 | -0.19% | 1.21x | WEAK 38/100 | VERY_HIGH 79/100 | Watch |
| 9 | ETH/USD | 1694.82 | 65.48 | +0.13% | 0.67x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRUMP/USD | 0.7844 | 62.96 | +0.76% | 0.08x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 11 | HYPE/USD | 68.88 | 62.52 | +0.10% | 0.84x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 12 | PEPE/USD | 3.718e-06 | 60.78 | -0.21% | 0.73x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.053 | 93.86 | +0.79% | 2.62x | 10795 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.09032 | 76.91 | +0.14% | 1.58x | 3256 | STRONG 78/100 | HIGH 61/100 | Watch |
| 3 | SENT/USD ⭐ | 0.026413 | 76.30 | +1.19% | 1.56x | 3896 | STRONG 93/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** VVV/USD, USELESS/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
