# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T22:54:35.912739+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49667292824
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0a5d10e5048a687ae1261061a61c2995cecddc3e (atomic ledger/results publication)
**Ledger generation:** 4305 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10098 | 106.629 | 94.547 | +10.97% | +0.47% | 1.97x | 10.9 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | DRV/USD | 0.3082 | 86.885 | 76.731 | +8.10% | +0.00% | 2.01x | 0.3 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 3 | VVV/USD | 23.325 | 86.099 | 90.204 | +8.39% | +0.44% | 0.37x | 6.9 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.32 | 76.650 | 69.481 | +2.30% | -0.21% | 1.82x | 3.2 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 7.03896 | 72.309 | 68.418 | +2.16% | +0.37% | 1.21x | 2.8 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 6 | FARTCOIN/USD | 0.05866 | 71.175 | 79.984 | +7.61% | -0.26% | 0.25x | 8.5 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | VELO/USD | 0.002 | 67.097 | 66.580 | +10.80% | -0.20% | 1.15x | 20.0 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.6206 | 66.814 | 69.736 | +11.44% | -0.48% | 0.95x | 23.5 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1401.17 | 65.850 | 63.874 | +1.27% | +0.23% | 1.08x | 0.1 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.194 | 64.629 | 71.789 | +10.25% | +0.37% | 0.10x | 13.7 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | BNB/USD | 435.9 | 63.793 | 54.541 | +0.25% | +0.16% | 1.84x | 1.8 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.3427 | 63.300 | 66.373 | +2.05% | +0.33% | 0.53x | 6.0 | 2026-12-15T22:54:28.017639+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.547 | 0.10098 | +0.47% | 1.97x |
| 2 | VVV/USD | 90.204 | 23.325 | +0.44% | 0.37x |
| 3 | FARTCOIN/USD | 79.984 | 0.05866 | -0.26% | 0.25x |
| 4 | DRV/USD | 76.731 | 0.3082 | +0.00% | 2.01x |
| 5 | LIGHTER/USD | 71.789 | 2.194 | +0.37% | 0.10x |
| 6 | PEARL/USD | 69.736 | 1.6206 | -0.48% | 0.95x |
| 7 | HYPE/USD | 69.481 | 62.32 | -0.21% | 1.82x |
| 8 | LINK/USD | 68.418 | 7.03896 | +0.37% | 1.21x |
| 9 | VELO/USD | 66.580 | 0.002 | -0.20% | 1.15x |
| 10 | NEAR/USD | 66.373 | 2.3427 | +0.33% | 0.53x |
| 11 | ETH/USD | 63.874 | 1401.17 | +0.23% | 1.08x |
| 12 | BNB/USD | 54.541 | 435.9 | +0.16% | 1.84x |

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

- Persisted scans: 4305; predictions: 41572; observations: 2603207.
- Matured sampled outcomes across 1/6/24/48h: 122801; gap abstentions: 38558. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49667292824 · **Generation:** 4305 · **Legacy run:** 49667292824
**Main quote time:** 2026-12-15T22:54:35.912739+00:00 · **Legacy report time:** 2026-12-15T22:55:02.130472+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10098 | 106.63 | +0.47% | 1.97x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | DRV/USD | 0.3082 | 86.89 | +0.00% | 2.01x | STRONG 88/100 | HIGH 60/100 | Watch |
| 3 | VVV/USD | 23.325 | 86.10 | +0.44% | 0.37x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD | 62.32 | 76.65 | -0.21% | 1.82x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 7.03896 | 72.31 | +0.37% | 1.21x | STRONG 71/100 | HIGH 62/100 | Watch |
| 6 | FARTCOIN/USD | 0.05866 | 71.17 | -0.26% | 0.25x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | VELO/USD | 0.002 | 67.10 | -0.20% | 1.15x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 8 | PEARL/USD | 1.6206 | 66.81 | -0.48% | 0.95x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 9 | ETH/USD | 1401.17 | 65.85 | +0.23% | 1.08x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | LIGHTER/USD | 2.194 | 64.63 | +0.37% | 0.10x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 11 | BNB/USD | 435.9 | 63.79 | +0.16% | 1.84x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 12 | NEAR/USD | 2.3427 | 63.30 | +0.33% | 0.53x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10116 | 90.30 | +0.47% | 1.97x | 13123 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
