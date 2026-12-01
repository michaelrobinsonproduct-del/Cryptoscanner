# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T10:57:07.551801+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46631249243
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 68a02c33bb1a7223a43d17d4ef38cc4e757d3ede (atomic ledger/results publication)
**Ledger generation:** 2577 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.038 | 108.198 | 96.343 | +6.82% | +0.20% | 2.09x | 7.3 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2825 | 99.626 | 85.979 | +4.62% | -0.27% | 2.55x | 2.7 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1708.8 | 89.596 | 74.042 | +2.72% | +0.11% | 2.92x | 0.1 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 61198.6 | 88.269 | 74.516 | +2.79% | +0.11% | 2.32x | 0.0 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ADA/USD | 0.151513 | 87.389 | 71.444 | +2.95% | +0.19% | 2.70x | 4.4 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SKY/USD | 0.05354 | 84.222 | 79.107 | +7.45% | -0.09% | 1.56x | 5.6 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TAO/USD | 187.3551 | 75.013 | 70.039 | +2.53% | +0.23% | 1.38x | 5.3 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.96014 | 71.710 | 68.407 | +1.94% | +0.17% | 1.24x | 0.3 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SOL/USD | 73.6 | 68.686 | 65.040 | +1.53% | +0.29% | 1.22x | 1.4 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 69.8 | 66.789 | 73.130 | +2.69% | +0.53% | 0.10x | 1.4 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 9.30092 | 66.603 | 61.939 | +1.10% | -0.12% | 1.53x | 1.5 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 12 | QNT/USD | 146.46 | 66.413 | 70.387 | +4.65% | +0.40% | 0.40x | 6.8 | 2026-12-01T10:57:01.669939+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.343 | 26.038 | +0.20% | 2.09x |
| 2 | NEAR/USD | 85.979 | 3.2825 | -0.27% | 2.55x |
| 3 | SKY/USD | 79.107 | 0.05354 | -0.09% | 1.56x |
| 4 | XBT/USD | 74.516 | 61198.6 | +0.11% | 2.32x |
| 5 | ETH/USD | 74.042 | 1708.8 | +0.11% | 2.92x |
| 6 | HYPE/USD | 73.130 | 69.8 | +0.53% | 0.10x |
| 7 | ADA/USD | 71.444 | 0.151513 | +0.19% | 2.70x |
| 8 | QNT/USD | 70.387 | 146.46 | +0.40% | 0.40x |
| 9 | TAO/USD | 70.039 | 187.3551 | +0.23% | 1.38x |
| 10 | XRP/USD | 68.407 | 0.96014 | +0.17% | 1.24x |
| 11 | SOL/USD | 65.040 | 73.6 | +0.29% | 1.22x |
| 12 | LINK/USD | 61.939 | 9.30092 | -0.12% | 1.53x |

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

- Persisted scans: 2577; predictions: 23120; observations: 1561914.
- Matured sampled outcomes across 1/6/24/48h: 61141; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 203 (sampled only; not a success-rate estimate).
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

**Writer:** 46631249243 · **Generation:** 2577 · **Legacy run:** 46631249243
**Main quote time:** 2026-12-01T10:57:07.551801+00:00 · **Legacy report time:** 2026-12-01T10:57:57.570990+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.038 | 108.20 | +0.20% | 2.09x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 3.2825 | 99.63 | -0.27% | 2.55x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD ⭐ | 1708.8 | 89.60 | +0.11% | 2.92x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 61198.6 | 88.27 | +0.11% | 2.32x | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | ADA/USD ⭐ | 0.151513 | 87.39 | +0.19% | 2.70x | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | SKY/USD | 0.05354 | 84.22 | -0.09% | 1.56x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | TAO/USD ⭐ | 187.3551 | 75.01 | +0.23% | 1.38x | STRONG 93/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD ⭐ | 0.96014 | 71.71 | +0.17% | 1.24x | STRONG 71/100 | HIGH 62/100 | Watch |
| 9 | SOL/USD | 73.6 | 68.69 | +0.29% | 1.22x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 69.8 | 66.79 | +0.53% | 0.10x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 9.30092 | 66.60 | -0.12% | 1.53x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 12 | QNT/USD | 146.46 | 66.41 | +0.40% | 0.40x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1710.46 | 93.77 | +0.11% | 2.92x | 49737 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 61245.9 | 92.00 | +0.11% | 2.32x | 173046 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 25.981 | 91.85 | +0.20% | 2.09x | 10898 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XTEN/USD | 0.1492 | 91.08 | +0.69% | 1.59x | 16457 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.151542 | 84.93 | +0.19% | 2.70x | 8247 | STRONG 97/100 | HIGH 55/100 | Watch |
| 6 | USELESS/USD | 0.08729 | 84.03 | +0.65% | 4.98x | 3352 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 7 | TRUMP/USD | 0.7861 | 83.53 | +1.05% | 1.83x | 6546 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 8 | TAO/USD ⭐ | 187.3551 | 77.87 | +0.23% | 1.38x | 6715 | STRONG 94/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD ⭐ | 0.9607 | 77.25 | +0.17% | 1.24x | 21623 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, ETH/USD, XBT/USD, ADA/USD, TAO/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
