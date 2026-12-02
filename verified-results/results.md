# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T01:02:44.087631+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46783536375
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 822eb452d131fde3504e238f5928fc0bb5da3aeb (atomic ledger/results publication)
**Ledger generation:** 2661 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.01488 | 83.115 | 59.524 | +4.57% | +1.72% | 4.81x | 20.2 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.8455 | 69.911 | 68.290 | +2.66% | +0.44% | 0.94x | 10.6 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 390.48 | 66.487 | 58.526 | +0.60% | +0.39% | 1.60x | 1.3 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 42.98 | 47.922 | 49.825 | +0.37% | -0.02% | 0.82x | 4.7 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | DRV/USD | 0.42502 | 46.353 | 40.392 | +1.84% | +2.24% | 0.48x | 24.1 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | AKE/USD | 0.00093757 | 41.199 | 22.350 | +0.66% | +0.77% | 4.87x | 34.4 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | SKY/USD | 0.05101 | 35.409 | 34.749 | +0.45% | -0.16% | 1.14x | 7.8 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | MON/USD | 0.00866 | 26.961 | 28.280 | +0.46% | +0.93% | 0.40x | 23.1 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | BILL/USD | 0.004292 | 24.752 | 26.277 | +0.66% | -0.78% | 1.24x | 18.6 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | WEAK 17/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | STRK/USD | 0.02753 | 22.627 | 28.980 | +1.10% | +0.15% | 0.29x | 21.8 | 2026-12-02T01:02:38.821305+00:00 | Not calibrated | WEAK 21/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 68.290 | 0.8455 | +0.44% | 0.94x |
| 2 | WLFI/USD | 59.524 | 0.01488 | +1.72% | 4.81x |
| 3 | XMR/USD | 58.526 | 390.48 | +0.39% | 1.60x |
| 4 | LTC/USD | 49.825 | 42.98 | -0.02% | 0.82x |
| 5 | DRV/USD | 40.392 | 0.42502 | +2.24% | 0.48x |
| 6 | SKY/USD | 34.749 | 0.05101 | -0.16% | 1.14x |
| 7 | STRK/USD | 28.980 | 0.02753 | +0.15% | 0.29x |
| 8 | MON/USD | 28.280 | 0.00866 | +0.93% | 0.40x |
| 9 | BILL/USD | 26.277 | 0.004292 | -0.78% | 1.24x |
| 10 | AKE/USD | 22.350 | 0.00093757 | +0.77% | 4.87x |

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

- Persisted scans: 2661; predictions: 24101; observations: 1613207.
- Matured sampled outcomes across 1/6/24/48h: 64919; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 261 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46783536375 · **Generation:** 2661 · **Legacy run:** 46783536375
**Main quote time:** 2026-12-02T01:02:44.087631+00:00 · **Legacy report time:** 2026-12-02T01:03:42.117779+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01488 | 83.12 | +1.72% | 4.81x | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 2 | TRUMP/USD | 0.8455 | 69.91 | +0.44% | 0.94x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD ⭐ | 390.48 | 66.49 | +0.39% | 1.60x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 42.98 | 47.92 | -0.02% | 0.82x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 5 | DRV/USD | 0.42502 | 46.35 | +2.24% | 0.48x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 6 | AKE/USD ⭐ | 0.00093757 | 41.20 | +0.77% | 4.87x | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 7 | SKY/USD | 0.05101 | 35.41 | -0.16% | 1.14x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | MON/USD | 0.00866 | 26.96 | +0.93% | 0.40x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 9 | BILL/USD | 0.004292 | 24.75 | -0.78% | 1.24x | WEAK 17/100 | EXTREME 86/100 | Do nothing |
| 10 | STRK/USD | 0.02753 | 22.63 | +0.15% | 0.29x | WEAK 21/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01491 | 87.77 | +1.72% | 4.81x | 8596 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 390.33 | 47.25 | +0.39% | 1.60x | 10831 | STRONG 79/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD ⭐ | 0.00093823 | 44.06 | +0.77% | 4.87x | 6968 | STRONG 72/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** WLFI/USD, XMR/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
