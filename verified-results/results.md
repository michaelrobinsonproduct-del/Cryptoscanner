# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T16:47:33.452791+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47674875609
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ccb5a5f52da895cae3cbe07ac8f69c028d7a9e9d (atomic ledger/results publication)
**Ledger generation:** 3270 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5985 | 114.077 | 97.490 | +6.68% | +0.32% | 3.63x | 5.0 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.9942 | 111.155 | 96.388 | +6.29% | -0.05% | 3.87x | 5.3 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0491 | 109.767 | 96.597 | +8.13% | -0.37% | 3.94x | 5.2 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 158.3279 | 108.264 | 96.469 | +9.85% | +0.35% | 2.01x | 7.1 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0493284 | 101.057 | 96.532 | +10.87% | +0.31% | 1.30x | 6.9 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 62.4 | 100.391 | 98.397 | +10.34% | +0.06% | 1.17x | 3.2 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1452.38 | 99.192 | 98.760 | +9.38% | -0.00% | 1.05x | 2.5 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 46641.4 | 98.799 | 99.989 | +8.40% | -0.09% | 0.92x | 0.0 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.7815 | 98.246 | 95.201 | +6.03% | +0.11% | 1.25x | 4.0 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BNB/USD | 460.16 | 97.211 | 87.039 | +8.34% | +0.10% | 1.97x | 5.0 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 11 | HYPE/USD | 61.97 | 95.339 | 92.810 | +5.52% | -0.23% | 1.37x | 1.6 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ADA/USD | 0.129942 | 94.889 | 97.651 | +6.46% | +0.26% | 0.60x | 4.7 | 2026-12-06T16:47:25.342091+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46641.4 | -0.09% | 0.92x |
| 2 | ETH/USD | 98.760 | 1452.38 | -0.00% | 1.05x |
| 3 | SOL/USD | 98.397 | 62.4 | +0.06% | 1.17x |
| 4 | ADA/USD | 97.651 | 0.129942 | +0.26% | 0.60x |
| 5 | SUI/USD | 97.490 | 0.5985 | +0.32% | 3.63x |
| 6 | UNI/USD | 96.597 | 4.0491 | -0.37% | 3.94x |
| 7 | XDG/USD | 96.532 | 0.0493284 | +0.31% | 1.30x |
| 8 | TAO/USD | 96.469 | 158.3279 | +0.35% | 2.01x |
| 9 | NEAR/USD | 96.388 | 2.9942 | -0.05% | 3.87x |
| 10 | XRP/USD | 95.201 | 0.7815 | +0.11% | 1.25x |
| 11 | HYPE/USD | 92.810 | 61.97 | -0.23% | 1.37x |
| 12 | BNB/USD | 87.039 | 460.16 | +0.10% | 1.97x |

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

- Persisted scans: 3270; predictions: 30201; observations: 1983236.
- Matured sampled outcomes across 1/6/24/48h: 84835; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 560 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47674875609 · **Generation:** 3270 · **Legacy run:** 47674875609
**Main quote time:** 2026-12-06T16:47:33.452791+00:00 · **Legacy report time:** 2026-12-06T16:48:01.804242+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5985 | 114.08 | +0.32% | 3.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.9942 | 111.15 | -0.05% | 3.87x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | UNI/USD | 4.0491 | 109.77 | -0.37% | 3.94x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 158.3279 | 108.26 | +0.35% | 2.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0493284 | 101.06 | +0.31% | 1.30x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD ⭐ | 62.4 | 100.39 | +0.06% | 1.17x | STRONG 85/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1452.38 | 99.19 | -0.00% | 1.05x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 46641.4 | 98.80 | -0.09% | 0.92x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD ⭐ | 0.7815 | 98.25 | +0.11% | 1.25x | STRONG 84/100 | HIGH 62/100 | Watch |
| 10 | BNB/USD ⭐ | 460.16 | 97.21 | +0.10% | 1.97x | STRONG 94/100 | HIGH 55/100 | Watch |
| 11 | HYPE/USD | 61.97 | 95.34 | -0.23% | 1.37x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 12 | ADA/USD | 0.129942 | 94.89 | +0.26% | 0.60x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0492236 | 100.00 | +0.31% | 1.30x | 19616 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5972 | 98.90 | +0.32% | 3.63x | 16092 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.78021 | 98.51 | +0.11% | 1.25x | 54370 | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 62.3 | 94.44 | +0.06% | 1.17x | 63571 | STRONG 82/100 | HIGH 62/100 | Watch |
| 5 | BNB/USD ⭐ | 459.88 | 90.05 | +0.10% | 1.97x | 8863 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, XDG/USD, SOL/USD, XRP/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
