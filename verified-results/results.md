# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T20:34:51.367902+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52833916194
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c432a4a35133e033024b47a61c7b04fdc320c548 (atomic ledger/results publication)
**Ledger generation:** 5980 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LIGHTER/USD | 2.389 | 100.532 | 85.323 | +8.64% | +0.04% | 2.84x | 4.2 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 953.67 | 95.306 | 98.060 | +10.27% | +0.86% | 0.30x | 3.9 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5095 | 90.101 | 95.816 | +10.09% | -0.31% | 0.58x | 8.4 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CC/USD | 0.09332 | 88.908 | 83.690 | +4.17% | -0.65% | 1.85x | 1.1 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | UNI/USD | 4.7559 | 85.559 | 90.453 | +5.38% | +0.16% | 0.43x | 4.4 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11749 | 75.978 | 73.605 | +3.39% | +0.84% | 0.82x | 10.2 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1562.41 | 72.876 | 66.916 | +1.71% | +0.12% | 1.53x | 0.1 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04228 | 71.984 | 77.850 | +3.60% | +0.10% | 0.37x | 4.7 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 48305.9 | 54.305 | 59.113 | +0.59% | -0.07% | 0.56x | 0.0 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | AAVE/USD | 92.53 | 51.931 | 55.884 | +2.15% | +0.25% | 0.48x | 3.2 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5228 | 33.072 | 41.587 | +0.87% | +0.06% | 0.12x | 1.9 | 2026-12-30T20:34:42.940267+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.060 | 953.67 | +0.86% | 0.30x |
| 2 | NEAR/USD | 95.816 | 2.5095 | -0.31% | 0.58x |
| 3 | UNI/USD | 90.453 | 4.7559 | +0.16% | 0.43x |
| 4 | LIGHTER/USD | 85.323 | 2.389 | +0.04% | 2.84x |
| 5 | CC/USD | 83.690 | 0.09332 | -0.65% | 1.85x |
| 6 | NIGHT/USD | 77.850 | 0.04228 | +0.10% | 0.37x |
| 7 | ALGO/USD | 73.605 | 0.11749 | +0.84% | 0.82x |
| 8 | ETH/USD | 66.916 | 1562.41 | +0.12% | 1.53x |
| 9 | XBT/USD | 59.113 | 48305.9 | -0.07% | 0.56x |
| 10 | AAVE/USD | 55.884 | 92.53 | +0.25% | 0.48x |
| 11 | DOT/USD | 41.587 | 0.5228 | +0.06% | 0.12x |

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

- Persisted scans: 5980; predictions: 57788; observations: 3611419.
- Matured sampled outcomes across 1/6/24/48h: 176537; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1178 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52833916194 · **Generation:** 5980 · **Legacy run:** 52833916194
**Main quote time:** 2026-12-30T20:34:51.367902+00:00 · **Legacy report time:** 2026-12-30T20:35:26.240295+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD | 2.389 | 100.53 | +0.04% | 2.84x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 953.67 | 95.31 | +0.86% | 0.30x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD | 2.5095 | 90.10 | -0.31% | 0.58x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | CC/USD | 0.09332 | 88.91 | -0.65% | 1.85x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | UNI/USD | 4.7559 | 85.56 | +0.16% | 0.43x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 6 | ALGO/USD ⭐ | 0.11749 | 75.98 | +0.84% | 0.82x | STRONG 73/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1562.41 | 72.88 | +0.12% | 1.53x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | NIGHT/USD | 0.04228 | 71.98 | +0.10% | 0.37x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 48305.9 | 54.31 | -0.07% | 0.56x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | AAVE/USD | 92.53 | 51.93 | +0.25% | 0.48x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5228 | 33.07 | +0.06% | 0.12x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11755 | 85.96 | +1.24% | 1.99x | 12727 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.1215 | 78.92 | +0.33% | 1.63x | 4218 | STRONG 79/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
