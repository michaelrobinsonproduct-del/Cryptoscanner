# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T14:37:45.085991+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46668960491
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 3af5b25897f8a8c6fc9b91d5406323263b3f8de8 (atomic ledger/results publication)
**Ledger generation:** 2599 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8232 | 88.184 | 79.936 | +10.39% | +0.83% | 1.41x | 11.0 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1076 | 85.693 | 70.693 | +3.66% | +0.00% | 2.87x | 9.3 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | WLFI/USD | 0.01423 | 85.014 | 62.406 | +8.79% | +1.52% | 3.08x | 35.1 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | SKY/USD | 0.05325 | 78.038 | 77.075 | +6.86% | -0.19% | 1.19x | 7.5 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | NEAR/USD | 3.199 | 76.343 | 68.565 | +1.96% | -0.13% | 1.84x | 0.3 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 25.138 | 75.706 | 71.922 | +3.13% | -0.70% | 1.73x | 10.0 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 60231.4 | 70.973 | 62.239 | +1.16% | +0.25% | 1.75x | 1.8 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | HYPE/USD | 69.82 | 69.349 | 71.903 | +2.72% | +0.20% | 0.65x | 4.3 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1688.24 | 66.492 | 63.701 | +1.49% | +0.06% | 1.25x | 3.4 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.945 | 64.211 | 56.994 | +0.33% | -0.01% | 1.73x | 0.6 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.07721 | 63.940 | 64.145 | +10.24% | -0.23% | 1.10x | 26.1 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | WEAK 32/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | SOL/USD | 72.72 | 62.944 | 55.846 | +0.32% | +0.16% | 1.63x | 2.8 | 2026-12-01T14:37:38.427761+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 79.936 | 0.8232 | +0.83% | 1.41x |
| 2 | SKY/USD | 77.075 | 0.05325 | -0.19% | 1.19x |
| 3 | VVV/USD | 71.922 | 25.138 | -0.70% | 1.73x |
| 4 | HYPE/USD | 71.903 | 69.82 | +0.20% | 0.65x |
| 5 | ENA/USD | 70.693 | 0.1076 | +0.00% | 2.87x |
| 6 | NEAR/USD | 68.565 | 3.199 | -0.13% | 1.84x |
| 7 | SYRUP/USD | 64.145 | 0.07721 | -0.23% | 1.10x |
| 8 | ETH/USD | 63.701 | 1688.24 | +0.06% | 1.25x |
| 9 | WLFI/USD | 62.406 | 0.01423 | +1.52% | 3.08x |
| 10 | XBT/USD | 62.239 | 60231.4 | +0.25% | 1.75x |
| 11 | XRP/USD | 56.994 | 0.945 | -0.01% | 1.73x |
| 12 | SOL/USD | 55.846 | 72.72 | +0.16% | 1.63x |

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

- Persisted scans: 2599; predictions: 23384; observations: 1575334.
- Matured sampled outcomes across 1/6/24/48h: 62052; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46668960491 · **Generation:** 2599 · **Legacy run:** 46668960491
**Main quote time:** 2026-12-01T14:37:45.085991+00:00 · **Legacy report time:** 2026-12-01T14:38:48.877259+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8232 | 88.18 | +0.83% | 1.41x | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD | 0.1076 | 85.69 | +0.00% | 2.87x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | WLFI/USD ⭐ | 0.01423 | 85.01 | +1.52% | 3.08x | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 4 | SKY/USD | 0.05325 | 78.04 | -0.19% | 1.19x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 5 | NEAR/USD | 3.199 | 76.34 | -0.13% | 1.84x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 25.138 | 75.71 | -0.70% | 1.73x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD ⭐ | 60231.4 | 70.97 | +0.25% | 1.75x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 8 | HYPE/USD | 69.82 | 69.35 | +0.20% | 0.65x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD ⭐ | 1688.24 | 66.49 | +0.06% | 1.25x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.945 | 64.21 | -0.01% | 1.73x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | SYRUP/USD | 0.07721 | 63.94 | -0.23% | 1.10x | WEAK 32/100 | EXTREME 85/100 | Do nothing |
| 12 | SOL/USD | 72.72 | 62.94 | +0.16% | 1.63x | MODERATE 66/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.09345 | 85.81 | +0.82% | 9.15x | 4373 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | WLFI/USD ⭐ | 0.01447 | 85.62 | +1.52% | 3.08x | 4430 | STRONG 93/100 | VERY_HIGH 82/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8238 | 80.38 | +0.83% | 1.41x | 8154 | STRONG 90/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD ⭐ | 1688.11 | 70.83 | +0.06% | 1.25x | 49885 | STRONG 70/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD ⭐ | 60208 | 66.19 | +0.25% | 1.75x | 176164 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, WLFI/USD, XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
