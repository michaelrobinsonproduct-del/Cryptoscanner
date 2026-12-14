# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T13:02:00.714276+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49291839298
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8e52cb3da489bdf7fa798bea0766a9258eb38e03 (atomic ledger/results publication)
**Ledger generation:** 4111 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0073 | 79.033 | 77.238 | +7.99% | +0.97% | 0.70x | 13.7 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8105 | 67.844 | 73.010 | +10.62% | +0.10% | 0.43x | 11.1 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0114 | 60.846 | 46.381 | +1.41% | -0.11% | 2.61x | 4.5 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 152.0045 | 59.386 | 61.020 | +2.52% | +0.02% | 0.82x | 8.8 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CAP/USD | 0.130391 | 58.493 | 43.283 | +1.82% | +0.04% | 6.65x | 5.2 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.0944 | 58.291 | 46.123 | +1.56% | -0.57% | 10.07x | 10.6 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TIA/USD | 0.242 | 52.708 | 48.160 | +2.85% | -0.29% | 1.60x | 8.3 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | MODERATE 46/100 | HIGH 66/100 | Watch | WATCH |
| 8 | HYPE/USD | 61.66 | 47.144 | 56.581 | +0.34% | -0.66% | 0.39x | 1.6 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ENA/USD | 0.1033 | 46.849 | 52.376 | +2.58% | +0.87% | 0.01x | 9.7 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.277805 | 41.853 | 38.993 | +0.58% | -0.10% | 1.34x | 0.6 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 11 | CC/USD | 0.07163 | 41.745 | 44.682 | +2.14% | +0.10% | 0.66x | 7.0 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04748 | 36.328 | 34.407 | +0.57% | +0.06% | 1.16x | 4.2 | 2026-12-14T13:01:53.769972+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.238 | 0.0073 | +0.97% | 0.70x |
| 2 | TRUMP/USD | 73.010 | 0.8105 | +0.10% | 0.43x |
| 3 | TAO/USD | 61.020 | 152.0045 | +0.02% | 0.82x |
| 4 | HYPE/USD | 56.581 | 61.66 | -0.66% | 0.39x |
| 5 | ENA/USD | 52.376 | 0.1033 | +0.87% | 0.01x |
| 6 | TIA/USD | 48.160 | 0.242 | -0.29% | 1.60x |
| 7 | UNI/USD | 46.381 | 4.0114 | -0.11% | 2.61x |
| 8 | ALGO/USD | 46.123 | 0.0944 | -0.57% | 10.07x |
| 9 | CC/USD | 44.682 | 0.07163 | +0.10% | 0.66x |
| 10 | CAP/USD | 43.283 | 0.130391 | +0.04% | 6.65x |
| 11 | TRX/USD | 38.993 | 0.277805 | -0.10% | 1.34x |
| 12 | HBAR/USD | 34.407 | 0.04748 | +0.06% | 1.16x |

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

- Persisted scans: 4111; predictions: 39505; observations: 2487178.
- Matured sampled outcomes across 1/6/24/48h: 117214; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49291839298 · **Generation:** 4111 · **Legacy run:** 49291839298
**Main quote time:** 2026-12-14T13:02:00.714276+00:00 · **Legacy report time:** 2026-12-14T13:02:47.600604+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0073 | 79.03 | +0.97% | 0.70x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 2 | TRUMP/USD | 0.8105 | 67.84 | +0.10% | 0.43x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 3 | UNI/USD | 4.0114 | 60.85 | -0.11% | 2.61x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 152.0045 | 59.39 | +0.02% | 0.82x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 5 | CAP/USD | 0.130391 | 58.49 | +0.04% | 6.65x | STRONG 74/100 | HIGH 60/100 | Watch |
| 6 | ALGO/USD | 0.0944 | 58.29 | -0.57% | 10.07x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 7 | TIA/USD | 0.242 | 52.71 | -0.29% | 1.60x | MODERATE 46/100 | HIGH 66/100 | Watch |
| 8 | HYPE/USD | 61.66 | 47.14 | -0.66% | 0.39x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ENA/USD | 0.1033 | 46.85 | +0.87% | 0.01x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.277805 | 41.85 | -0.10% | 1.34x | WEAK 41/100 | HIGH 66/100 | Watch |
| 11 | CC/USD | 0.07163 | 41.74 | +0.10% | 0.66x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |
| 12 | HBAR/USD | 0.04748 | 36.33 | +0.06% | 1.16x | WEAK 43/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
