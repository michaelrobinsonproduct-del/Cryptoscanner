# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T07:49:32.079370+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46376064770
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d763cec385ef7c23921616f14bc22ed970b7904c (atomic ledger/results publication)
**Ledger generation:** 2416 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.87 | 76.283 | 64.771 | +1.50% | -0.70% | 11.38x | 1.5 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9955 | 74.411 | 62.806 | +1.40% | -0.68% | 67.47x | 4.0 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.94239 | 71.732 | 58.198 | +0.49% | -0.29% | 3.43x | 0.5 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 761.22 | 61.996 | 63.497 | +1.44% | -0.59% | 1.14x | 3.2 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XMR/USD | 409.37 | 61.940 | 55.600 | +0.40% | +0.03% | 1.62x | 4.4 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 71.59 | 60.317 | 56.952 | +0.38% | -0.42% | 1.55x | 1.4 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0578311 | 56.227 | 58.524 | +0.69% | -0.29% | 0.91x | 1.1 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1662.4 | 53.183 | 58.295 | +0.48% | -0.32% | 0.65x | 0.1 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.535e-06 | 52.594 | 54.857 | +1.84% | -0.45% | 1.00x | 5.7 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | UNI/USD | 4.6679 | 50.847 | 38.303 | +0.42% | -0.49% | 61.98x | 4.3 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SPACE/USD | 0.005572 | 47.144 | 47.019 | +2.96% | +0.72% | 0.65x | 10.8 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | POL/USD | 0.07584 | 47.023 | 32.945 | +0.46% | -0.18% | 20.78x | 4.0 | 2026-11-30T07:49:25.231202+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 64.771 | 66.87 | -0.70% | 11.38x |
| 2 | ZEC/USD | 63.497 | 761.22 | -0.59% | 1.14x |
| 3 | NEAR/USD | 62.806 | 2.9955 | -0.68% | 67.47x |
| 4 | XDG/USD | 58.524 | 0.0578311 | -0.29% | 0.91x |
| 5 | ETH/USD | 58.295 | 1662.4 | -0.32% | 0.65x |
| 6 | XRP/USD | 58.198 | 0.94239 | -0.29% | 3.43x |
| 7 | SOL/USD | 56.952 | 71.59 | -0.42% | 1.55x |
| 8 | XMR/USD | 55.600 | 409.37 | +0.03% | 1.62x |
| 9 | PEPE/USD | 54.857 | 3.535e-06 | -0.45% | 1.00x |
| 10 | SPACE/USD | 47.019 | 0.005572 | +0.72% | 0.65x |
| 11 | UNI/USD | 38.303 | 4.6679 | -0.49% | 61.98x |
| 12 | POL/USD | 32.945 | 0.07584 | -0.18% | 20.78x |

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

- Persisted scans: 2416; predictions: 21339; observations: 1463756.
- Matured sampled outcomes across 1/6/24/48h: 55020; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 183 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46376064770 · **Generation:** 2416 · **Legacy run:** 46376064770
**Main quote time:** 2026-11-30T07:49:32.079370+00:00 · **Legacy report time:** 2026-11-30T07:50:35.814858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.87 | 76.28 | -0.70% | 11.38x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.9955 | 74.41 | -0.68% | 67.47x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD ⭐ | 0.94239 | 71.73 | -0.29% | 3.43x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 761.22 | 62.00 | -0.59% | 1.14x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | XMR/USD | 409.37 | 61.94 | +0.03% | 1.62x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 71.59 | 60.32 | -0.42% | 1.55x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 7 | XDG/USD | 0.0578311 | 56.23 | -0.29% | 0.91x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | ETH/USD | 1662.4 | 53.18 | -0.32% | 0.65x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEPE/USD | 3.535e-06 | 52.59 | -0.45% | 1.00x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 10 | UNI/USD | 4.6679 | 50.85 | -0.49% | 61.98x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | SPACE/USD | 0.005572 | 47.14 | +0.72% | 0.65x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 12 | POL/USD | 0.07584 | 47.02 | -0.18% | 20.78x | MODERATE 54/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9978 | 77.35 | +0.09% | 13.41x | 13791 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.94257 | 64.54 | +0.09% | 3.55x | 21826 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
