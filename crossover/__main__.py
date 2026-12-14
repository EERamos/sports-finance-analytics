"""python3 -m crossover [--export-elo docs/data/elo_volatility.json]
                         [--sibling ../sports-analytics/docs/data/atp_elo.json]
                         [--verify-sibling]"""
import argparse
import json
import os
import sys

from . import (agent_fees, auction, auction_budget, book_margin, bracket,
               serve_return, line_shopping, draft_lottery, naming_rights,
               grand_ensemble, kelly_book_limits, expansion_draft,
               jersey_patch, ensemble_uncertainty, kelly_withdrawals,
               free_agent_auction, stadium_financing,
               ensemble_breakdown, kelly_fractional,
               salary_arbitration, season_ticket_renewal,
               ensemble_errors, kelly_min_bet,
               cba_revenue_split, ticket_market_maker,
               ensemble_recalibration, kelly_chip_rounding,
               luxury_tax_threshold, psl_amortization,
               ensemble_recalibration_ci, kelly_bankroll_tiers,
               expansion_fee, broadcast_window,
               ensemble_weights_by_year, kelly_correlated_shocks,
               playin_value, concession_pricing,
               ensemble_walk_forward, kelly_income_stream,
               salary_floor, merch_royalty,
               ensemble_elo_gap, kelly_borrowing,
               naming_auction, nil_pool,
               ensemble_level_gap, kelly_stochastic_vol,
               broadcast_bundle, player_loan_option,
               ensemble_surface_gap, kelly_jump_risk,
               resale_band, sponsorship_makegood,
               ensemble_format_gap, kelly_rebalancing,
               psl_resale_fee, parachute_schedule,
               ensemble_bo5_gap, kelly_cvar,
               renewal_elasticity, player_sell_on,
               ensemble_bo3_surface, kelly_ruin_horizon,
               concession_dynamic, transfer_installments,
               ensemble_calibration_drift,
               kelly_estimation_robustness,
               parking_event_pricing,
               academy_training_compensation,
               ensemble_drift_surface_year,
               kelly_tax_costs_combined,
               hospitality_package_pricing,
               buyback_clause,
               ensemble_age_gap,
               kelly_stopping_floor,
               suite_lease,
               loan_obligation,
               ensemble_height_gap,
               kelly_correlated_limit,
               club_seat_license,
               release_clause,
               ensemble_rank_gap,
               kelly_tier_fees,
               naming_escalator,
               agent_commission_cap,
               ensemble_seed_gap,
               kelly_slippage,
               jersey_sponsorship_cpm,
               image_rights_buyout,
               ensemble_entry_type,
               kelly_max_payout,
               training_kit_sponsorship,
               documentary_rights,
               ensemble_handedness,
               kelly_settlement_lag,
               sleeve_sponsorship,
               podcast_rights,
               ensemble_tournament_round,
               kelly_withdrawal_fees,
               shorts_sponsorship,
               radio_rights,
               ensemble_draw_size,
               kelly_deposit_bonus,
               socks_sponsorship,
               archive_footage_rights,
               ensemble_indoor_proxy,
               kelly_free_bet,
               warmup_kit_sponsorship,
               highlights_clip_rights,
               ensemble_month_season,
               kelly_cashback,
               ball_sponsorship,
               data_rights_feed,
               ensemble_surface_transition,
               kelly_odds_boost,
               glove_sponsorship,
               betting_data_rights,
               ensemble_bestof_surface,
               kelly_early_payout,
               boot_sponsorship,
               scouting_data_rights,
               ensemble_bestof_round,
               kelly_void_push,
               shin_guard_sponsorship,
               performance_data_rights,
               ensemble_bestof_entry,
               kelly_double_chance,
               captain_armband_sponsorship,
               biometric_data_rights,
               ensemble_bestof_handedness,
               kelly_asian_handicap,
               referee_kit_sponsorship,
               officiating_var_data_rights,
               ensemble_bestof_age_gap,
               kelly_over_under_totals,
               mascot_sponsorship,
               venue_data_rights,
               ensemble_bestof_height_gap,
               kelly_btts,
               dance_cheer_sponsorship,
               fan_crm_data_rights,
               ensemble_bestof_rank_gap,
               kelly_correct_score,
               tunnel_entrance_sponsorship,
               ticketing_data_rights,
               ensemble_bestof_seed_gap,
               kelly_anytime_scorer,
               dugout_bench_sponsorship,
               concessions_data_rights,
               ensemble_bestof_indoor_proxy,
               kelly_first_scorer,
               warmup_bib_sponsorship,
               parking_data_rights,
               ensemble_bestof_month_season,
               kelly_last_scorer,
               media_backdrop_sponsorship,
               retail_merch_data_rights,
               ensemble_bestof_surface_transition,
               kelly_clean_sheet,
               mixed_zone_sponsorship,
               loyalty_program_data_rights,
               ensemble_surface_entry,
               kelly_win_to_nil,
               stadium_tour_sponsorship,
               museum_data_rights,
               ensemble_surface_handedness,
               kelly_draw,
               academy_sponsorship,
               youth_data_rights,
               ensemble_surface_age_gap,
               kelly_half_full,
               foundation_sponsorship,
               community_data_rights,
               ensemble_surface_height_gap,
               kelly_both_halves,
               charity_match_sponsorship,
               volunteer_data_rights,
               ensemble_surface_rank_gap,
               kelly_win_either_half,
               testimonial_sponsorship,
               staff_data_rights,
               ensemble_surface_seed_gap,
               kelly_score_either_half,
               legends_match_sponsorship,
               medical_data_rights,
               ensemble_surface_draw_size,
               kelly_score_both_halves,
               reunion_match_sponsorship,
               performance_staff_data_rights,
               ensemble_surface_indoor_proxy,
               kelly_goal_both_halves,
               farewell_match_sponsorship,
               coaching_data_rights,
               ensemble_surface_month,
               kelly_no_goal_both_halves,
               anniversary_match_sponsorship,
               analytics_staff_data_rights,
               ensemble_surface_x_transition,
               kelly_goal_either_half,
               centenary_match_sponsorship,
               scouting_staff_data_rights,
               ensemble_surface_opponent_entry,
               kelly_no_goal_either_half,
               alumni_match_sponsorship,
               equipment_staff_data_rights,
               ensemble_transition_opponent_entry,
               kelly_goal_exactly_one_half,
               veterans_match_sponsorship,
               grounds_staff_data_rights,
               ensemble_level_opponent_entry,
               kelly_goal_neither_half,
               memorial_match_sponsorship,
               security_staff_data_rights,
               ensemble_round_opponent_entry,
               kelly_both_score_half,
               charity_gala_sponsorship,
               catering_staff_data_rights,
               ensemble_draw_opponent_entry,
               kelly_neither_score_half,
               tribute_match_sponsorship,
               hospitality_staff_data_rights,
               ensemble_indoor_proxy_opponent_entry,
               kelly_at_least_one_team_blank_half,
               derby_match_sponsorship,
               ticketing_staff_data_rights,
               ensemble_month_opponent_entry,
               kelly_exactly_one_team_blank_half,
               cup_final_sponsorship,
               merchandise_staff_data_rights,
               ensemble_season_opponent_entry,
               kelly_both_teams_blank_half,
               playoff_match_sponsorship,
               retail_staff_data_rights,
               ensemble_age_gap_opponent_entry,
               kelly_at_least_one_team_scores_half,
               semifinal_sponsorship,
               warehouse_staff_data_rights,
               ensemble_height_gap_opponent_entry,
               kelly_exactly_one_team_scores_half,
               quarterfinal_sponsorship,
               logistics_staff_data_rights,
               ensemble_rank_gap_opponent_entry,
               kelly_both_teams_score_exactly_one_half,
               group_stage_sponsorship,
               transport_staff_data_rights,
               ensemble_seed_gap_opponent_entry,
               kelly_neither_team_scores_exactly_one_half,
               league_match_sponsorship,
               driving_staff_data_rights,
               ensemble_entry_opponent_entry,
               kelly_both_teams_blank_exactly_one_half,
               friendly_match_sponsorship,
               fleet_staff_data_rights,
               ensemble_handedness_opponent_entry,
               kelly_at_least_one_team_blank_exactly_one_half,
               charity_match_sponsorship_return,
               courier_staff_data_rights,
               ensemble_handedness_level,
               kelly_exactly_one_team_blank_exactly_one_half,
               opening_match_sponsorship,
               cleaning_staff_data_rights,
               ensemble_handedness_round,
               kelly_neither_team_blank_exactly_one_half,
               closing_match_sponsorship,
               laundry_staff_data_rights,
               ensemble_handedness_draw,
               kelly_both_score_exactly_one_half,
               preseason_match_sponsorship,
               kitchen_staff_data_rights,
               cap_smoothing, deductible, elo_calibration, elo_ensemble,
               elo_final, kelly_tax, relegation, resale_floor,
               elo_mov, kelly_limits, player_option, series_format,
               futures_hedge, kelly_shrinkage, playoff_bye,
               price_discovery,
               kelly_longshot, rating_decay, team_portfolio, wp_leverage,
               cap_tax, clv, draft_trade, drawdown_insurance, elo_markov,
               k_factor, parlay, travel_edge, xg_poisson,
               contract_portfolio, elo_inflation, home_advantage,
               kelly_correlated, lmsr, payout_design,
               rating_uncertainty, rest_edge, revenue_sharing,
               seeding, ticket_pricing,
               elo_market, elo_momentum, elo_options,
               elo_portfolio, elo_price, endorsement, human_capital,
               insurance, league_parity, media_rights, prediction_tournament,
               prize_ev, scoring, team_hedge, tournament_format)

DEFAULT_SIBLING = os.path.join(os.path.dirname(__file__), "..", "..",
                               "sports-analytics", "docs", "data", "atp_elo.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export-elo")
    ap.add_argument("--export-corr")
    ap.add_argument("--export-momentum")
    ap.add_argument("--export-parity")
    ap.add_argument("--export-home")
    ap.add_argument("--export-rest")
    ap.add_argument("--export-trade")
    ap.add_argument("--export-k")
    ap.add_argument("--export-wp")
    ap.add_argument("--export-decay")
    ap.add_argument("--export-mov")
    ap.add_argument("--export-final")
    ap.add_argument("--export-calibration")
    ap.add_argument("--export-ensemble")
    ap.add_argument("--export-serve-return")
    ap.add_argument("--export-grand")
    ap.add_argument("--export-uncertainty")
    ap.add_argument("--export-breakdown")
    ap.add_argument("--export-errors")
    ap.add_argument("--export-recalibration")
    ap.add_argument("--export-recalibration-ci")
    ap.add_argument("--export-weights-year")
    ap.add_argument("--export-walk-forward")
    ap.add_argument("--export-elo-gap")
    ap.add_argument("--export-level-gap")
    ap.add_argument("--export-surface-gap")
    ap.add_argument("--export-format-gap")
    ap.add_argument("--export-bo5-gap")
    ap.add_argument("--export-bo3-surface")
    ap.add_argument("--export-calibration-drift")
    ap.add_argument("--export-drift-surface-year")
    ap.add_argument("--export-age-gap")
    ap.add_argument("--export-height-gap")
    ap.add_argument("--export-rank-gap")
    ap.add_argument("--export-seed-gap")
    ap.add_argument("--export-entry-type")
    ap.add_argument("--export-handedness")
    ap.add_argument("--export-round")
    ap.add_argument("--export-draw-size")
    ap.add_argument("--export-indoor-proxy")
    ap.add_argument("--export-month-season")
    ap.add_argument("--export-surface-transition")
    ap.add_argument("--export-bestof-surface")
    ap.add_argument("--export-bestof-round")
    ap.add_argument("--export-bestof-entry")
    ap.add_argument("--export-bestof-handedness")
    ap.add_argument("--export-bestof-age-gap")
    ap.add_argument("--export-bestof-height-gap")
    ap.add_argument("--export-bestof-rank-gap")
    ap.add_argument("--export-bestof-seed-gap")
    ap.add_argument("--export-bestof-indoor-proxy")
    ap.add_argument("--export-bestof-month-season")
    ap.add_argument("--export-bestof-surface-transition")
    ap.add_argument("--export-surface-entry")
    ap.add_argument("--export-surface-handedness")
    ap.add_argument("--export-surface-age-gap")
    ap.add_argument("--export-surface-height-gap")
    ap.add_argument("--export-surface-rank-gap")
    ap.add_argument("--export-surface-seed-gap")
    ap.add_argument("--export-surface-draw-size")
    ap.add_argument("--export-surface-indoor-proxy")
    ap.add_argument("--export-surface-month")
    ap.add_argument("--export-surface-x-transition")
    ap.add_argument("--export-surface-opponent-entry")
    ap.add_argument("--export-transition-opponent-entry")
    ap.add_argument("--export-level-opponent-entry")
    ap.add_argument("--export-round-opponent-entry")
    ap.add_argument("--export-draw-opponent-entry")
    ap.add_argument("--export-indoor-proxy-opponent-entry")
    ap.add_argument("--export-month-opponent-entry")
    ap.add_argument("--export-season-opponent-entry")
    ap.add_argument("--export-age-gap-opponent-entry")
    ap.add_argument("--export-height-gap-opponent-entry")
    ap.add_argument("--export-seed-gap-opponent-entry")
    ap.add_argument("--export-entry-opponent-entry")
    ap.add_argument("--export-handedness-opponent-entry")
    ap.add_argument("--export-handedness-level")
    ap.add_argument("--export-handedness-round")
    ap.add_argument("--export-handedness-draw")
    ap.add_argument("--export-rank-gap-opponent-entry")
    ap.add_argument("--tennis-cache", default=os.path.join(
        os.path.dirname(__file__), "..", "..", "sports-analytics",
        "tennis", "cache"))
    ap.add_argument("--nfl-cache", default=os.path.join(
        os.path.dirname(__file__), "..", "..", "sports-analytics",
        "nfl", "cache"))
    ap.add_argument("--sibling", default=DEFAULT_SIBLING)
    ap.add_argument("--verify-sibling", action="store_true")
    args = ap.parse_args()

    v = scoring.TENNIS_VALIDATION
    print(f"Scoring (real, repo hermano en curso): Brier {v['brier']} "
          f"log-loss {v['log_loss']} n={v['n']} corte {v['cutoff']}")
    print(f"  declarar 50% siempre: Brier {scoring.coin_flip_brier()}")
    print(f"Elo: +100 puntos -> p={elo_price.win_prob(1600, 1500):.3f}; "
          f"+400 -> p={elo_price.win_prob(1900, 1500):.3f}")
    r = insurance.analyze(0.03, 12, 50.0, 0.8, 0.75, 0.3, 2.0, base_wealth=5.0)
    print("Seguro (ilustrativo, supuestos por defecto del sitio): "
          f"P(ruina de carrera)={r['ruin_prob']:.1%} prima justa "
          f"${r['fair_premium']:.2f}M prima con recargo ${r['premium']:.2f}M "
          f"ganancia CE ${r['ce_gain']:.2f}M prima máxima ${r['max_premium']:.2f}M")

    rows = bracket.bracket_probabilities(bracket.default_field())
    print("Cuadro hipotético de 8 (ratings reales citados + 2 comodines "
          "ilustrativos; exacto por DP): " + ", ".join(
              f"{r['name'].split()[0]} {r['title']:.1%}" for r in rows[:3])
          + f"; resto {1 - rows[0]['title'] - rows[1]['title']:.1%}")
    c = cap_tax.analyze(190, 140, 170, 1.5, 5, 0.5, next_salary=10)
    print("Cap/impuesto (ilustrativo, sin liga real): nómina $190M -> "
          f"impuesto ${c['tax']:.1f}M, costo total ${c['total_cost']:.1f}M; "
          f"próximo fichaje de $10M cuesta ${c['next_total_cost']:.1f}M "
          f"({c['next_marginal_multiplier']:.2f}x)")
    p_fair = clv.fair_prob(1.91, 1.91)
    sim = clv.simulate_roi(2.10, p_fair, 200)
    print("CLV (simulación etiquetada, sin cuotas reales): tomar 2,10 y "
          f"cerrar 1,91/1,91 -> CLV {clv.clv(2.10, p_fair):+.1%}; aun así "
          f"P(ROI<0 tras 200 apuestas) = {sim['p_negative_roi']:.1%}")

    rows = prize_ev.analyze()
    print("Premio EV (bolsa ilustrativa 100, probabilidades exactas): "
          + ", ".join(f"{r['name'].split()[0]} EV {r['ev']:.1f} "
                      f"(sigma {r['sd']:.1f})" for r in rows[:2])
          + f"; suma EV {sum(r['ev'] for r in rows):.1f}")
    h = team_hedge.analyze(0.35, 40, 30, 0.85, 0.10, 0.25, base_revenue=200)
    print("Cobertura equipo (ilustrativo): "
          f"sigma {h['sd_unhedged']:.1f} -> {h['sd_hedged']:.1f} "
          f"(-{h['sd_reduction']:.0%}), prima ${h['premium']:.2f}M, "
          f"costo esperado ${h['expected_cost']:.2f}M, H* ${h['h_star']:.1f}M")

    a = auction.analyze_private(80, 8, 0.0)
    curse = auction.simulate_winners_curse(shade=0.0)
    print("Subasta (simulación etiquetada): valor 80, 8 postores -> puja "
          f"óptima {a['optimal_bid']:.0f}; pujar 80 gana {a['p_win']:.0%} "
          "con excedente 0; valor común sin sombrear pierde "
          f"{curse['mean_profit_if_win']:.1f} en promedio al ganar")
    m = media_rights.analyze()
    print("Derechos de medios (metodología ilustrativa, sin contrato real): "
          f"ciclo PV {m['pv_cycle']:.0f} vs nominal {m['nominal_total']:.0f}; "
          f"{m['share_from_renewal']:.0%} del valor de 2 ciclos vive en la "
          "renovación")
    em = elo_market.analyze()
    print("Elo vs mercado (educación, cuotas ilustrativas): Elo "
          f"{em['p_model']:.1%} vs mercado justo {em['p_market']:.1%}; "
          f"ROI {em['roi_if_model_true']:+.1%} si el modelo acierta, "
          f"{em['roi_if_market_true']:+.1%} si acierta el mercado; peso "
          f"mínimo al modelo para empatar {em['w_star']:.0%}")
    tf = tournament_format.simulate()
    print("Formatos (simulación semilla 42, Elo real citado + comodines): "
          + "; ".join(f"{v['label']} P(mejor)={v['p_best']:.1%}"
                      for v in tf.values())
          + f"; Bo3 partidos esperados "
            f"{tournament_format.expected_matches_best_of_3():.1f}")
    hc = human_capital.analyze()
    print("Capital humano (ilustrativo): VPN "
          f"${hc['pv_total']:.1f}M vs nominal esperado "
          f"${hc['nominal_expected']:.1f}M; riesgo de corte resta "
          f"${hc['hazard_cost']:.1f}M; {hc['share_first5']:.0%} del VPN "
          "de carrera en 5 años")
    eo = elo_options.analyze()
    print("Opciones Elo (mercado hipotético Bachelier, anclas reales "
          f"citadas): call K=2300 {eo['call']:.1f} pts, put {eo['put']:.1f}, "
          f"P(sobre strike) {eo['p_above_strike']:.1%}")
    bm2, bm20 = book_margin.analyze(), book_margin.analyze(n_outcomes=20)
    print("Margen por mercado (educación, sin cuotas reales): recorte "
          f"2,5pp -> overround {bm2['overround']:.0%} en 2 vías, "
          f"{bm20['overround']:.0%} en 20 (margen {bm20['margin']:.1%})")
    cp = contract_portfolio.analyze()
    print("Contratos (ilustrativo): nómina "
          f"${cp['payroll']:.0f}M, compromiso ${cp['committed_total']:.0f}M, "
          f"{cp['effective_contracts']:.1f} contratos efectivos de "
          f"{cp['n_contracts']}, flexibilidad {cp['flexibility_share']:.0%}")
    pt10 = prediction_tournament.simulate(n_questions=10)
    pt100 = prediction_tournament.simulate(n_questions=100)
    print("Torneo de predicción (simulación etiquetada, campo de 12): "
          f"10 preguntas -> gana el extremo {pt10['p_win_extreme']:.1%} "
          f"y el hábil {pt10['p_win_skilled']:.1%}; 100 preguntas -> "
          f"hábil {pt100['p_win_skilled']:.1%}, extremo "
          f"{pt100['p_win_extreme']:.1%}")
    en = endorsement.analyze()
    print("Patrocinio (ilustrativo): PV total "
          f"${en['pv_total']:.2f}M, {en['option_share']:.0%} es opción "
          f"(bono+renovación), P(bono paga) {en['p_bonus_pays']:.0%}")
    ns = [r["noll_scully"] for r in league_parity.REAL_SEASONS]
    print("Paridad NFL (real, nflverse 2021-2025): Noll-Scully "
          f"{min(ns):.2f}-{max(ns):.2f}, Gini "
          f"{min(r['gini_wins'] for r in league_parity.REAL_SEASONS):.3f}-"
          f"{max(r['gini_wins'] for r in league_parity.REAL_SEASONS):.3f}")
    ei = elo_inflation.analyze()
    print("Inflación Elo (mecánica etiquetada, sin pool real medido): "
          f"recambio 10% con salidas +350 -> deriva "
          f"{ei['drift_first_year']:.0f} pts/año, media "
          f"{ei['mean_after']:.0f} en 10 años; K asimétrico inyecta "
          f"{ei['injection_per_match']:.1f} pts/partido si el novato "
          "está infravalorado 10pp")
    tp = ticket_pricing.analyze()
    print("Boletos (ilustrativo): a $50 demanda 26.000/capacidad 20.000 "
          f"-> ingreso ${tp['revenue']/1e6:.2f}M; clearing "
          f"${tp['clearing_price']:.2f} -> "
          f"${tp['clearing_revenue']/1e6:.2f}M")
    af = agent_fees.analyze()
    print("Agente (metodología ilustrativa): PV esperado A "
          f"${af['A']['pv_expected']:.1f}M vs B "
          f"${af['B']['pv_expected']:.1f}M (atleta prefiere "
          f"{af['athlete_prefers']}); comisión sobre nominal prefiere "
          f"{af['fee_nominal_prefers']}, sobre PV {af['fee_pv_prefers']}")
    ha = home_advantage.analyze()
    print("Localía (real NFL 2021-2025, nflverse: 717-612-4 en "
          "1.333, sede no neutral): 53,9% = 27,4 pts Elo entre "
          f"iguales; conversor h=27 -> p {ha['p_home']:.1%}, "
          f"+{ha['delta_bp']:.0f} pb, cuota justa "
          f"{ha['fair_odds_neutral']:.2f} -> {ha['fair_odds_home']:.2f}")
    lm = lmsr.analyze()
    print("LMSR (ilustrativo): n=2, b=100, comprar 50 -> costo "
          f"${lm['cost']:.2f}, precio medio {lm['avg_price']:.1%}, "
          f"marginal {lm['marginal_after']:.1%} "
          f"(+{lm['impact_pp']:.1f}pp); pérdida máxima del creador "
          f"b*ln(n) = ${lm['max_maker_loss']:.2f}")
    sd = seeding.analyze()
    print("Siembra (ratings hipotéticos, DP exacto vs 40.320 "
          f"sorteos): semilla 1 {sd['seeded'][0]:.1%} vs "
          f"{sd['random'][0]:.1%} al azar "
          f"(+{sd['seed1_gain_pp']:.2f}pp); final 1v2 "
          f"{sd['top2_final_seeded']:.1%} vs "
          f"{sd['top2_final_random']:.1%}")
    rs = revenue_sharing.analyze()
    print("Reparto de ingresos (ilustrativo, 8 equipos): pool 40% + "
          f"impuesto 20% -> Gini {rs['gini_before']:.3f} -> "
          f"{rs['gini_after']:.3f}, máx/mín {rs['ratio_before']:.2f}x "
          f"-> {rs['ratio_after']:.2f}x, total intacto "
          f"${rs['total']:.0f}M")
    re_ = rest_edge.analyze()
    print("Descanso (real NFL 2021-2025, nflverse, descanso de "
          "game_date): mas descanso gana 50,1% (n=493), |dif|>=3 "
          "54,3% (n=293), pendiente +0,84pp/dia (EE 0,57, no "
          "significativa) = ~5,9 pts Elo/dia; conversor +3 dias "
          f"a 6 pts/dia -> p {re_['p_rest']:.1%}, "
          f"+{re_['delta_bp']:.0f} pb, cuota "
          f"{re_['fair_odds_base']:.2f} -> "
          f"{re_['fair_odds_rest']:.2f}")
    kc = kelly_correlated.analyze()
    kc1 = kelly_correlated.analyze(rho=1.0)
    print("Kelly correlacionado (ilustrativo, p=55%, cuota 2,00): "
          f"rho=0,5 optimo {kc['f_each']:.1%} c/u (total "
          f"{kc['f_total']:.1%}) vs ingenuo 10,0% c/u; crecimiento "
          f"{kc['growth_optimal']:.4f} vs {kc['growth_naive']:.4f}; "
          f"rho=1 crecimiento ingenuo {kc1['growth_naive']:.4f} "
          "(negativo)")
    pd_ = payout_design.analyze()
    print("Premios (ratings hipoteticos, DP exacto, bolsa 100): "
          f"r=2 campeon {pd_['prizes']['champion']:.0f}, EV1 "
          f"{pd_['ev_top']:.1f} vs EV8 {pd_['ev_bottom']:.1f} "
          f"({pd_['ev_ratio']:.1f}x); entrada 10 -> debil "
          f"{pd_['net_bottom']:+.1f}, favorito {pd_['net_top']:+.1f}")
    ru = rating_uncertainty.analyze()
    print("RD Glicko (ilustrativo): +100 pts cotiza "
          f"{ru['p_point']:.1%} puntual vs {ru['p_glicko']:.1%} con "
          f"RD=200 (cuota justa {ru['fair_odds_point']:.2f} -> "
          f"{ru['fair_odds_glicko']:.2f}); banda 95% "
          f"{ru['p_low']:.1%}-{ru['p_high']:.1%}; Kelly a 1,91 "
          f"{ru['kelly_point']:.1%} -> {ru['kelly_glicko']:.1%}")
    tv = travel_edge.analyze()
    print("Viaje/husos (anclas reales localia 27,4 + descanso 5,9/dia; "
          "huso SUPUESTO 4 pts/h, sin coordenadas con licencia): "
          "visitante semana corta 3 husos -> "
          f"{tv['shift']:.1f} pts, p {tv['p']:.1%}, cuota "
          f"{tv['fair_odds']:.2f}")
    pa = parlay.analyze()
    print("Parlay (simulacion, copula gaussiana p=55/55 rho=0,4): "
          f"conjunta {pa['joint']:.1%} vs producto "
          f"{pa['independent']:.1%}, cuota justa {pa['fair_odds']:.2f} "
          f"vs {pa['product_fair_odds']:.2f}; casa ingenua "
          f"{pa['offered_naive']:.2f} EV {pa['ev_naive']:+.1%}")
    dt = draft_trade.analyze()
    print("Canje draft (curva REAL 1980-2015, canje hipotetico): "
          f"pick 10 = {dt['give_points']:.0f} pts; 20+40 = "
          f"{dt['receive_points']:.0f}; excedente {dt['surplus']:+.1f} "
          f"w_av ({dt['surplus_pct']:+.0f}%), estrellas "
          f"{dt['give_stars']:.2f} -> {dt['receive_stars']:.2f}")
    mk = elo_markov.analyze()
    print("Elo-Markov (simulacion theta=0,2 sigma=60): estacionaria "
          f"SD {mk['sd']:.0f} pts, P(>=+200) {mk['p_top200']:.1%}, "
          f"vida media {mk['half_life']:.1f}, mezcla {mk['mixing']} "
          "periodos")
    xp = xg_poisson.analyze()
    print("xG-Poisson (equipos hipoteticos lambda 1,6/1,1 rho=-0,10 "
          f"supuesto): 1 {xp['home']:.1%} ({xp['odds_home']:.2f}) "
          f"X {xp['draw']:.1%} ({xp['odds_draw']:.2f}) "
          f"2 {xp['away']:.1%} ({xp['odds_away']:.2f}); over 2,5 "
          f"{xp['over25']:.1%}; empate sin correccion "
          f"{xp['draw_rho0']:.1%}")
    dd = drawdown_insurance.analyze()
    print("Seguro drawdown (simulacion p=55% cuota 2,00 f=10% gatillo "
          f"30%): sin regla mediana {dd['none']['median_final']:.2f}x "
          f"DD mediano {dd['none']['median_max_dd']:.1%}; trailing "
          f"{dd['trail']['median_final']:.2f}x DD "
          f"{dd['trail']['median_max_dd']:.1%} crecimiento "
          f"{dd['trail']['growth_cost_pct']:+.1f}%; stop-loss "
          f"{dd['stop']['median_final']:.2f}x se dispara "
          f"{dd['stop']['p_trigger']:.1%}")
    kf = k_factor.analyze()
    print("Factor K (REAL ATP Sackmann CC BY-NC-SA, corte 2026-05-25, "
          "31.860 partidos): optimo validacion 2018-2021 K="
          f"{kf['best_validation']['k']} Brier "
          f"{kf['best_validation']['val_brier']:.5f}; test 2022-2026 "
          f"{kf['row']['test_brier']:.5f} vs K=32 "
          f"{kf['k32']['test_brier']:.5f}")
    ab = auction_budget.analyze()
    print("Presupuesto subasta (ilustrativo B=200): "
          + " ".join(f"{r['position']} {r['spend']:.1f}"
                     for r in ab['rows'])
          + f"; valor {ab['total_value']:.1f} vs igual "
            f"{ab['equal_value']:.1f} ({ab['gain_pct']:+.1f}%), "
            f"lambda {ab['lambda']:.2f}")

    wl = wp_leverage.analyze()
    print("Leverage WP (REAL NFL 2021-2025 nflverse CC-BY, 243.657 "
          "jugadas, media |WPA| 0,0220): Q4 cerrado LI "
          f"{wl['real_q4_close_li']:.2f} vs paliza "
          f"{wl['real_q4_blowout_li']:.2f}; modelo martingala wp=50% "
          f"N=60 E|dWP| {wl['e_abs_delta']:.4f} LI {wl['li_model']:.2f}")
    kl = kelly_longshot.analyze()
    print("Kelly longshot (simulacion, sesgo supuesto 30% cuota 10): "
          f"p {kl['p_true']:.1%} EV {kl['ev']:+.0%} Kelly "
          f"{kl['kelly']:.1%}; mismo ROI +5% Kelly 1,25->"
          f"{kl['asymmetry'][0]['kelly']:.1%} 10->"
          f"{kl['asymmetry'][3]['kelly']:.2%}")
    rd = rating_decay.analyze()
    print("Decaimiento Elo (REAL ATP Sackmann CC BY-NC-SA, K=24): "
          f"H={rd['best_validation']['half_life_years']} anos de "
          f"validacion, test {rd['row']['test_brier']:.5f} vs "
          f"{rd['no_decay']['test_brier']:.5f} sin decaer")
    tp = team_portfolio.analyze()
    print("Portafolio equipos (ilustrativo N=20 L=4 rho 0,30/0,05): "
          f"sigma {tp['sigma_ratio']:.2f}x, "
          f"{tp['effective_bets']:.1f} efectivas vs "
          f"{tp['one_league_sigma_ratio']:.2f}x en una liga")
    mv = elo_mov.analyze()
    print("Margen Elo (REAL ATP Sackmann CC BY-NC-SA, K=24+H=8): "
          f"alfa={mv['best_validation']['alpha']} de validacion, test "
          f"{mv['row']['test_brier']:.5f} vs "
          f"{mv['plain']['test_brier']:.5f} sin margen; multiplicadores "
          f"d=1 {mv['multipliers'][1]:.2f} d=2 {mv['multipliers'][2]:.2f} "
          f"d=3 {mv['multipliers'][3]:.2f}")
    fh = futures_hedge.analyze()
    print("Cobertura futuro (simulacion $100 a 9,00, 4 rondas): "
          f"escalera bloquea {fh['locked_ladder']:+.1f} apostando "
          f"{fh['total_hedge_staked']:.1f} en coberturas; todo en "
          f"ronda 1 {fh['locked_first_round']:+.1f}")
    pdv = price_discovery.analyze()
    print("Descubrimiento de precio (simulacion 50->65%, H=30min): "
          f"EV {pdv['ev_at_zero']:+.1%} en t=0, "
          f"{pdv['ev_one_half_life']:+.1%} tras una vida media, cero "
          f"a los {pdv['t_breakeven_min']:.0f} min")
    cs = cap_smoothing.analyze()
    print("Suavizado cap (ilustrativo salto +35%, tope 10%): cap "
          f"{cs['cap_year1']:.1f} -> pool {cs['pool_cap_year2']:.1f} "
          f"suavizado {cs['smoothed_cap_year2']:.1f}; escrow pico "
          f"{cs['escrow_peak']:.2f} mil M ano {cs['escrow_peak_year']}")
    ef = elo_final.analyze()
    print("Elo final (REAL ATP Sackmann CC BY-NC-SA, K=24+H=8+"
          "alfa=0,4+superficie): w="
          f"{ef['best_validation']['w']} de validacion, test "
          f"{ef['row']['test_brier']:.5f} vs "
          f"{ef['no_surface']['test_brier']:.5f} sin superficie; "
          f"escalera completa +{ef['ladder_total_gain']:.5f}")
    ks = kelly_shrinkage.analyze()
    print("Kelly shrinkage (simulacion p_hat=58% n=50 prior 50% "
          f"fuerza 100 cuota 2,00): posterior {ks['p_post']:.1%}, "
          f"plug-in {ks['f_plugin']:.1%} g {ks['g_plugin_at_post']:+.2%} "
          f"vs shrinkage {ks['f_shrink']:.1%} "
          f"g {ks['g_shrink_at_post']:+.2%}")
    pb = playoff_bye.analyze()
    print("Bye playoffs (hipotetico DP exacto paso 50): semilla 1 "
          f"{pb['rows'][0]['title_bye']:.1%} con bye, vale "
          f"+{pb['rows'][0]['bye_value_pp']:.1f}pp; semilla 2 "
          f"+{pb['rows'][1]['bye_value_pp']:.1f}pp")
    de = deductible.analyze()
    print("Deducible (ilustrativo recargo 30% gamma=2): optimo "
          f"d=${de['best']['deductible']:.0f}M prima "
          f"${de['best']['premium']:.2f}M vs cobertura total "
          f"${de['full_coverage']['premium']:.2f}M")
    ec = elo_calibration.analyze(2)
    print("Calibracion Elo (REAL ATP Sackmann CC BY-NC-SA, apilado "
          "ola 18): cruda test "
          f"{ec['raw']['test_brier']:.5f} ECE {ec['raw']['test_ece']:.5f}; "
          f"Platt a={ec['platt']['a']} e isotonica "
          f"({ec['isotonic_blocks']} bloques) de validacion empeoran "
          f"el test (isotonica log-loss {ec['row']['test_log_loss']:.5f} "
          f"vs {ec['raw']['test_log_loss']:.5f})")
    kl = kelly_limits.analyze()
    print("Kelly con tope (simulacion p=55% cuota 2,00 bankroll "
          "$10.000 tope supuesto $500): Kelly "
          f"{kl['f_star']:.1%} -> usado {kl['f_used']:.1%}, EV "
          f"${kl['ev_used']:.0f} vs ${kl['ev_free']:.0f}, crecimiento "
          f"{kl['growth_ratio']:.1%} del libre")
    sf = series_format.analyze()
    print("Serie 2-3-2 (hipotetico DP exacto brecha/localia "
          "supuestas 50): P(titulo) "
          f"{sf['rows']['2-3-2']['p_win']:.1%} en cualquier orden, "
          f"asignacion +{sf['allocation_value_pp']:.1f}pp vs neutral, "
          f"orden {sf['order_value_pp']:.1f}pp")
    po = player_option.analyze()
    print("Opcion jugador (ilustrativo S=$20M K=$22M sigma supuesta "
          "35%): put "
          f"${po['player_put']:.2f}M ({po['put_share_spot']:.1%} de S), "
          f"P(ejercer) RN {po['p_exercise_player']:.1%}, call equipo "
          f"${po['team_call']:.2f}M")
    ee = elo_ensemble.analyze()
    print("Ensamble Elo+ranking (REAL ATP Sackmann CC BY-NC-SA, "
          "beta=0,50 w=0,15 de validacion): test "
          f"{ee['ensemble']['test_brier']:.5f} vs Elo solo "
          f"{ee['elo']['test_brier']:.5f} (+{ee['test_gain']:.5f}); "
          "ranking solo "
          f"{elo_ensemble.REAL['rows'][1]['test_brier']:.5f}")
    kt = kelly_tax.analyze()
    print("Kelly tras impuesto/comision (simulacion p=55% cuota "
          "2,00 tau supuesto 10% fee 0,5%): f "
          f"{kt['f_gross']:.1%} -> {kt['f_net']:.1%}, crecimiento "
          f"{kt['growth_ratio']:.1%} del bruto; ingenuo "
          f"{kt['growth_naive_after_drag']:+.3%}/apuesta")
    rg = relegation.analyze()
    print("Descenso (ilustrativo DP 10 temporadas R1=$100M "
          "R2=$40M pr=15% pp=25% supuestos): V1 "
          f"${rg['v_top']:.1f}M vs V2 ${rg['v_second']:.1f}M, "
          f"acantilado ${rg['cliff']:.1f}M; P(descender en 10) "
          f"{rg['p_ever_relegated']:.1%}")
    rf = resale_floor.analyze()
    print("Piso reventa (ilustrativo facial $50 m=0,6 supuesto, "
          "comision 15% supuesta): clearing "
          f"${rf['clearing']:.2f}, piso vende "
          f"{rf['sell_through']:.1%}, neto ${rf['seller_net']:.2f} "
          f"vs dinamico ${rf['dynamic_seller_net']:.2f}")
    sr = serve_return.analyze()
    print("Ensamble Elo+saque/resto (REAL ATP Sackmann CC BY-NC-SA, "
          "k=0,4 beta=21,5 w=0,45 de validacion): test "
          f"{sr['ensemble']['test_brier']:.5f} vs Elo solo "
          f"{sr['elo']['test_brier']:.5f} (+{sr['test_gain']:.5f}); "
          "saque/resto solo "
          f"{sr['sr']['test_brier']:.5f}")
    ls = line_shopping.analyze()
    print("Line shopping (simulacion p=55% 5 casas, cotizacion "
          f"supuesta): mejor esperada {ls['expected_best']:.3f} vs "
          f"{ls['expected_one']:.3f}, EV {ls['ev']:+.1%} vs "
          f"{ls['ev_one']:+.1%}, Kelly {ls['f_star']:.1%} vs "
          f"{ls['f_one']:.1%}")
    dl = draft_lottery.analyze()
    print("Loteria draft (ilustrativo DP exacto alpha=1 supuesto): "
          f"peor P(pick 1) {dl['p_first_worst']:.1%}, pick esperado "
          f"{dl['expected_worst']:.2f} vs plano "
          f"{dl['flat_expected']:.2f}, prima tanking "
          f"{dl['tanking_premium_5_to_1']:.2f}")
    nr = naming_rights.analyze()
    print("Naming rights (ilustrativo fee $10M g=3% r=8% T=20 "
          f"hazard=1% supuestos): PV ${nr['pv']:.1f}M vs nominal "
          f"${nr['nominal_total']:.1f}M; hazard cuesta "
          f"${nr['hazard_cost']:.1f}M")
    ge = grand_ensemble.analyze()
    print("Gran ensamble (REAL ATP Sackmann CC BY-NC-SA, pesos "
          "0,50/0,05/0,45 de validacion): test "
          f"{ge['grand']['test_brier']:.5f} vs Elo solo "
          f"{ge['elo']['test_brier']:.5f} "
          f"(+{ge['test_gain_vs_elo']:.5f}); vs Elo+saque/resto "
          f"+{ge['test_gain_vs_sr']:.5f}")
    kb = kelly_book_limits.analyze()
    print("Kelly correlacionado con limites (simulacion rho=0,5 "
          "tope supuesto $500 1 casa): f "
          f"{kb['f_optimal']:.2%} -> {kb['f_used']:.2%}, "
          f"crecimiento {kb['growth_ratio']:.1%} del libre; "
          f"ingenuo {kb['growth_naive']:.3%} -> con tope "
          f"{kb['growth_naive_capped']:.3%}/ronda")
    ed = expansion_draft.analyze()
    print("Expansion draft (ilustrativo exacto K=7 supuesto): "
          f"perdida optima ${ed['loss']:.0f}M vs ingenua "
          f"${ed['naive_loss']:.0f}M; protegidos "
          f"{ed['protected']}, se llevan al {ed['taken']}")
    jp = jersey_patch.analyze()
    print("Parche camiseta (ilustrativo supuestos): medios "
          f"${jp['annual_media']:.2f}M/ano vs fee ${jp['fee']:.2f}M, "
          f"prima {jp['premium_pct']:.1f}%, CPM equilibrio "
          f"${jp['breakeven_cpm']:.2f}")
    eu = ensemble_uncertainty.analyze()
    print("Incertidumbre ensamble (REAL ATP bootstrap pareado "
          "B=5000): test vs Elo ganancia "
          f"+{eu['test_vs_elo']['gain']:.6f} IC95 "
          f"[{eu['test_vs_elo']['ci95'][0]:.6f}, "
          f"{eu['test_vs_elo']['ci95'][1]:.6f}]; vs saque/resto "
          f"+{eu['test_vs_sr']['gain']:.6f} IC95 "
          f"[{eu['test_vs_sr']['ci95'][0]:.6f}, "
          f"{eu['test_vs_sr']['ci95'][1]:.6f}] P<=0 "
          f"{eu['test_vs_sr']['p_gain_le_zero']:.1%}")
    kw = kelly_withdrawals.analyze()
    print("Kelly con retiros (simulacion f=5% W=$500 supuestos): "
          f"ruina {kw['base']['ruin_prob']:.1%} -> "
          f"{kw['main']['ruin_prob']:.1%}, mediana "
          f"${kw['base']['median_final']:.0f} -> "
          f"${kw['main']['median_final']:.0f}")
    fa = free_agent_auction.analyze()
    print("Agente libre subasta (ilustrativo 6 postores ruido "
          f"$4M supuestos): gana {fa['main']['p_win']:.1%}, "
          f"al ganar {fa['main']['mean_profit_if_win']:.2f} "
          f"$M/ano, sombra optima ${fa['best_shade']:.1f}M")
    sf = stadium_financing.analyze()
    print("Estadio publico (ilustrativo aporte $300M beneficio "
          f"$15M/ano supuestos): VPN ${sf['npv']:.1f}M al 5%, "
          f"equilibrio ${sf['breakeven_benefit']:.2f}M/ano")
    eb = ensemble_breakdown.analyze(0)
    eb_level = ensemble_breakdown.analyze(1)
    print("Desglose ensamble (REAL ATP por superficie/nivel, "
          "pesos congelados): test dura contribuye "
          f"+{eb['best_contribution']['contribution_vs_elo']:.6f} "
          "vs Elo; migaja vs Elo+saque/resto en arcilla "
          f"+{eb['rows'][1]['gain_vs_sr']:.6f}, hierba "
          f"{eb['worst_gain_vs_sr']['gain_vs_sr']:.6f}, "
          "Grand Slam "
          f"{eb_level['worst_gain_vs_sr']['gain_vs_sr']:.6f}")
    kf = kelly_fractional.analyze()
    print("Kelly fraccional (simulacion p supuesta 55% cuota "
          "2,00, error 3pp): completo g "
          f"{kf['full']['g_true']:.3%}/apuesta, medio "
          f"{kf['half']['g_true']:.3%} reteniendo "
          f"{kf['half']['share_of_max_if_right']:.0%} del "
          "maximo si p acierta")
    sa = salary_arbitration.analyze()
    print("Arbitraje oferta final (ilustrativo mu $10M sigma "
          "$2M supuestos): equilibrio "
          f"${sa['eq_high']:.2f}M/${sa['eq_low']:.2f}M, "
          f"esperado ${sa['expected']:.2f}M SD "
          f"${sa['eq_sd']:.2f}M")
    st = season_ticket_renewal.analyze()
    print("Renovacion abonos (ilustrativo segmentos "
          "supuestos): uniforme +10% PV5 "
          f"${st['uniform']['pv_per_holder']:.0f} vs base "
          f"${st['base']['pv_per_holder']:.0f}; dinamico "
          f"+12%/-5% PV5 ${st['dynamic']['pv_per_holder']:.0f} "
          f"renueva {st['dynamic']['renewal']:.1%}")
    ee = ensemble_errors.analyze(0)
    print("Errores ensamble (REAL ATP calibracion por favorito, "
          "pesos congelados): tramo 80-90% predice "
          f"{ee['strong_bin']['mean_p_fav']:.1%} gana "
          f"{ee['strong_bin']['fav_win_rate']:.1%}; peor 1% = "
          f"{ee['concentration']['top1pct']['error_share']:.1%} "
          "de la suma de Brier; mayor fallo p="
          f"{ee['biggest_miss']['p_winner']:.1%}")
    km = kelly_min_bet.analyze()
    print("Kelly apuesta minima (simulacion bankroll $500 minimo "
          "$100 supuestos): forzado f="
          f"{km['main']['f_forced']:.0%} g "
          f"{km['main']['g_forced']:.3%}/apuesta vs Kelly "
          f"{km['main']['g_kelly']:.3%}; saltar gana a forzar")
    cb = cba_revenue_split.analyze(shock=-0.20)
    print("Reparto CBA (ilustrativo ingresos $10.000M parte 50% "
          "supuestos): cap $"
          f"{cb['main']['cap_per_team']:.1f}M/equipo, 1pp = $"
          f"{cb['one_pp_value']:.0f}M; shock -20% cap fijo -> "
          f"parte {cb['fixed_cap_share']:.1%}")
    tm = ticket_market_maker.analyze()
    print("Reventa market maker (ilustrativo alfa 30% valores "
          "$160/$60 supuestos): ask $"
          f"{tm['main']['ask']:.0f} bid ${tm['main']['bid']:.0f} "
          f"spread ${tm['main']['spread']:.0f}; viaje redondo $"
          f"{tm['round_trip_cost']:.0f} con comision 10%")
    er = ensemble_recalibration.analyze(0)
    print("Recalibracion ensamble (REAL ATP, a elegido en "
          "validacion): a="
          f"{er['chosen_a']:.2f} test Brier "
          f"{er['before']['brier']:.5f} -> "
          f"{er['after']['brier']:.5f}, ECE "
          f"{er['before']['ece_bins']:.2%} -> "
          f"{er['after']['ece_bins']:.2%}, exactitud igual")
    kc = kelly_chip_rounding.analyze()
    print("Kelly fichas (simulacion bankroll $850 ficha $25 "
          "supuestos): stake $85 -> cercano $"
          f"{kc['main']['stake']:.0f} retiene "
          f"{kc['main']['retained']:.1%} de g; arriba $"
          f"{kc['policies']['up']['stake']:.0f} retiene "
          f"{kc['policies']['up']['retained']:.1%}")
    lt = luxury_tax_threshold.analyze()
    print("Umbral impuesto lujo (ilustrativo cap $166,7M "
          "umbral $200M nomina $230M supuestos): impuesto $"
          f"{lt['main']['tax']:.1f}M total $"
          f"{lt['main']['total_cost']:.1f}M, proximo $1 "
          f"cuesta ${lt['main']['marginal_cost']:.2f}; fondo "
          f"${lt['pool']:.0f}M se reparte")
    ps = psl_amortization.analyze()
    print("PSL (ilustrativo $25.000 a 30 anos supuestos): "
          "linea recta $"
          f"{ps['main']['straight_line']:.0f}/ano vs costo "
          f"equivalente ${ps['main']['equivalent_annual']:.0f}"
          f"/ano; PV total ${ps['pv_total']:.0f}")
    erc = ensemble_recalibration_ci.analyze(0)
    print("IC recalibracion (real ATP, bootstrap pareado "
          "B=5.000 semilla 42, a=1,15 congelado): test Brier "
          f"ganancia +{erc['row']['gain']:.6f} IC95 "
          f"[{erc['row']['ci95'][0]:+.6f}, "
          f"{erc['row']['ci95'][1]:+.6f}] cruza cero, "
          f"P(<=0)={erc['row']['p_gain_le_zero']:.1%}")
    kt = kelly_bankroll_tiers.analyze()
    print("Kelly por tramos (simulacion p 55% cuota 2,00 "
          "supuestos): lambda 0,25/0,50/0,75 retiene "
          + "/".join(f"{t['retained']:.1%}" for t in kt['tiers'])
          + f"; acantilado en $1.000 stake "
          f"${kt['cliffs'][0]['stake_below']:.2f} -> "
          f"${kt['cliffs'][0]['stake_at']:.2f}")
    ef = expansion_fee.analyze()
    print("Expansion (ilustrativo fondo $9.000M 30+2 equipos "
          f"cuota $2.000M supuestos): reparto "
          f"${ef['per_team_before']:.0f}M -> "
          f"${ef['per_team_after']:.1f}M, PV dilucion "
          f"${ef['pv_loss']:.0f}M vs cuota recibida "
          f"${ef['fee_share']:.0f}M; equilibrio cuota "
          f"${ef['breakeven_fee']:.0f}M o fondo +"
          f"{ef['breakeven_pool_growth']:.2%}")
    bw = broadcast_window.analyze()
    print("Ventanas TV (ilustrativo 16 partidos supuestos): "
          f"asortativo {bw['assortative']:.2f} vs azar "
          f"{bw['random_expected']:.2f} vs reves "
          f"{bw['reverse']:.2f} puntos; programar bien "
          f"+${bw['value_gain']:.1f}M supuestos "
          f"(+{bw['gain_pct_vs_random']:.1%})")
    wy = ensemble_weights_by_year.analyze(8)
    print("Pesos por ano (real ATP, optimo in-sample anual): "
          f"Elo {wy['stability']['elo']['min']:.2f}-"
          f"{wy['stability']['elo']['max']:.2f} estable, ranking "
          f"{wy['stability']['rank']['min']:.2f}-"
          f"{wy['stability']['rank']['max']:.2f}; 2026 parcial "
          f"ranking {wy['row']['weights']['rank']:.2f} ganancia "
          f"in-sample +{wy['row']['gain_in_sample']:.6f}")
    ks = kelly_correlated_shocks.analyze()
    print("Kelly shocks (simulacion rho=+0.30 supuesto): "
          f"f* {ks['f_star']:.2%} vs ingenuo {ks['naive_f']:.2%}; "
          f"rho=-0.30 f* {ks['ladder'][0]['f_star']:.2%}")
    pi = playin_value.analyze()
    print("Play-in (ilustrativo DP exacto): suma 7-10 "
          f"${pi['total_ev_playin']:.1f}M igual sin play-in; "
          f"acantilado 8->9 ${pi['cliffs'][2]['cliff']:.1f}M "
          f"(sin ${pi['cliffs'][2]['cliff_no_playin']:.0f}M), "
          f"10->11 ${pi['cliffs'][4]['cliff']:.1f}M")
    cp = concession_pricing.analyze()
    print("Concesiones (ilustrativo eps=-1.8 supuesto): "
          f"P* ${cp['p_star']:.2f} vende {cp['q_star']:.0f} > "
          f"capacidad; factible ${cp['p_feasible']:.2f} "
          f"beneficio ${cp['profit_feasible']:.0f} supuestos")
    wf = ensemble_walk_forward.analyze()
    print("Walk-forward (real ATP, ventana expansiva): ganancia "
          f"Brier {wf['pooled']['gain_brier']:+.6f} en 2019-2026, "
          f"{wf['pooled_clean']['gain_brier']:+.6f} en el tramo "
          f"limpio 2022-2026; anos ganados/empatados/perdidos "
          f"{wf['wins']}/{wf['ties']}/{wf['losses']}")
    ki = kelly_income_stream.analyze()
    print("Kelly con ingresos (simulacion y=5% supuesto): "
          f"f* {ki['f_star']:.2%} vs ingenuo {ki['f_naive']:.2%}; "
          f"con capital humano H/B=1 supuesto, "
          f"{ki['f_of_liquid']:.0%} del liquido")
    sf = salary_floor.analyze()
    print("Piso salarial (ilustrativo piso $90M supuesto): sin "
          f"penalizacion tankear a ${sf['free_payroll']:.1f}M gana "
          f"${sf['tanking_gain']:.2f}M supuestos; umbral de "
          f"penalizacion ${sf['penalty_threshold']:.3f} por $1")
    mr = merch_royalty.analyze()
    print("Regalias merch (ilustrativo 200.000 uds. supuestas): "
          f"garantia manda, ${mr['royalty']/1e6:.1f}M supuestos, "
          f"tasa efectiva {mr['effective_rate']:.1%}; equilibrio "
          f"{mr['breakeven_units']:.0f} uds. supuestas")
    eg = ensemble_elo_gap.analyze()
    print("Brecha Elo (real ATP test 2022-2026): ganancia Brier "
          f"{eg['rows'][0]['gain_brier']:+.6f} en 0-25, "
          f"{eg['row']['gain_brier']:+.6f} en 300+ "
          f"(n={eg['row']['n']}); favorito {eg['row']['fav_win_rate']:.1%} "
          f"contra p ensamble {eg['row']['mean_p_fav']:.1%}")
    kb = kelly_borrowing.analyze()
    print("Kelly con deuda (simulacion spread 2% supuesto): "
          f"f* {kb['f_star']:.2f}x vs ingenuo {kb['f_naive']:.2f}x; "
          f"caida al margin call {kb['drop_star']:.1%} vs "
          f"{kb['drop_naive']:.1%}")
    na = naming_auction.analyze()
    print("Subasta naming (ilustrativo n=3 supuesto): reserva "
          f"${na['optimal_reserve']:.0f}M supuestos, ingreso "
          f"${na['revenue_no_reserve']:.1f}M -> "
          f"${na['revenue_optimal']:.1f}M supuestos, P(no vender) "
          f"{na['no_sale_prob']:.1%}")
    np_ = nil_pool.analyze()
    print("Pool NIL (ilustrativo alpha=1 supuesto): top-1 "
          f"{np_['top1_share']:.1%}, mediana ${np_['median_amount']:.2f}M "
          f"supuestos vs ${np_['equal_amount']:.2f}M igualitario, "
          f"Gini {np_['gini']:.2f}")
    lg = ensemble_level_gap.analyze()
    print("Nivel x brecha (real ATP test 2022-2026): G 200+ "
          f"ganancia Brier {lg['row']['gain_brier']:+.6f} "
          f"(n={lg['row']['n']}), M 200+ "
          f"{lg['rows'][5]['gain_brier']:+.6f} "
          f"(n={lg['rows'][5]['n']}); favorito G "
          f"{lg['row']['fav_win_rate']:.1%} contra p ensamble "
          f"{lg['row']['mean_p_fav']:.1%}")
    kv = kelly_stochastic_vol.analyze()
    print("Kelly vol estocastica (simulacion xi=0,50 supuesto): "
          f"f* {kv['f_star']:.2f}x vs ingenuo {kv['f_naive']:.2f}x; "
          f"g {kv['growth_star']:.2%} vs {kv['growth_naive']:.2%} "
          "supuestos")
    bb = broadcast_bundle.analyze()
    print("Derechos TV paquete (ilustrativo n=2 supuesto): "
          f"paquete ${bb['bundle']:.1f}M vs lotes "
          f"${bb['unbundled']:.1f}M supuestos "
          f"({bb['bundle_gain_pct']:+.1%}); n=5 se invierte")
    pl = player_loan_option.analyze()
    print("Cesion con opcion (ilustrativo p=50% supuesta): "
          f"opcion ${pl['option_value']:.2f}M supuestos en PV, "
          f"cuota supuesta ${pl['fee']:.0f}M, cuota justa "
          f"${pl['fair_fee']:.2f}M supuestos")
    sg = ensemble_surface_gap.analyze()
    print("Superficie x brecha (real ATP test 2022-2026): hierba "
          f"100-200 ganancia Brier {sg['row']['gain_brier']:+.6f} "
          f"(n={sg['row']['n']}), dura 0-100 "
          f"{sg['rows'][0]['gain_brier']:+.6f} "
          f"(n={sg['rows'][0]['n']}); favorito hierba "
          f"{sg['row']['fav_win_rate']:.1%} contra p ensamble "
          f"{sg['row']['mean_p_fav']:.1%}")
    kj = kelly_jump_risk.analyze()
    print("Kelly saltos (simulacion lambda=0,10 supuesta, salto "
          f"-30% supuesto): f* {kj['f_star']:.2f}x vs ingenuo "
          f"{kj['f_naive']:.2f}x; g {kj['growth_star']:.2%} vs "
          f"{kj['growth_naive']:.2%} supuestos")
    rb = resale_band.analyze()
    print("Banda reventa (ilustrativo dia 0 supuesto): vendedor "
          f"${rb['seller_ev']:.0f} supuestos vs piso fijo "
          f"${rb['static_seller_ev']:.0f}; tope transfiere "
          f"${rb['cap_transfer_high']:.0f} supuestos")
    sm = sponsorship_makegood.analyze()
    print("Make-good (ilustrativo fee $10M supuesto): rebate "
          f"esperado ${sm['expected_rebate']:.2f}M supuestos vs "
          f"en especie ${sm['expected_in_kind']:.2f}M supuestos")
    fg = ensemble_format_gap.analyze()
    bo5 = fg["summaries"][1]
    bo3 = fg["summaries"][0]
    print("Formato x brecha (real ATP test 2022-2026): Bo5 "
          f"a={bo5['chosen_a']:.2f} Brier "
          f"{bo5['before']['brier']:.6f} -> "
          f"{bo5['after']['brier']:.6f} (n={bo5['before']['n']}), "
          f"Bo3 a={bo3['chosen_a']:.2f} "
          f"{bo3['before']['brier']:.6f} -> "
          f"{bo3['after']['brier']:.6f}")
    kr = kelly_rebalancing.analyze()
    print("Kelly rebalanceo (simulacion kappa=0,50% supuesta, "
          f"tau mensual supuesto): f* {kr['f_star']:.2f}x vs "
          f"ingenuo {kr['f_naive']:.2f}x; g "
          f"{kr['growth_star']:.2%} vs {kr['growth_naive']:.2%} "
          "supuestos")
    pr = psl_resale_fee.analyze()
    print("Reventa PSL (ilustrativo cuota 10% supuesta): neto "
          f"${pr['seller_net']:,.0f} supuestos, equilibrio "
          f"${pr['breakeven_price']:,.0f} supuestos")
    ps = parachute_schedule.analyze()
    print("Parachute (ilustrativo 55/45/20% supuestos): "
          f"PV ${ps['pv_parachute']:.1f}M supuestos, ingreso "
          + "/".join(f"${y['income']:.0f}M" for y in ps["years"])
          + " supuestos")
    bg = ensemble_bo5_gap.analyze()
    bt = bg["summaries"][0]
    print("Bo5 x brecha (real ATP test 2022-2026): a por "
          f"brecha {bg['chosen_a']} Brier agrupado "
          f"{bt['gap']['brier']:.6f} vs a unica 1,52 "
          f"{bt['single']['brier']:.6f} (n={bt['raw']['n']}): "
          "partir no gana")
    kc = kelly_cvar.analyze()
    print("Kelly CVaR (simulacion limite 30% supuesto): "
          f"f* {kc['f_star']:.2f}x vs pleno "
          f"{kc['f_kelly']:.2f}x; g {kc['growth_star']:.2%} vs "
          f"{kc['growth_kelly']:.2%} supuestos")
    re_ = renewal_elasticity.analyze()
    print("Elasticidad renovacion (ilustrativo eps 0,60 "
          f"supuesta, +10% supuesto): renovacion "
          f"{re_['renewal']:.1%} supuesta, ingreso "
          f"${re_['revenue']:.0f} supuestos vs "
          f"${re_['base_revenue']:.0f}; umbral eps=1")
    so = player_sell_on.analyze()
    print("Sell-on (ilustrativo 20% supuesto, futura $30M "
          f"supuesta): total bruto ${so['total_gross']:.1f}M "
          f"vs plusvalia ${so['total_profit']:.1f}M supuestos")
    bs = ensemble_bo3_surface.analyze()
    bt35 = bs["summaries"][0]
    print("Bo3 x superficie (real ATP test 2022-2026): a por "
          f"superficie {bs['chosen_a']} Brier agrupado "
          f"{bt35['surface_m']['brier']:.6f} vs a unica 1,03 "
          f"{bt35['single']['brier']:.6f} (n={bt35['raw']['n']}): "
          "partir tampoco gana")
    kr = kelly_ruin_horizon.analyze()
    print("Kelly ruina (simulacion 200 apuestas supuestas): "
          f"pleno {kr['ruin_full']:.2%} vs medio "
          f"{kr['ruin_half']:.4%} vs doble {kr['ruin_double']:.1%} "
          "supuestos")
    cd = concession_dynamic.analyze()
    print("Concesiones dinamicas (ilustrativo inventario "
          f"30.000 supuesto): beneficio ${cd['profit_dynamic']:,.0f} "
          f"vs precio unico ${cd['profit_static']:,.0f} supuestos")
    ti = transfer_installments.analyze()
    print("Traspaso cuotas (ilustrativo titular $30M supuesto): "
          f"PV cuotas ${ti['pv_installments']:.2f}M, con add-ons "
          f"${ti['pv_total']:.2f}M supuestos vs $26M hoy")
    ecd = ensemble_calibration_drift.analyze()
    print("Calibracion por ano (real ATP): brecha favorito "
          f"positiva 9 anos, deriva "
          f"{ecd['drift']['slope_pp_per_year']:.3f} pp/ano "
          f"(t={ecd['drift']['t']:.2f}): nivel, no tendencia")
    ker = kelly_estimation_robustness.analyze()
    print("Kelly robusto (simulacion sigma supuesta 3pp): "
          f"pleno P(g<0) supuesta {ker['full']['p_negative']:.1%}, "
          f"lambda robusto supuesto {ker['lambda_q10']:.2f}x")
    pep = parking_event_pricing.analyze()
    print("Estacionamiento evento (ilustrativo capacidad "
          f"supuesta 1.800): llenar ${pep['fill']['price']:.2f} "
          f"vs beneficio ${pep['profit_max']['price']:.2f} vs "
          f"social ${pep['social']['price']:.2f} supuestos")
    atc = academy_training_compensation.analyze()
    print("Compensacion academia (ilustrativo 9 anos supuestos): "
          f"${atc['fee']:,.0f} supuestos, cubre "
          f"{atc['coverage']:.1%} supuesto de la cohorte supuesta")
    edsy = ensemble_drift_surface_year.analyze()
    print("Deriva superficie x ano (real ATP): hierba "
          f"{edsy['drift']['slope_pp_per_year']:.3f} pp/ano "
          f"(t={edsy['drift']['t']:.2f}), brecha test "
          f"+{edsy['pooled'][1]['gap'] * 100:.2f} pp; dura y "
          "arcilla al reves")
    ktcc = kelly_tax_costs_combined.analyze()
    print("Kelly impuestos+costos (simulacion tau supuesto "
          f"20% anual): f* supuesta {ktcc['both']['f_star']:.1%} "
          f"g supuesto {ktcc['both']['growth']:.3%}/apuesta; "
          "retenido por apuesta supuesto f* cero")
    hpp = hospitality_package_pricing.analyze()
    print("Paquete hospitality (ilustrativo capacidad "
          f"supuesta 50): precio supuesto "
          f"${hpp['optimal']['price']:,.0f}, beneficio supuesto "
          f"${hpp['optimal']['profit']:,.0f}, incremental "
          f"supuesto ${hpp['incremental_profit']:,.0f}")
    bbc = buyback_clause.analyze()
    print("Buyback (ilustrativo strike supuesto $30M): opcion "
          f"supuesta PV ${bbc['option']['present_value']:.2f}M "
          f"supuestos, total supuesto "
          f"${bbc['total_with_clause']:.2f}M vs $20M supuestos")
    eag = ensemble_age_gap.analyze()
    print("Brecha de edad (real ATP): favorito 6-9 anos "
          f"mas viejo brecha test {eag['rows'][1]['gap'] * 100:.2f} pp; "
          "favorito 4+ mas joven +5.12 pp, 4+ mas viejo "
          "-4.53 pp")
    ksf = kelly_stopping_floor.analyze()
    print("Kelly parada (simulacion piso supuesto $500): "
          f"desde $1.000 supuestos parada supuesta "
          f"{ksf['base']['stop_prob']:.2%}, minimo supuesto "
          f"1% ${ksf['min_bankrolls'][1]['bankroll']:,.0f} "
          "supuestos")
    sl = suite_lease.analyze()
    print("Suite lease (ilustrativo arrendamiento "
          f"supuesto $164.000): equilibrio supuesto "
          f"{sl['breakeven_used']:.2f} partidos supuestos, "
          f"ahorro supuesto a 30 usos ${sl['saving_lease']:,.0f}")
    lo = loan_obligation.analyze()
    print("Cesion obligacion (ilustrativo obligacion "
          f"supuesta $18M): PV supuesto ${lo['pv_cost']:.2f}M "
          f"supuestos, sobrepago esperado supuesto "
          f"${lo['expected_overpay_pv']:.2f}M supuestos")
    ehg = ensemble_height_gap.analyze()
    print("Brecha de altura (real ATP): favorito 7-10 cm "
          f"mas alto brecha test {ehg['rows'][1]['gap'] * 100:.2f} pp; "
          "favorito 7+ mas alto +1.99 pp, 7+ mas bajo "
          "+0.71 pp")
    kcl = kelly_correlated_limit.analyze()
    print("Kelly limite agregado (simulacion limite "
          "supuesto 8%): reparto supuesto "
          f"{kcl['capped']['f1']:.0%} + {kcl['capped']['f2']:.0%} "
          f"supuestos, g supuesto {kcl['capped']['growth']:.3%}")
    csl = club_seat_license.analyze()
    print("Licencia club (ilustrativo cuota supuesta "
          f"$6.000): PV supuesto ${csl['csl_pv']:,.0f} "
          "supuestos, amenidades supuestas de equilibrio "
          f"${csl['amenity_breakeven_vs_psl']:,.0f} supuestos")
    rc = release_clause.analyze()
    print("Clausula rescision (ilustrativo clausula "
          f"supuesta $25M): total PV supuesto "
          f"${rc['chosen']['total_pv']:.2f}M supuestos")
    erg = ensemble_rank_gap.analyze()
    print("Brecha de ranking (real ATP): favorito ranking "
          f"4-8x mejor brecha test {erg['rows'][1]['gap'] * 100:.2f} pp; "
          "8x+ +2.75 pp, peor ranking -2.25 pp")
    ktf = kelly_tier_fees.analyze()
    print("Kelly tramos+comisiones (simulacion bankroll "
          f"supuesto $1.000): f* supuesta {ktf['chosen']['f_star']:.2%} "
          f"supuesta, g supuesto {ktf['chosen']['growth']:.3%} supuesto")
    ne = naming_escalator.analyze()
    print("Naming escalador (ilustrativo collar supuesto "
          f"1-4%): PV supuesto ${ne['pv_collared']:.1f}M supuestos "
          f"contra ${ne['pv_uncapped']:.1f}M supuestos sin collar supuesto")
    acc = agent_commission_cap.analyze()
    print("Tope comision agente (ilustrativo contrato "
          f"supuesto $40M): comision supuesta ${acc['fee']:.1f}M "
          f"supuestos, tasa efectiva supuesta {acc['effective_rate']:.2%} supuesta")
    esg = ensemble_seed_gap.analyze()
    print("Brecha de siembra (ATP real, favorito sembrado "
          f"contra rival sin semilla): test "
          f"{esg['rows'][1]['gap']:+.2%} (n={esg['rows'][1]['n']}), "
          f"validacion {esg['rows'][0]['gap']:+.2%}")
    ks = kelly_slippage.analyze()
    print("Kelly slippage (simulador slippage supuesto 2%): "
          f"f* supuesta {ks['chosen']['f_star']:.2%} supuesta, "
          f"g supuesto {ks['chosen']['growth']:.3%} supuesto")
    jsc = jersey_sponsorship_cpm.analyze()
    print("CPM camiseta (ilustrativo fee supuesto $8M): CPM "
          f"supuesto atento ${jsc['chosen']['attentive_cpm']:.2f} "
          "supuesto")
    irb = image_rights_buyout.analyze()
    print("Buyout imagen (ilustrativo buyout supuesto $5M): "
          f"PV supuesto regalia supuesta ${irb['pv_royalty']:.2f}M "
          "supuestos")
    eet = ensemble_entry_type.analyze()
    print("Tipo de entrada (ATP real, favorito Q contra "
          f"rival directo): test {eet['rows'][1]['gap']:+.2%} "
          f"(n={eet['rows'][1]['n']}), "
          f"validacion {eet['rows'][0]['gap']:+.2%}")
    kmp = kelly_max_payout.analyze()
    print("Kelly pago maximo (simulador tope supuesto "
          f"$1.000): f supuesta {kmp['chosen']['f_used']:.2%} "
          f"supuesta, g supuesto {kmp['chosen']['growth']:.3%} "
          "supuesto")
    tks = training_kit_sponsorship.analyze()
    print("Ropa entrenamiento (ilustrativo fee supuesto "
          "$1,8M): CPM supuesto incremental atento "
          f"${tks['chosen']['incremental_attentive_cpm']:.2f} "
          "supuesto")
    docr = documentary_rights.analyze()
    print("Documental (ilustrativo pago unico supuesto "
          f"$2,5M): PV supuesto participacion supuesta "
          f"${docr['pv_share']:.2f}M supuestos")
    eh = ensemble_handedness.analyze()
    print("Cruce de manos (ATP real, favorito L contra "
          f"rival L): test {eh['rows'][1]['gap']:+.2%} "
          f"(n={eh['rows'][1]['n']}), "
          f"validacion {eh['rows'][0]['gap']:+.2%}")
    ksl = kelly_settlement_lag.analyze()
    print("Kelly rezago (simulador rezago supuesto "
          f"14 dias): f supuesta {ksl['chosen']['f_used']:.2%} "
          f"supuesta, g supuesto {ksl['chosen']['growth']:.3%} "
          "supuesto")
    ss = sleeve_sponsorship.analyze()
    print("Manga (ilustrativo fee supuesto "
          "$0,9M): CPM supuesto union atento "
          f"${ss['chosen']['union_attentive_cpm']:.2f} "
          "supuesto")
    pr = podcast_rights.analyze()
    print("Podcast (ilustrativo licencia supuesta "
          f"$1,2M): PV supuesto participacion supuesta "
          f"${pr['pv_share']:.2f}M supuestos")
    etr = ensemble_tournament_round.analyze()
    print("Ronda torneo (ATP real, temprana contra tardia): "
          f"test {etr['headline'][4]['gap']:+.2%} contra "
          f"{etr['headline'][5]['gap']:+.2%}; final "
          f"validacion {etr['rows'][0]['gap']:+.2%} a test "
          f"{etr['rows'][1]['gap']:+.2%}")
    kwf = kelly_withdrawal_fees.analyze()
    print("Kelly comision retiro (simulador comision supuesta "
          f"fija $15): optimo supuesto {kwf['best']['k']} "
          f"retiros supuestos, PV supuesto "
          f"${kwf['best']['pv_net']:,.0f} supuestos")
    shs = shorts_sponsorship.analyze()
    print("Shorts (ilustrativo fee supuesto $0,6M): CPM "
          "supuesto atento por estado supuesto "
          f"${shs['chosen']['state_attentive_cpm']:.2f} supuesto")
    rdr = radio_rights.analyze()
    print("Radio (ilustrativo licencia supuesta $0,8M): PV "
          "supuesto participacion supuesta "
          f"${rdr['pv_share']:.2f}M supuestos")
    eds = ensemble_draw_size.analyze()
    print("Tamano cuadro (ATP real, grande contra chico): "
          f"test {eds['headline'][4]['gap']:+.2%} contra "
          f"{eds['headline'][5]['gap']:+.2%}; 128 solo test "
          f"{eds['rows'][1]['gap']:+.2%}")
    kdb = kelly_deposit_bonus.analyze()
    print("Kelly bono deposito (simulador bono supuesto "
          f"$500 supuestos a 10x supuesto): valor supuesto "
          f"neto ${kdb['chosen']['net_value']:,.0f} "
          "supuestos")
    soc = socks_sponsorship.analyze()
    print("Calcetines (ilustrativo fee supuesto "
          "$0,25M): CPM supuesto atento ocluido "
          f"${soc['chosen']['occluded_attentive_cpm']:.2f} "
          "supuesto")
    afr = archive_footage_rights.analyze()
    print("Archivo (ilustrativo licencia supuesta "
          "$1,0M): PV supuesto participacion supuesta "
          f"${afr['pv_share']:.2f}M supuestos")
    eip = ensemble_indoor_proxy.analyze()
    print("Indoor proxy (ATP real, indoor contra resto): "
          f"test {eip['headline'][2]['gap']:+.2%} contra "
          f"{eip['headline'][3]['gap']:+.2%}; Paris solo "
          f"test {eip['rows'][1]['gap']:+.2%}")
    kfb = kelly_free_bet.analyze()
    print("Kelly free bet (simulador token supuesto "
          "$100 supuestos a cuota supuesta 4,0 supuesta): "
          "valor supuesto "
          f"${kfb['chosen']['expected_value']:.2f} supuestos")
    wks = warmup_kit_sponsorship.analyze()
    print("Calentamiento (ilustrativo fee supuesto "
          "$0,40M): CPM supuesto atento "
          f"${wks['chosen']['warmup_attentive_cpm']:.2f} "
          "supuesto")
    hcr = highlights_clip_rights.analyze()
    print("Highlights (ilustrativo licencia supuesta "
          "$0,50M): PV supuesto participacion supuesta "
          f"${hcr['pv_share']:.2f}M supuestos")
    ems = ensemble_month_season.analyze(1)
    print("Mes/temporada (ATP real, abr-jun contra jul-sep): "
          f"test {ems['headline'][5]['gap']:+.2%} contra "
          f"{ems['headline'][6]['gap']:+.2%}; abr-jun solo "
          f"test {ems['rows'][1]['gap']:+.2%}")
    kcb = kelly_cashback.analyze()
    print("Kelly cashback (simulador cashback supuesto "
          "10 % supuesto): Kelly supuesto "
          f"{kcb['chosen']['kelly']:.2%} supuesto contra "
          f"{kcb['plain']['kelly']:.2%} supuesto")
    bal = ball_sponsorship.analyze()
    print("Balon (ilustrativo fee supuesto "
          "$0,45M): CPM supuesto atento "
          f"${bal['chosen']['ball_attentive_cpm']:.2f} "
          "supuesto")
    drf = data_rights_feed.analyze()
    print("Datos/feed (ilustrativo licencia supuesta "
          "$1,6M): PV supuesto participacion supuesta "
          f"${drf['pv_share']:.2f}M supuestos")
    est = ensemble_surface_transition.analyze(1)
    print("Transicion superficie (ATP real, proxy "
          "abr/jun/jul): "
          f"test {est['headline'][2]['gap']:+.2%} contra "
          f"estable {est['headline'][3]['gap']:+.2%}")
    kob = kelly_odds_boost.analyze()
    print("Kelly odds boost (simulador boost supuesto "
          "25 % supuesto): Kelly supuesto "
          f"{kob['chosen']['kelly']:.2%} supuesto contra "
          f"{kob['plain']['kelly']:.2%} supuesto")
    glo = glove_sponsorship.analyze()
    print("Guante (ilustrativo fee supuesto "
          "$0,30M): CPM supuesto atento "
          f"${glo['chosen']['glove_attentive_cpm']:.2f} "
          "supuesto")
    bdr = betting_data_rights.analyze()
    print("Datos apuestas (ilustrativo licencia supuesta "
          "$2,0M): PV supuesto participacion supuesta "
          f"${bdr['pv_share']:.2f}M supuestos")
    ebs = ensemble_bestof_surface.analyze(5)
    print("Formato x superficie (ATP real, Bo5 hierba): "
          f"test {ebs['rows'][1]['gap']:+.2%} contra Bo3 "
          f"hierba {ebs['headline'][2]['gap']:+.2%}")
    kep = kelly_early_payout.analyze()
    print("Kelly pago anticipado (simulador rescate supuesto "
          "5 pp supuestos): Kelly supuesto "
          f"{kep['chosen']['kelly']:.2%} supuesto contra "
          f"{kep['plain']['kelly']:.2%} supuesto")
    bot = boot_sponsorship.analyze()
    print("Botas (ilustrativo fee supuesto "
          "$0,25M): CPM supuesto atento "
          f"${bot['chosen']['boot_attentive_cpm']:.2f} "
          "supuesto")
    sdr = scouting_data_rights.analyze()
    print("Datos scouting (ilustrativo licencia supuesta "
          "$0,8M): PV supuesto participacion supuesta "
          f"${sdr['pv_share']:.2f}M supuestos")
    ebr = ensemble_bestof_round.analyze(5)
    print("Formato x ronda (ATP real, Bo5 media): "
          f"test {ebr['rows'][1]['gap']:+.2%} contra Bo3 "
          f"media {ebr['headline'][1]['gap']:+.2%}")
    kvp = kelly_void_push.analyze()
    print("Kelly push (simulador push supuesto "
          "10 % supuesto): Kelly supuesto "
          f"{kvp['chosen']['kelly']:.2%} supuesto contra "
          f"{kvp['plain']['kelly']:.2%} supuesto")
    sgs = shin_guard_sponsorship.analyze()
    print("Espinilleras (ilustrativo fee supuesto "
          "$0,15M): CPM supuesto atento "
          f"${sgs['chosen']['shin_guard_attentive_cpm']:.2f} "
          "supuesto")
    pdr = performance_data_rights.analyze()
    print("Datos rendimiento (ilustrativo licencia supuesta "
          "$1,2M): PV supuesto participacion supuesta "
          f"${pdr['pv_share']:.2f}M supuestos")
    ebe = ensemble_bestof_entry.analyze(5)
    print("Formato x entrada (ATP real, Bo5 Q): "
          f"test {ebe['rows'][1]['gap']:+.2%} contra Bo3 "
          f"Q {ebe['headline'][1]['gap']:+.2%}")
    kdc = kelly_double_chance.analyze()
    print("Kelly doble oportunidad (simulador vista "
          "supuesta 1X2): Kelly supuesto draw-no-bet "
          f"supuesto {kdc['chosen']['draw_no_bet']['kelly']:.2%} "
          "supuesto contra local supuesta "
          f"{kdc['chosen']['home']['kelly']:.2%} supuesto")
    cas = captain_armband_sponsorship.analyze()
    print("Brazalete (ilustrativo fee supuesto "
          "$0,60M): CPM supuesto atento "
          f"${cas['chosen']['armband_attentive_cpm']:.2f} "
          "supuesto")
    bio = biometric_data_rights.analyze()
    print("Datos biometricos (ilustrativo licencia "
          "supuesta $0,7M): PV supuesto participacion "
          f"supuesta ${bio['pv_share']:.2f}M supuestos")
    ebh = ensemble_bestof_handedness.analyze(2)
    print("Formato x manos (ATP real, Bo3 L-L): "
          f"test {ebh['rows'][1]['gap']:+.2%} contra Bo5 "
          f"L-L {ebh['headline'][6]['gap']:+.2%} "
          f"(n={ebh['headline'][6]['n']}, celda chica)")
    kah = kelly_asian_handicap.analyze()
    print("Kelly handicap asiatico (simulador margen "
          "supuesto): Kelly supuesto -0,75 supuesto "
          f"{kah['chosen']['-0.75']['kelly']:.2%} supuesto "
          "contra -1,25 supuesto "
          f"{kah['chosen']['-1.25']['kelly']:.2%} supuesto")
    rks = referee_kit_sponsorship.analyze()
    print("Kit arbitral (ilustrativo fee supuesto "
          "$0,35M): CPM supuesto atento "
          f"${rks['chosen']['referee_kit_attentive_cpm']:.2f} "
          "supuesto")
    ovd = officiating_var_data_rights.analyze()
    print("Datos VAR (ilustrativo licencia supuesta "
          "$0,9M): PV supuesto participacion supuesta "
          f"${ovd['pv_share']:.2f}M supuestos")
    eba = ensemble_bestof_age_gap.analyze(3)
    print("Formato x edad (ATP real, Bo3 fav 4+ viejo): "
          f"test {eba['rows'][1]['gap']:+.2%} contra Bo5 "
          f"fav 4+ viejo {eba['headline'][7]['gap']:+.2%} "
          f"(n={eba['headline'][7]['n']})")
    kou = kelly_over_under_totals.analyze()
    print("Kelly over/under (simulador lambda supuesto): "
          "Kelly supuesto over supuesto 2,5 supuesto "
          f"{kou['chosen']['over_2_5']['kelly']:.2%} supuesto "
          "contra under supuesto 2,5 supuesto "
          f"{kou['chosen']['under_2_5']['kelly']:.2%} supuesto")
    mas = mascot_sponsorship.analyze()
    print("Mascota (ilustrativo fee supuesto "
          "$0,45M): CPM supuesto atento "
          f"${mas['chosen']['mascot_attentive_cpm']:.2f} "
          "supuesto")
    vdr = venue_data_rights.analyze()
    print("Datos estadio (ilustrativo licencia supuesta "
          "$1,1M): PV supuesto participacion supuesta "
          f"${vdr['pv_share']:.2f}M supuestos")
    ebht = ensemble_bestof_height_gap.analyze(7)
    print("Formato x altura (ATP real, Bo5 fav 7+ alto): "
          f"test {ebht['rows'][1]['gap']:+.2%} contra Bo3 "
          f"fav 7+ alto {ebht['headline'][3]['gap']:+.2%} "
          f"(n={ebht['rows'][1]['n']})")
    kb = kelly_btts.analyze()
    print("Kelly BTTS (simulador lambdas supuestos): "
          "Kelly supuesto ambos supuestos "
          f"{kb['chosen']['btts_yes']['kelly']:.2%} supuesto "
          "contra combo supuesto over supuesto "
          f"{kb['chosen']['btts_over']['kelly']:.2%} supuesto")
    dcs = dance_cheer_sponsorship.analyze()
    print("Baile/porras (ilustrativo fee supuesto "
          "$0,30M): CPM supuesto atento "
          f"${dcs['chosen']['dance_attentive_cpm']:.2f} "
          "supuesto")
    fcd = fan_crm_data_rights.analyze()
    print("Datos aficionados (ilustrativo licencia "
          "supuesta $0,85M): PV supuesto participacion "
          f"supuesta ${fcd['pv_share']:.2f}M supuestos")
    ebrg = ensemble_bestof_rank_gap.analyze(7)
    print("Formato x ranking (ATP real, Bo5 fav ranking "
          "4x+ mejor): "
          f"test {ebrg['rows'][1]['gap']:+.2%} contra Bo3 "
          f"fav ranking 4x+ mejor {ebrg['headline'][3]['gap']:+.2%} "
          f"(n={ebrg['rows'][1]['n']})")
    kcs = kelly_correct_score.analyze()
    print("Kelly marcador exacto (simulador lambdas "
          "supuestos): "
          "Kelly supuesto 1-0 supuesto "
          f"{kcs['chosen']['1-0']['kelly']:.2%} supuesto "
          "contra 1-1 supuesto "
          f"{kcs['chosen']['1-1']['kelly']:.2%} supuesto")
    tes = tunnel_entrance_sponsorship.analyze()
    print("Tunel/entrada (ilustrativo fee supuesto "
          "$0,60M): CPM supuesto atento "
          f"${tes['chosen']['tunnel_attentive_cpm']:.2f} "
          "supuesto")
    tdr = ticketing_data_rights.analyze()
    print("Datos boleteria (ilustrativo licencia "
          "supuesta $0,68M): PV supuesto participacion "
          f"supuesta ${tdr['pv_share']:.2f}M supuestos")
    ebsg = ensemble_bestof_seed_gap.analyze(5)
    print("Formato x siembra (ATP real, Bo5 favorito "
          "sembrado contra rival sin semilla): "
          f"test {ebsg['rows'][1]['gap']:+.2%} contra Bo3 "
          f"{ebsg['headline'][0]['gap']:+.2%} "
          f"(n={ebsg['rows'][1]['n']})")
    kas = kelly_anytime_scorer.analyze()
    print("Kelly goleador (simulador lambda supuesto): "
          "Kelly supuesto delantero supuesto "
          f"{kas['chosen']['delantero']['kelly']:.2%} supuesto "
          "contra extremo supuesto "
          f"{kas['chosen']['extremo']['kelly']:.2%} supuesto")
    dbs = dugout_bench_sponsorship.analyze()
    print("Banquillo/dugout (ilustrativo fee supuesto "
          "$0,85M): CPM supuesto atento "
          f"${dbs['chosen']['dugout_attentive_cpm']:.2f} "
          "supuesto")
    cdr = concessions_data_rights.analyze()
    print("Datos concesiones (ilustrativo licencia "
          "supuesta $0,52M): PV supuesto participacion "
          f"supuesta ${cdr['pv_share']:.2f}M supuestos")
    ebip = ensemble_bestof_indoor_proxy.analyze(0)
    print("Formato x indoor proxy (ATP real, Bo3 indoor "
          "proxy): "
          f"test {ebip['rows'][1]['gap']:+.2%} contra Bo5 "
          f"indoor proxy test "
          f"{ebip['headline'][2]['gap']:+.2%} "
          f"(n={ebip['headline'][2]['n']}, validacion n=0)")
    kfs = kelly_first_scorer.analyze()
    print("Kelly primer goleador (simulador lambda "
          "supuesto): "
          f"Kelly supuesto delantero supuesto "
          f"{kfs['chosen']['delantero']['kelly']:.2%} supuesto "
          f"contra extremo supuesto "
          f"{kfs['chosen']['extremo']['kelly']:.2%} supuesto")
    wbs = warmup_bib_sponsorship.analyze()
    print("Peto calentamiento (ilustrativo fee supuesto "
          "$0,18M): CPM supuesto atento "
          f"${wbs['chosen']['bib_attentive_cpm']:.2f} "
          "supuesto")
    pdr = parking_data_rights.analyze()
    print("Datos estacionamiento (ilustrativo licencia "
          "supuesta $0,38M): PV supuesto participacion "
          f"supuesta ${pdr['pv_share']:.2f}M supuestos")
    ebms = ensemble_bestof_month_season.analyze(5)
    print("Formato x mes/temporada (ATP real, Bo5 abr-jun): "
          f"test {ebms['rows'][1]['gap']:+.2%} contra Bo3 "
          f"jul-sep test {ebms['headline'][2]['gap']:+.2%} "
          f"(n={ebms['rows'][1]['n']})")
    kls = kelly_last_scorer.analyze()
    print("Kelly ultimo goleador (simulador lambda "
          "supuesto): Kelly supuesto delantero supuesto "
          f"{kls['chosen']['delantero']['kelly']:.2%} supuesto "
          "contra extremo supuesto "
          f"{kls['chosen']['extremo']['kelly']:.2%} supuesto")
    mbs = media_backdrop_sponsorship.analyze()
    print("Fondo de medios/backdrop (ilustrativo fee "
          "supuesto $0,42M): CPM supuesto atento "
          f"${mbs['chosen']['backdrop_attentive_cpm']:.2f} "
          "supuesto")
    rmdr = retail_merch_data_rights.analyze()
    print("Datos retail/merch (ilustrativo licencia "
          "supuesta $0,46M): PV supuesto participacion "
          f"supuesta ${rmdr['pv_share']:.2f}M supuestos")
    ebst = ensemble_bestof_surface_transition.analyze(5)
    print("Formato x transicion superficie (ATP real, Bo5 jun): "
          f"test {ebst['rows'][1]['gap']:+.2%} contra Bo3 "
          f"jul mixto test {ebst['headline'][2]['gap']:+.2%} "
          f"(n={ebst['rows'][1]['n']}, Bo5 abr test n=0)")
    kcs = kelly_clean_sheet.analyze()
    print("Kelly porteria a cero (simulador lambda "
          "supuesto): Kelly supuesto local supuesto "
          f"{kcs['chosen']['local']['kelly']:.2%} supuesto "
          "contra ninguna supuesta "
          f"{kcs['chosen']['ninguna']['kelly']:.2%} supuesto")
    mzs = mixed_zone_sponsorship.analyze()
    print("Zona mixta (ilustrativo fee supuesto "
          "$0,26M): CPM supuesto atento "
          f"${mzs['chosen']['mixed_zone_attentive_cpm']:.2f} "
          "supuesto")
    lpdr = loyalty_program_data_rights.analyze()
    print("Datos lealtad (ilustrativo licencia "
          "supuesta $0,52M): PV supuesto participacion "
          f"supuesta ${lpdr['pv_share']:.2f}M supuestos")
    ese = ensemble_surface_entry.analyze(5)
    print("Superficie x entrada (ATP real, arcilla Q): "
          f"test {ese['rows'][1]['gap']:+.2%} contra dura Q "
          f"test {ese['headline'][1]['gap']:+.2%} "
          f"(n={ese['rows'][1]['n']}, hierba WC voltea)")
    kwn = kelly_win_to_nil.analyze()
    print("Kelly ganar a cero (simulador lambda "
          "supuesto): Kelly supuesto local supuesto "
          f"{kwn['chosen']['local']['kelly']:.2%} supuesto "
          "contra ninguno supuesto "
          f"{kwn['chosen']['ninguno']['kelly']:.2%} supuesto")
    sts = stadium_tour_sponsorship.analyze()
    print("Tour estadio (ilustrativo fee "
          "supuesto $0,08M): CPM supuesto atento "
          f"${sts['chosen']['stadium_tour_attentive_cpm']:.2f} "
          "supuesto")
    mdr = museum_data_rights.analyze()
    print("Datos museo (ilustrativo licencia "
          "supuesta $0,40M): PV supuesto participacion "
          f"supuesta ${mdr['pv_share']:.2f}M supuestos")
    esh = ensemble_surface_handedness.analyze(6)
    print("Superficie x manos (ATP real, arcilla L-L): "
          f"test {esh['rows'][1]['gap']:+.2%} contra dura L-L "
          f"validacion {esh['bins'][0]['gap']:+.2%} "
          f"(n={esh['rows'][1]['n']}, hierba R-R replica)")
    kd = kelly_draw.analyze()
    print("Kelly empate (simulador lambda "
          "supuesto): Kelly supuesto empate supuesto "
          f"{kd['chosen']['empate']['kelly']:.2%} supuesto "
          "contra con goles supuestos "
          f"{kd['chosen']['empate_con_goles']['kelly']:.2%} supuesto")
    acs = academy_sponsorship.analyze()
    print("Academia (ilustrativo fee "
          "supuesto $0,05M): CPM supuesto atento "
          f"${acs['chosen']['academy_attentive_cpm']:.2f} "
          "supuesto")
    ydr = youth_data_rights.analyze()
    print("Datos juveniles (ilustrativo licencia "
          "supuesta $0,20M, consentimiento supuesto "
          "declarado supuesto 72%): PV supuesto "
          f"participacion supuesta ${ydr['pv_share']:.2f}M supuestos")
    esa = ensemble_surface_age_gap.analyze(8)
    print("Superficie x edad (ATP real, hierba viejo): "
          f"test {esa['rows'][1]['gap']:+.2%} contra arcilla viejo "
          f"test {esa['headline'][5]['gap']:+.2%} "
          f"(n={esa['rows'][1]['n']}, joven replica)")
    khf = kelly_half_full.analyze()
    print("Kelly descanso/final (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto 1/1 supuesto "
          f"{khf['chosen']['uno_uno']['kelly']:.2%} supuesto "
          "contra X/1 supuesto "
          f"{khf['chosen']['equis_uno']['kelly']:.2%} supuesto")
    fds = foundation_sponsorship.analyze()
    print("Fundacion (ilustrativo fee "
          "supuesto $0,15M): CPM supuesto atento "
          f"${fds['chosen']['foundation_attentive_cpm']:.2f} "
          "supuesto")
    cdr = community_data_rights.analyze()
    print("Datos comunitarios (ilustrativo licencia "
          "supuesta $0,28M, adhesion supuesta "
          "declarada supuesta 58%): PV supuesto "
          f"participacion supuesta ${cdr['pv_share']:.2f}M supuestos")
    esh = ensemble_surface_height_gap.analyze(6)
    print("Superficie x altura (ATP real, hierba alto): "
          f"test {esh['rows'][1]['gap']:+.2%} contra arcilla alto "
          f"test {esh['headline'][3]['gap']:+.2%} "
          f"(n={esh['rows'][1]['n']}, altura paga en hierba/dura)")
    kbh = kelly_both_halves.analyze()
    print("Kelly ambas mitades (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto equipo supuesto ambas supuestas "
          f"{kbh['chosen']['equipo_ambas']['kelly']:.2%} supuesto "
          "contra marca supuesto ambas supuestas "
          f"{kbh['chosen']['marca_ambas']['kelly']:.2%} supuesto")
    cms = charity_match_sponsorship.analyze()
    print("Partido benefico (ilustrativo fee "
          "supuesto $0,22M): CPM supuesto atento "
          f"${cms['chosen']['charity_attentive_cpm']:.2f} "
          "supuesto")
    vdr = volunteer_data_rights.analyze()
    print("Datos voluntarios (ilustrativo licencia "
          "supuesta $0,18M, adhesion supuesta "
          "declarada supuesta 66%): PV supuesto "
          f"participacion supuesta ${vdr['pv_share']:.2f}M supuestos")
    esr = ensemble_surface_rank_gap.analyze(11)
    print("Superficie x ranking (ATP real, hierba 4x+): "
          f"test {esr['rows'][1]['gap']:+.2%} contra dura 4x+ "
          f"test {esr['headline'][3]['gap']:+.2%} "
          f"(n={esr['rows'][1]['n']}, ranking infraponderado "
          "en todas las superficies)")
    kwe = kelly_win_either_half.analyze()
    print("Kelly alguna mitad (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto equipo supuesto alguna supuesta "
          f"{kwe['chosen']['equipo_alguna']['kelly']:.2%} supuesto "
          "contra marca supuesto alguna supuesta "
          f"{kwe['chosen']['marca_alguna']['kelly']:.2%} supuesto")
    tms = testimonial_sponsorship.analyze()
    print("Partido homenaje (ilustrativo fee "
          "supuesto $0,18M): CPM supuesto atento "
          f"${tms['chosen']['testimonial_attentive_cpm']:.2f} "
          "supuesto")
    sdr = staff_data_rights.analyze()
    print("Datos personal (ilustrativo licencia "
          "supuesta $0,30M, adhesion supuesta "
          "declarada supuesta 60%): PV supuesto "
          f"participacion supuesta ${sdr['pv_share']:.2f}M supuestos")
    ess = ensemble_surface_seed_gap.analyze(10)
    print("Superficie x siembra (ATP real, hierba sembrado): "
          f"test {ess['rows'][1]['gap']:+.2%} contra dura sembrado "
          f"test {ess['headline'][0]['gap']:+.2%} "
          f"(n={ess['rows'][1]['n']}, prima de siembra en hierba)")
    kse = kelly_score_either_half.analyze()
    print("Kelly marca alguna mitad (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto equipo supuesto marca supuesto alguna "
          f"supuesta {kse['chosen']['equipo_marca_alguna']['kelly']:.2%} supuesto "
          "contra nadie supuesto marca supuesto alguna "
          f"supuesta {kse['chosen']['nadie_marca_alguna']['kelly']:.2%} supuesto")
    lms = legends_match_sponsorship.analyze()
    print("Partido leyendas (ilustrativo fee "
          "supuesto $0,21M): CPM supuesto atento "
          f"${lms['chosen']['legends_attentive_cpm']:.2f} "
          "supuesto")
    mdr = medical_data_rights.analyze()
    print("Datos medicos (ilustrativo licencia "
          "supuesta $0,42M, consentimiento supuesto "
          "declarado supuesto 45%): PV supuesto "
          f"participacion supuesta ${mdr['pv_share']:.2f}M supuestos")
    esdz = ensemble_surface_draw_size.analyze(8)
    print("Superficie x cuadro (ATP real, hierba grande): "
          f"test {esdz['rows'][1]['gap']:+.2%} contra dura grande "
          f"test {esdz['headline'][0]['gap']:+.2%} "
          f"(n={esdz['rows'][1]['n']}, cuadro grande en hierba)")
    ksbh = kelly_score_both_halves.analyze()
    print("Kelly marca ambas mitades (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto equipo supuesto marca supuesto ambas "
          f"supuestas {ksbh['chosen']['equipo_marca_ambas']['kelly']:.2%} supuesto "
          "contra alguno supuesto marca supuesto ambas "
          f"supuestas {ksbh['chosen']['alguno_marca_ambas']['kelly']:.2%} supuesto")
    rms = reunion_match_sponsorship.analyze()
    print("Partido reencuentro (ilustrativo fee "
          "supuesto $0,16M): CPM supuesto atento "
          f"${rms['chosen']['reunion_attentive_cpm']:.2f} "
          "supuesto")
    psdr = performance_staff_data_rights.analyze()
    print("Datos personal rendimiento (ilustrativo licencia "
          "supuesta $0,34M, adhesion supuesta "
          "declarada supuesta 55%): PV supuesto "
          f"participacion supuesta ${psdr['pv_share']:.2f}M supuestos")
    esip = ensemble_surface_indoor_proxy.analyze(0)
    print("Superficie x indoor proxy (ATP real, dura indoor "
          "proxy): "
          f"test {esip['rows'][1]['gap']:+.2%} contra dura resto "
          f"test {esip['headline'][1]['gap']:+.2%} "
          f"(n={esip['rows'][1]['n']}, prima indoor en dura)")
    kgbh = kelly_goal_both_halves.analyze()
    print("Kelly gol ambas mitades (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto gol supuesto ambas supuestas "
          f"{kgbh['chosen']['gol_ambas']['kelly']:.2%} supuesto "
          "contra gol supuesto alguna supuesta "
          f"{kgbh['chosen']['gol_alguna']['kelly']:.2%} supuesto")
    fms = farewell_match_sponsorship.analyze()
    print("Partido despedida (ilustrativo fee "
          "supuesto $0,19M): CPM supuesto atento "
          f"${fms['chosen']['farewell_attentive_cpm']:.2f} "
          "supuesto")
    codr = coaching_data_rights.analyze()
    print("Datos cuerpo tecnico (ilustrativo licencia "
          "supuesta $0,38M, adhesion supuesta "
          "declarada supuesta 50%): PV supuesto "
          f"participacion supuesta ${codr['pv_share']:.2f}M supuestos")
    esm = ensemble_surface_month.analyze(30)
    print("Superficie x mes (ATP real, hierba jul): "
          f"test {esm['rows'][1]['gap']:+.2%} contra hierba jun "
          f"test {esm['headline'][-2]['gap']:+.2%} "
          f"(n={esm['rows'][1]['n']}, ventana de hierba)")
    kngh = kelly_no_goal_both_halves.analyze()
    print("Kelly sin gol ambas mitades (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto sin gol supuesto en ambas supuestas "
          f"{kngh['chosen']['sin_gol_en_ambas']['kelly']:.2%} supuesto "
          "contra gol supuesto en ambas supuestas "
          f"{kngh['chosen']['gol_en_ambas']['kelly']:.2%} supuesto")
    ams = anniversary_match_sponsorship.analyze()
    print("Partido aniversario (ilustrativo fee "
          "supuesto $0,17M): CPM supuesto atento "
          f"${ams['chosen']['anniversary_attentive_cpm']:.2f} "
          "supuesto")
    asdr = analytics_staff_data_rights.analyze()
    print("Datos analitica (ilustrativo licencia "
          "supuesta $0,36M, adhesion supuesta "
          "declarada supuesta 48%): PV supuesto "
          f"participacion supuesta ${asdr['pv_share']:.2f}M supuestos")
    est = ensemble_surface_x_transition.analyze(4)
    print("Superficie x transicion (ATP real, hierba "
          "transicion): "
          f"test {est['rows'][1]['gap']:+.2%} contra arcilla "
          "transicion test "
          f"{est['headline'][2]['gap']:+.2%} "
          f"(n={est['rows'][1]['n']}, solo hierba replica)")
    kgeh = kelly_goal_either_half.analyze()
    print("Kelly gol alguna mitad (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto gol supuesto en alguna supuesta "
          f"{kgeh['chosen']['gol_en_alguna']['kelly']:.2%} supuesto "
          "contra gol supuesto en ambas supuestas "
          f"{kgeh['chosen']['gol_en_ambas']['kelly']:.2%} supuesto")
    cms = centenary_match_sponsorship.analyze()
    print("Partido centenario (ilustrativo fee "
          "supuesto $0,21M): CPM supuesto atento "
          f"${cms['chosen']['centenary_attentive_cpm']:.2f} "
          "supuesto")
    ssdr = scouting_staff_data_rights.analyze()
    print("Datos scouting personal (ilustrativo licencia "
          "supuesta $0,34M, adhesion supuesta "
          "declarada supuesta 46%): PV supuesto "
          f"participacion supuesta ${ssdr['pv_share']:.2f}M supuestos")
    esoe = ensemble_surface_opponent_entry.analyze(5)
    print("Superficie x entrada rival (ATP real, arcilla "
          "rival Q): "
          f"test {esoe['rows'][1]['gap']:+.2%} contra dura "
          "rival Q test "
          f"{esoe['headline'][1]['gap']:+.2%} "
          f"(n={esoe['rows'][1]['n']}, rival Q replica)")
    knge = kelly_no_goal_either_half.analyze()
    print("Kelly sin gol ninguna mitad (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto sin gol supuesto en ninguna supuesta "
          f"{knge['chosen']['sin_gol_en_ninguna']['kelly']:.2%} supuesto "
          "contra gol supuesto en alguna supuesta "
          f"{knge['chosen']['gol_en_alguna']['kelly']:.2%} supuesto")
    ams70 = alumni_match_sponsorship.analyze()
    print("Partido exalumnos (ilustrativo fee "
          "supuesto $0,13M): CPM supuesto atento "
          f"${ams70['chosen']['alumni_attentive_cpm']:.2f} "
          "supuesto")
    esdr = equipment_staff_data_rights.analyze()
    print("Datos equipamiento (ilustrativo licencia "
          "supuesta $0,22M, adhesion supuesta "
          "declarada supuesta 52%): PV supuesto "
          f"participacion supuesta ${esdr['pv_share']:.2f}M supuestos")
    etoe = ensemble_transition_opponent_entry.analyze(5)
    print("Transicion x entrada rival (ATP real, estable "
          "rival Q): "
          f"test {etoe['rows'][1]['gap']:+.2%} contra "
          "transicion rival Q test "
          f"{etoe['headline'][1]['gap']:+.2%} "
          f"(n={etoe['rows'][1]['n']}, proxy declarado)")
    kgeo = kelly_goal_exactly_one_half.analyze()
    print("Kelly gol exactamente una mitad (simulador "
          "fraccion supuesta de primer tiempo supuesto "
          "45%): Kelly supuesto exactamente una supuesta "
          f"{kgeo['chosen']['exactamente_una_con_gol']['kelly']:.2%} supuesto "
          "contra gol supuesto en ambas supuestas "
          f"{kgeo['chosen']['gol_en_ambas']['kelly']:.2%} supuesto")
    vms = veterans_match_sponsorship.analyze()
    print("Partido veteranos (ilustrativo fee "
          "supuesto $0,11M): CPM supuesto atento "
          f"${vms['chosen']['veterans_attentive_cpm']:.2f} "
          "supuesto")
    gsdr = grounds_staff_data_rights.analyze()
    print("Datos cancha (ilustrativo licencia "
          "supuesta $0,19M, adhesion supuesta "
          "declarada supuesta 54%): PV supuesto "
          f"participacion supuesta ${gsdr['pv_share']:.2f}M supuestos")
    eloe = ensemble_level_opponent_entry.analyze(5)
    print("Nivel x entrada rival (ATP real, Masters "
          "rival Q): "
          f"test {eloe['rows'][1]['gap']:+.2%} contra "
          "Grand Slam rival directo test "
          f"{eloe['headline'][0]['gap']:+.2%} "
          f"(n={eloe['rows'][1]['n']}, sin proxy)")
    kgnh = kelly_goal_neither_half.analyze()
    print("Kelly equipo sin gol ninguna mitad (simulador "
          "fraccion supuesta de primer tiempo supuesto "
          "45%): Kelly supuesto equipo supuesto sin gol "
          "supuesto en ninguna supuesta "
          f"{kgnh['chosen']['equipo_sin_gol_ninguna']['kelly']:.2%} supuesto "
          "contra 0-0 supuesto "
          f"{kgnh['chosen']['sin_gol_en_ninguna']['kelly']:.2%} supuesto")
    mms = memorial_match_sponsorship.analyze()
    print("Partido memorial (ilustrativo fee "
          "supuesto $0,09M): CPM supuesto atento "
          f"${mms['chosen']['memorial_attentive_cpm']:.2f} "
          "supuesto")
    ssdr = security_staff_data_rights.analyze()
    print("Datos seguridad (ilustrativo licencia "
          "supuesta $0,17M, adhesion supuesta "
          "declarada supuesta 58%): PV supuesto "
          f"participacion supuesta ${ssdr['pv_share']:.2f}M supuestos")
    eroe = ensemble_round_opponent_entry.analyze(1)
    print("Ronda x entrada rival (ATP real, temprana "
          "rival Q): "
          f"test {eroe['rows'][1]['gap']:+.2%} contra "
          "media rival Q test "
          f"{eroe['bins'][4]['gap']:+.2%} "
          f"(n={eroe['rows'][1]['n']}, sin proxy)")
    kbh = kelly_both_score_half.analyze()
    print("Kelly ambos marcan en una mitad (simulador "
          "fraccion supuesta de primer tiempo supuesto "
          "45%): Kelly supuesto misma mitad supuesta "
          f"{kbh['chosen']['ambos_misma_mitad']['kelly']:.2%} supuesto "
          "contra cada mitad supuesta "
          f"{kbh['chosen']['ambos_cada_mitad']['kelly']:.2%} supuesto")
    cgs = charity_gala_sponsorship.analyze()
    print("Gala benefica (ilustrativo fee "
          "supuesto $0,14M): CPM supuesto atento "
          f"${cgs['chosen']['gala_attentive_cpm']:.2f} "
          "supuesto")
    csdr = catering_staff_data_rights.analyze()
    print("Datos catering (ilustrativo licencia "
          "supuesta $0,15M, adhesion supuesta "
          "declarada supuesta 52%): PV supuesto "
          f"participacion supuesta ${csdr['pv_share']:.2f}M supuestos")
    edoe = ensemble_draw_opponent_entry.analyze(1)
    print("Cuadro x entrada rival (ATP real, grande "
          "rival Q): "
          f"test {edoe['rows'][1]['gap']:+.2%} contra "
          "chico rival Q test "
          f"{edoe['bins'][5]['gap']:+.2%} "
          f"(n={edoe['rows'][1]['n']}, sin proxy)")
    kns = kelly_neither_score_half.analyze()
    print("Kelly ningun equipo marca en una mitad "
          "(simulador fraccion supuesta de primer tiempo "
          "supuesto 45%): Kelly supuesto primera mitad "
          "supuesta sin gol supuesto "
          f"{kns['chosen']['ninguno_primera_mitad']['kelly']:.2%} supuesto "
          "contra cada mitad supuesta "
          f"{kns['chosen']['ninguno_cada_mitad']['kelly']:.2%} supuesto")
    tms = tribute_match_sponsorship.analyze()
    print("Partido tributo (ilustrativo fee "
          "supuesto $0,10M): CPM supuesto atento "
          f"${tms['chosen']['tribute_attentive_cpm']:.2f} "
          "supuesto")
    hsdr = hospitality_staff_data_rights.analyze()
    print("Datos hospitality (ilustrativo licencia "
          "supuesta $0,18M, adhesion supuesta "
          "declarada supuesta 55%): PV supuesto "
          f"participacion supuesta ${hsdr['pv_share']:.2f}M supuestos")
    eipoe = ensemble_indoor_proxy_opponent_entry.analyze(5)
    print("Indoor proxy x entrada rival (ATP real, resto "
          "rival Q, proxy declarado): "
          f"test {eipoe['rows'][1]['gap']:+.2%} contra "
          "indoor proxy rival Q test "
          f"{eipoe['bins'][2]['gap']:+.2%} "
          f"(n={eipoe['rows'][1]['n']})")
    kalo = kelly_at_least_one_team_blank_half.analyze()
    print("Kelly al menos un equipo sin gol en una mitad "
          "(simulador fraccion supuesta de primer tiempo "
          "supuesto 45%): Kelly supuesto primera mitad "
          "supuesta "
          f"{kalo['chosen']['al_menos_uno_primera_mitad']['kelly']:.2%} supuesto "
          "contra cada mitad supuesta "
          f"{kalo['chosen']['al_menos_uno_cada_mitad']['kelly']:.2%} supuesto")
    dms = derby_match_sponsorship.analyze()
    print("Partido derbi (ilustrativo fee "
          "supuesto $0,28M): CPM supuesto atento "
          f"${dms['chosen']['derby_attentive_cpm']:.2f} "
          "supuesto")
    tsdr = ticketing_staff_data_rights.analyze()
    print("Datos personal ticketing (ilustrativo licencia "
          "supuesta $0,21M, adhesion supuesta "
          "declarada supuesta 58%): PV supuesto "
          f"participacion supuesta ${tsdr['pv_share']:.2f}M supuestos")
    emoe = ensemble_month_opponent_entry.analyze(1)
    print("Mes x entrada rival (ATP real, ene rival Q, "
          "mes de inicio declarado): "
          f"test {emoe['rows'][1]['gap']:+.2%} contra "
          "ago rival Q test "
          f"{[r for r in emoe['bins'] if r['label'] == 'ago rival Q' and r['period'].startswith('test')][0]['gap']:+.2%} "
          f"(n={emoe['rows'][1]['n']})")
    keob = kelly_exactly_one_team_blank_half.analyze()
    print("Kelly exactamente un equipo sin gol en una mitad "
          "(simulador fraccion supuesta de primer tiempo "
          "supuesto 45%): Kelly supuesto primera mitad "
          "supuesta "
          f"{keob['chosen']['exactamente_uno_primera_mitad']['kelly']:.2%} supuesto "
          "contra cada mitad supuesta "
          f"{keob['chosen']['exactamente_uno_cada_mitad']['kelly']:.2%} supuesto")
    cfs = cup_final_sponsorship.analyze()
    print("Final de copa (ilustrativo fee "
          "supuesto $0,42M): CPM supuesto atento "
          f"${cfs['chosen']['cup_final_attentive_cpm']:.2f} "
          "supuesto")
    msdr = merchandise_staff_data_rights.analyze()
    print("Datos personal merchandising (ilustrativo licencia "
          "supuesta $0,19M, adhesion supuesta "
          "declarada supuesta 61%): PV supuesto "
          f"participacion supuesta ${msdr['pv_share']:.2f}M supuestos")
    esoe = ensemble_season_opponent_entry.analyze(9)
    print("Temporada x entrada rival (ATP real, jul-sep "
          "rival Q, temporada declarada): "
          f"test {esoe['rows'][1]['gap']:+.2%} contra "
          "ene-mar rival Q test "
          f"{[r for r in esoe['bins'] if r['label'] == 'ene-mar rival Q' and r['period'].startswith('test')][0]['gap']:+.2%} "
          f"(n={esoe['rows'][1]['n']})")
    kbbh = kelly_both_teams_blank_half.analyze()
    print("Kelly ambos equipos sin gol en una mitad "
          "(simulador fraccion supuesta de primer tiempo "
          "supuesto 45%): Kelly supuesto primera mitad "
          "supuesta "
          f"{kbbh['chosen']['ambos_sin_gol_primera_mitad']['kelly']:.2%} supuesto "
          "contra cada mitad supuesta "
          f"{kbbh['chosen']['ambos_sin_gol_cada_mitad']['kelly']:.2%} supuesto")
    pms = playoff_match_sponsorship.analyze()
    print("Partido playoff (ilustrativo fee "
          "supuesto $0,32M): CPM supuesto atento "
          f"${pms['chosen']['playoff_match_attentive_cpm']:.2f} "
          "supuesto")
    rsdr = retail_staff_data_rights.analyze()
    print("Datos personal retail (ilustrativo licencia "
          "supuesta $0,17M, adhesion supuesta "
          "declarada supuesta 57%): PV supuesto "
          f"participacion supuesta ${rsdr['pv_share']:.2f}M supuestos")
    eageo = ensemble_age_gap_opponent_entry.analyze(9)
    print("Edad x entrada rival (ATP real, favorito 4+ "
          "mas viejo rival Q, sin proxy): "
          f"test {eageo['rows'][1]['gap']:+.2%} contra "
          "viejo rival WC test "
          f"{[r for r in eageo['headline'] if r['label'] == 'favorito 4+ más viejo rival WC'][0]['gap']:+.2%} "
          f"(n={eageo['rows'][1]['n']})")
    kalos = kelly_at_least_one_team_scores_half.analyze()
    print("Kelly al menos un equipo marca en una mitad "
          "(simulador fraccion supuesta de primer tiempo "
          "supuesto 45%): Kelly supuesto primera mitad "
          "supuesta "
          f"{kalos['chosen']['al_menos_uno_marca_primera_mitad']['kelly']:.2%} supuesto "
          "contra cada mitad supuesta "
          f"{kalos['chosen']['al_menos_uno_marca_cada_mitad']['kelly']:.2%} supuesto")
    sms = semifinal_sponsorship.analyze()
    print("Semifinal (ilustrativo fee "
          "supuesto $0,28M): CPM supuesto atento "
          f"${sms['chosen']['semifinal_attentive_cpm']:.2f} "
          "supuesto")
    wsdr = warehouse_staff_data_rights.analyze()
    print("Datos personal almacen (ilustrativo licencia "
          "supuesta $0,15M, adhesion supuesta "
          "declarada supuesta 59%): PV supuesto "
          f"participacion supuesta ${wsdr['pv_share']:.3f}M supuestos")
    ehgeo = ensemble_height_gap_opponent_entry.analyze(0)
    print("Altura x entrada rival (ATP real, favorito 7+ "
          "cm mas alto rival directo, sin proxy): "
          f"test {ehgeo['rows'][1]['gap']:+.2%} contra "
          "alto rival WC test "
          f"{[r for r in ehgeo['headline'] if r['label'] == 'favorito 7+ cm más alto rival WC'][0]['gap']:+.2%} "
          f"(n={ehgeo['rows'][1]['n']})")
    keots = kelly_exactly_one_team_scores_half.analyze()
    print("Kelly exactamente un equipo marca en una mitad "
          "(simulador fraccion supuesta de primer tiempo "
          "supuesto 45%): Kelly supuesto primera mitad "
          "supuesta "
          f"{keots['chosen']['exactamente_uno_marca_primera_mitad']['kelly']:.2%} supuesto "
          "contra cada mitad supuesta "
          f"{keots['chosen']['exactamente_uno_marca_cada_mitad']['kelly']:.2%} supuesto")
    qfs = quarterfinal_sponsorship.analyze()
    print("Cuartos de final (ilustrativo fee "
          "supuesto $0,24M): CPM supuesto atento "
          f"${qfs['chosen']['quarterfinal_attentive_cpm']:.2f} "
          "supuesto")
    lsdr = logistics_staff_data_rights.analyze()
    print("Datos personal logistica (ilustrativo licencia "
          "supuesta $0,14M, adhesion supuesta "
          "declarada supuesta 58%): PV supuesto "
          "participacion supuesta "
          f"${lsdr['pv_share']:.3f}M supuestos")
    ergeo = ensemble_rank_gap_opponent_entry.analyze(0)
    print("Ranking x entrada rival (ATP real, favorito "
          "ranking 4x+ mejor rival directo, sin proxy): "
          f"test {ergeo['rows'][1]['gap']:+.2%} contra "
          "4x+ rival Q test "
          f"{[r for r in ergeo['headline'] if r['label'] == 'favorito ranking 4x+ mejor rival Q'][0]['gap']:+.2%} "
          f"(n={ergeo['rows'][1]['n']})")
    kbts = kelly_both_teams_score_exactly_one_half.analyze()
    print("Kelly ambos equipos marcan en exactamente una "
          "mitad (simulador fraccion supuesta de primer "
          "tiempo supuesto 45%): Kelly supuesto "
          "exactamente una mitad supuesta "
          f"{kbts['chosen']['ambos_marcan_exactamente_una_mitad']['kelly']:.2%} supuesto "
          "contra ambas mitades supuestas "
          f"{kbts['chosen']['ambos_marcan_ambas_mitades']['kelly']:.2%} supuesto")
    gss = group_stage_sponsorship.analyze()
    print("Fase de grupos (ilustrativo fee "
          "supuesto $0,26M): CPM supuesto atento "
          f"${gss['chosen']['group_stage_attentive_cpm']:.2f} "
          "supuesto")
    tsdr = transport_staff_data_rights.analyze()
    print("Datos personal transporte (ilustrativo licencia "
          "supuesta $0,12M, adhesion supuesta "
          "declarada supuesta 55%): PV supuesto "
          f"participacion supuesta ${tsdr['pv_share']:.3f}M supuestos")
    esgeo = ensemble_seed_gap_opponent_entry.analyze(0)
    print("Siembra x entrada rival (ATP real, favorito "
          "sembrado rival sin semilla rival directo, sin "
          "proxy): "
          f"test {esgeo['rows'][1]['gap']:+.2%} contra "
          "sembrado rival Q test "
          f"{[r for r in esgeo['headline'] if r['label'] == 'favorito sembrado, rival sin semilla rival Q'][0]['gap']:+.2%} "
          f"(n={esgeo['rows'][1]['n']})")
    knts = kelly_neither_team_scores_exactly_one_half.analyze()
    print("Kelly ninguno marca en exactamente una "
          "mitad (simulador fraccion supuesta de primer "
          "tiempo supuesto 45%): Kelly supuesto "
          "exactamente una mitad supuesta "
          f"{knts['chosen']['ninguno_exactamente_una_mitad']['kelly']:.2%} supuesto "
          "contra ambas mitades supuestas "
          f"{knts['chosen']['ninguno_ambas_mitades']['kelly']:.2%} supuesto")
    lms = league_match_sponsorship.analyze()
    print("Partido de liga (ilustrativo fee "
          "supuesto $0,18M): CPM supuesto atento "
          f"${lms['chosen']['league_match_attentive_cpm']:.2f} "
          "supuesto")
    dsdr = driving_staff_data_rights.analyze()
    print("Datos personal conduccion (ilustrativo licencia "
          "supuesta $0,10M, adhesion supuesta "
          "declarada supuesta 52%): PV supuesto "
          f"participacion supuesta ${dsdr['pv_share']:.3f}M supuestos")
    eeoe = ensemble_entry_opponent_entry.analyze()
    print("Entrada x entrada rival (ATP real, favorito "
          "Q rival directo, sin proxy): "
          f"test {eeoe['rows'][1]['gap']:+.2%} contra "
          "favorito directo rival Q test "
          f"{[r for r in eeoe['headline'] if r['label'] == 'favorito directo, rival Q'][0]['gap']:+.2%} "
          f"(n={eeoe['rows'][1]['n']})")
    kbtb = kelly_both_teams_blank_exactly_one_half.analyze()
    print("Kelly ambos en blanco en exactamente una "
          "mitad cada uno (simulador fraccion supuesta "
          "de primer tiempo supuesto 45%): Kelly "
          "supuesto cada uno supuesto "
          f"{kbtb['chosen']['ambos_en_blanco_exactamente_una_cada_uno']['kelly']:.2%} supuesto "
          "contra misma mitad supuesta "
          f"{kbtb['chosen']['en_blanco_misma_mitad_exactamente_una']['kelly']:.2%} supuesto")
    fms = friendly_match_sponsorship.analyze()
    print("Partido amistoso (ilustrativo fee "
          "supuesto $0,12M): CPM supuesto atento "
          f"${fms['chosen']['friendly_match_attentive_cpm']:.2f} "
          "supuesto")
    fsdr = fleet_staff_data_rights.analyze()
    print("Datos personal flota (ilustrativo licencia "
          "supuesta $0,09M, adhesion supuesta "
          "declarada supuesta 48%): PV supuesto "
          f"participacion supuesta ${fsdr['pv_share']:.3f}M supuestos")
    ehoe = ensemble_handedness_opponent_entry.analyze()
    print("Manos x entrada rival (ATP real, favorito "
          "L rival L rival directo, sin proxy): "
          f"test {ehoe['rows'][1]['gap']:+.2%} contra "
          "favorito L rival L rival Q test "
          f"{[r for r in ehoe['headline'] if r['label'] == 'favorito L, rival L rival Q'][0]['gap']:+.2%} "
          f"(n={ehoe['rows'][1]['n']})")
    katb = kelly_at_least_one_team_blank_exactly_one_half.analyze()
    print("Kelly al menos uno en blanco en exactamente "
          "una mitad (simulador fraccion supuesta "
          "de primer tiempo supuesto 45%): Kelly "
          "supuesto al menos uno supuesto "
          f"{katb['chosen']['al_menos_uno_en_blanco_exactamente_una']['kelly']:.2%} supuesto "
          "contra exactamente un equipo supuesto "
          f"{katb['chosen']['exactamente_un_equipo_en_blanco_exactamente_una']['kelly']:.2%} supuesto")
    cmsr = charity_match_sponsorship_return.analyze()
    print("Partido benefico de vuelta (ilustrativo fee "
          "supuesto $0,18M): CPM supuesto atento "
          f"${cmsr['chosen']['charity_match_return_attentive_cpm']:.2f} "
          "supuesto")
    courierdr = courier_staff_data_rights.analyze()
    print("Datos personal mensajeria (ilustrativo licencia "
          "supuesta $0,08M, adhesion supuesta "
          "declarada supuesta 46%): PV supuesto "
          "participacion supuesta "
          f"${courierdr['pv_share']:.3f}M supuestos")
    ehlv = ensemble_handedness_level.analyze()
    print("Manos x nivel (ATP real, favorito R rival R "
          "Grand Slam, sin proxy): "
          f"test {ehlv['rows'][1]['gap']:+.2%} contra "
          "favorito L rival L ATP 250/500 test "
          f"{[r for r in ehlv['headline'] if r['label'] == 'favorito L, rival L ATP 250/500 (A)'][0]['gap']:+.2%} "
          f"(n={ehlv['rows'][1]['n']})")
    ketb = kelly_exactly_one_team_blank_exactly_one_half.analyze()
    print("Kelly exactamente un equipo en blanco en "
          "exactamente una mitad (simulador fraccion "
          "supuesta de primer tiempo supuesto 45%): Kelly "
          "supuesto exactamente un equipo supuesto "
          f"{ketb['chosen']['exactamente_un_equipo_en_blanco_exactamente_una']['kelly']:.2%} supuesto "
          "contra al menos uno supuesto "
          f"{ketb['chosen']['al_menos_uno_en_blanco_exactamente_una']['kelly']:.2%} supuesto")
    oms = opening_match_sponsorship.analyze()
    print("Partido inaugural (ilustrativo fee "
          "supuesto $0,22M): CPM supuesto atento "
          f"${oms['chosen']['opening_match_attentive_cpm']:.2f} "
          "supuesto")
    cleaningdr = cleaning_staff_data_rights.analyze()
    print("Datos personal limpieza (ilustrativo licencia "
          "supuesta $0,07M, adhesion supuesta "
          "declarada supuesta 44%): PV supuesto "
          "participacion supuesta "
          f"${cleaningdr['pv_share']:.3f}M supuestos")
    ehrd = ensemble_handedness_round.analyze()
    print("Manos x ronda (ATP real, favorito R rival R "
          "temprana, sin proxy): "
          f"test {ehrd['rows'][1]['gap']:+.2%} contra "
          "favorito L rival L media test "
          f"{[r for r in ehrd['headline'] if r['label'] == 'favorito L, rival L media (R32+R16)'][0]['gap']:+.2%} "
          f"(n={ehrd['rows'][1]['n']})")
    kntb = kelly_neither_team_blank_exactly_one_half.analyze()
    print("Kelly ningun equipo en blanco en exactamente "
          "una mitad (simulador fraccion supuesta "
          "de primer tiempo supuesto 45%): Kelly "
          "supuesto ningun equipo supuesto "
          f"{kntb['chosen']['ningun_equipo_en_blanco_exactamente_una']['kelly']:.2%} supuesto "
          "contra exactamente un equipo supuesto "
          f"{kntb['chosen']['exactamente_un_equipo_en_blanco_exactamente_una']['kelly']:.2%} supuesto")
    clms = closing_match_sponsorship.analyze()
    print("Partido de clausura (ilustrativo fee "
          "supuesto $0,20M): CPM supuesto atento "
          f"${clms['chosen']['closing_match_attentive_cpm']:.2f} "
          "supuesto")
    laundrydr = laundry_staff_data_rights.analyze()
    print("Datos personal lavanderia (ilustrativo licencia "
          "supuesta $0,06M, adhesion supuesta "
          "declarada supuesta 42%): PV supuesto "
          "participacion supuesta "
          f"${laundrydr['pv_share']:.3f}M supuestos")
    ehdr = ensemble_handedness_draw.analyze()
    print("Manos x cuadro (ATP real, favorito R rival R "
          "grande, sin proxy): "
          f"test {ehdr['rows'][1]['gap']:+.2%} contra "
          "favorito L rival L grande test "
          f"{[r for r in ehdr['headline'] if r['label'] == 'favorito L, rival L grande (96+128)'][0]['gap']:+.2%} "
          f"(n={ehdr['rows'][1]['n']})")
    kbse = kelly_both_score_exactly_one_half.analyze()
    print("Kelly ambos marcan en exactamente una mitad "
          "(simulador fraccion supuesta de primer "
          "tiempo supuesto 45%): Kelly supuesto "
          "exactamente una mitad supuesta "
          f"{kbse['chosen']['ambos_marca_exactamente_una_mitad']['kelly']:.2%} supuesto "
          "contra al menos una supuesta "
          f"{kbse['chosen']['al_menos_una_mitad_ambos_marca']['kelly']:.2%} supuesto")
    prms = preseason_match_sponsorship.analyze()
    print("Partido de pretemporada (ilustrativo fee "
          "supuesto $0,14M): CPM supuesto atento "
          f"${prms['chosen']['preseason_match_attentive_cpm']:.2f} "
          "supuesto")
    kitchendr = kitchen_staff_data_rights.analyze()
    print("Datos personal cocina (ilustrativo licencia "
          "supuesta $0,05M, adhesion supuesta "
          "declarada supuesta 40%): PV supuesto "
          "participacion supuesta "
          f"${kitchendr['pv_share']:.3f}M supuestos")
    if args.export_handedness_draw:
        payload = ensemble_handedness_draw.export_from_sibling(
            args.tennis_cache, args.export_handedness_draw)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_handedness_draw}")
    if args.export_handedness_round:
        payload = ensemble_handedness_round.export_from_sibling(
            args.tennis_cache, args.export_handedness_round)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_handedness_round}")
    if args.export_handedness_level:
        payload = ensemble_handedness_level.export_from_sibling(
            args.tennis_cache, args.export_handedness_level)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_handedness_level}")
    if args.export_handedness_opponent_entry:
        payload = ensemble_handedness_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_handedness_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_handedness_opponent_entry}")
    if args.export_entry_opponent_entry:
        payload = ensemble_entry_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_entry_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_entry_opponent_entry}")
    if args.export_seed_gap_opponent_entry:
        payload = ensemble_seed_gap_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_seed_gap_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_seed_gap_opponent_entry}")
    if args.export_rank_gap_opponent_entry:
        payload = ensemble_rank_gap_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_rank_gap_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_rank_gap_opponent_entry}")
    if args.export_height_gap_opponent_entry:
        payload = ensemble_height_gap_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_height_gap_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_height_gap_opponent_entry}")
    if args.export_age_gap_opponent_entry:
        payload = ensemble_age_gap_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_age_gap_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_age_gap_opponent_entry}")
    if args.export_season_opponent_entry:
        payload = ensemble_season_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_season_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_season_opponent_entry}")
    if args.export_month_opponent_entry:
        payload = ensemble_month_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_month_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_month_opponent_entry}")
    if args.export_indoor_proxy_opponent_entry:
        payload = ensemble_indoor_proxy_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_indoor_proxy_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_indoor_proxy_opponent_entry}")
    if args.export_draw_opponent_entry:
        payload = ensemble_draw_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_draw_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_draw_opponent_entry}")
    if args.export_round_opponent_entry:
        payload = ensemble_round_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_round_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_round_opponent_entry}")
    if args.export_level_opponent_entry:
        payload = ensemble_level_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_level_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_level_opponent_entry}")
    if args.export_transition_opponent_entry:
        payload = ensemble_transition_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_transition_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_transition_opponent_entry}")
    if args.export_surface_opponent_entry:
        payload = ensemble_surface_opponent_entry.export_from_sibling(
            args.tennis_cache, args.export_surface_opponent_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_opponent_entry}")
    if args.export_surface_x_transition:
        payload = ensemble_surface_x_transition.export_from_sibling(
            args.tennis_cache, args.export_surface_x_transition)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_x_transition}")
    if args.export_surface_month:
        payload = ensemble_surface_month.export_from_sibling(
            args.tennis_cache, args.export_surface_month)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_month}")
    if args.export_surface_indoor_proxy:
        payload = ensemble_surface_indoor_proxy.export_from_sibling(
            args.tennis_cache, args.export_surface_indoor_proxy)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_indoor_proxy}")
    if args.export_surface_draw_size:
        payload = ensemble_surface_draw_size.export_from_sibling(
            args.tennis_cache, args.export_surface_draw_size)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_draw_size}")
    if args.export_surface_seed_gap:
        payload = ensemble_surface_seed_gap.export_from_sibling(
            args.tennis_cache, args.export_surface_seed_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_seed_gap}")
    if args.export_surface_rank_gap:
        payload = ensemble_surface_rank_gap.export_from_sibling(
            args.tennis_cache, args.export_surface_rank_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_rank_gap}")
    if args.export_surface_height_gap:
        payload = ensemble_surface_height_gap.export_from_sibling(
            args.tennis_cache, args.export_surface_height_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_height_gap}")
    if args.export_surface_age_gap:
        payload = ensemble_surface_age_gap.export_from_sibling(
            args.tennis_cache, args.export_surface_age_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_age_gap}")
    if args.export_surface_handedness:
        payload = ensemble_surface_handedness.export_from_sibling(
            args.tennis_cache, args.export_surface_handedness)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_handedness}")
    if args.export_surface_entry:
        payload = ensemble_surface_entry.export_from_sibling(
            args.tennis_cache, args.export_surface_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_entry}")
    if args.export_bestof_surface_transition:
        payload = ensemble_bestof_surface_transition.export_from_sibling(
            args.tennis_cache, args.export_bestof_surface_transition)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_surface_transition}")
    if args.export_bestof_month_season:
        payload = ensemble_bestof_month_season.export_from_sibling(
            args.tennis_cache, args.export_bestof_month_season)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_month_season}")
    if args.export_bestof_indoor_proxy:
        payload = ensemble_bestof_indoor_proxy.export_from_sibling(
            args.tennis_cache, args.export_bestof_indoor_proxy)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_indoor_proxy}")
    if args.export_bestof_seed_gap:
        payload = ensemble_bestof_seed_gap.export_from_sibling(
            args.tennis_cache, args.export_bestof_seed_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_seed_gap}")
    if args.export_bestof_rank_gap:
        payload = ensemble_bestof_rank_gap.export_from_sibling(
            args.tennis_cache, args.export_bestof_rank_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_rank_gap}")
    if args.export_bestof_height_gap:
        payload = ensemble_bestof_height_gap.export_from_sibling(
            args.tennis_cache, args.export_bestof_height_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_height_gap}")
    if args.export_bestof_age_gap:
        payload = ensemble_bestof_age_gap.export_from_sibling(
            args.tennis_cache, args.export_bestof_age_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_age_gap}")
    if args.export_bestof_handedness:
        payload = ensemble_bestof_handedness.export_from_sibling(
            args.tennis_cache, args.export_bestof_handedness)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_handedness}")
    if args.export_bestof_entry:
        payload = ensemble_bestof_entry.export_from_sibling(
            args.tennis_cache, args.export_bestof_entry)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_entry}")
    if args.export_bestof_round:
        payload = ensemble_bestof_round.export_from_sibling(
            args.tennis_cache, args.export_bestof_round)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_round}")
    if args.export_bestof_surface:
        payload = ensemble_bestof_surface.export_from_sibling(
            args.tennis_cache, args.export_bestof_surface)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bestof_surface}")
    if args.export_surface_transition:
        payload = ensemble_surface_transition.export_from_sibling(
            args.tennis_cache, args.export_surface_transition)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_transition}")
    if args.export_month_season:
        payload = ensemble_month_season.export_from_sibling(
            args.tennis_cache, args.export_month_season)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_month_season}")
    if args.export_indoor_proxy:
        payload = ensemble_indoor_proxy.export_from_sibling(
            args.tennis_cache, args.export_indoor_proxy)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_indoor_proxy}")
    if args.export_draw_size:
        payload = ensemble_draw_size.export_from_sibling(
            args.tennis_cache, args.export_draw_size)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_draw_size}")
    if args.export_round:
        payload = ensemble_tournament_round.export_from_sibling(
            args.tennis_cache, args.export_round)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_round}")
    if args.export_handedness:
        payload = ensemble_handedness.export_from_sibling(
            args.tennis_cache, args.export_handedness)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_handedness}")
    if args.export_entry_type:
        payload = ensemble_entry_type.export_from_sibling(
            args.tennis_cache, args.export_entry_type)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_entry_type}")
    if args.export_seed_gap:
        payload = ensemble_seed_gap.export_from_sibling(
            args.tennis_cache, args.export_seed_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_seed_gap}")
    if args.export_rank_gap:
        payload = ensemble_rank_gap.export_from_sibling(
            args.tennis_cache, args.export_rank_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_rank_gap}")
    if args.export_height_gap:
        payload = ensemble_height_gap.export_from_sibling(
            args.tennis_cache, args.export_height_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_height_gap}")
    if args.export_age_gap:
        payload = ensemble_age_gap.export_from_sibling(
            args.tennis_cache, args.export_age_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_age_gap}")
    if args.export_drift_surface_year:
        payload = ensemble_drift_surface_year.export_from_sibling(
            args.tennis_cache, args.export_drift_surface_year)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_drift_surface_year}")
    if args.export_calibration_drift:
        payload = ensemble_calibration_drift.export_from_sibling(
            args.tennis_cache, args.export_calibration_drift)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_calibration_drift}")
    if args.export_bo3_surface:
        payload = ensemble_bo3_surface.export_from_sibling(
            args.tennis_cache, args.export_bo3_surface)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bo3_surface}")
    if args.export_bo5_gap:
        payload = ensemble_bo5_gap.export_from_sibling(
            args.tennis_cache, args.export_bo5_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_bo5_gap}")
    if args.export_format_gap:
        payload = ensemble_format_gap.export_from_sibling(
            args.tennis_cache, args.export_format_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_format_gap}")
    if args.export_surface_gap:
        payload = ensemble_surface_gap.export_from_sibling(
            args.tennis_cache, args.export_surface_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_surface_gap}")
    if args.export_level_gap:
        payload = ensemble_level_gap.export_from_sibling(
            args.tennis_cache, args.export_level_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_level_gap}")
    if args.export_elo_gap:
        payload = ensemble_elo_gap.export_from_sibling(
            args.tennis_cache, args.export_elo_gap)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_elo_gap}")
    if args.export_walk_forward:
        payload = ensemble_walk_forward.export_from_sibling(
            args.tennis_cache, args.export_walk_forward)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_walk_forward}")
    if args.export_weights_year:
        payload = ensemble_weights_by_year.export_from_sibling(
            args.tennis_cache, args.export_weights_year)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_weights_year}")
    if args.export_recalibration_ci:
        payload = ensemble_recalibration_ci.export_from_sibling(
            args.tennis_cache, args.export_recalibration_ci)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_recalibration_ci}")
    if args.export_recalibration:
        payload = ensemble_recalibration.export_from_sibling(
            args.tennis_cache, args.export_recalibration)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_recalibration}")
    if args.export_errors:
        payload = ensemble_errors.export_from_sibling(
            args.tennis_cache, args.export_errors)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_errors}")
    if args.export_breakdown:
        payload = ensemble_breakdown.export_from_sibling(
            args.tennis_cache, args.export_breakdown)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_breakdown}")
    if args.export_grand:
        payload = grand_ensemble.export_from_sibling(
            args.tennis_cache, args.export_grand)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_grand}")
    if args.export_uncertainty:
        payload = ensemble_uncertainty.export_from_sibling(
            args.tennis_cache, args.export_uncertainty)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_uncertainty}")
    if args.export_ensemble:
        payload = elo_ensemble.export_from_sibling(
            args.tennis_cache, args.export_ensemble)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_ensemble}")
    if args.export_serve_return:
        payload = serve_return.export_from_sibling(
            args.tennis_cache, args.export_serve_return)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_serve_return}")
    if args.export_calibration:
        payload = elo_calibration.export_from_sibling(
            args.tennis_cache, args.export_calibration)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_calibration}")
    if args.export_final:
        payload = elo_final.export_from_sibling(args.tennis_cache,
                                               args.export_final)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_final}")
    if args.export_mov:
        payload = elo_mov.export_from_sibling(args.tennis_cache,
                                              args.export_mov)
        print(f"  replay regenerado: {payload['matches']} partidos, "
              f"{payload['incomplete']} incompletos")
        print(f"Exportado {args.export_mov}")
    if args.export_wp:
        payload = wp_leverage.export_from_sibling(args.nfl_cache,
                                                 args.export_wp)
        print(f"  {payload['plays']} jugadas, media |WPA| "
              f"{payload['mean_abs_wpa']}, corte {payload['cutoff']}")
        print(f"Exportado {args.export_wp}")
    if args.export_decay:
        payload = rating_decay.export_from_sibling(args.tennis_cache,
                                                  args.export_decay)
        print(f"  replay regenerado: {payload['matches']} partidos")
        print(f"Exportado {args.export_decay}")
    if args.export_k:
        payload = k_factor.export_from_sibling(args.tennis_cache,
                                               args.export_k)
        print(f"  replay regenerado: {payload['matches']} partidos, "
              f"validacion n={payload['validation']['n']}, "
              f"test n={payload['test']['n']}")
        print(f"Exportado {args.export_k}")
    if args.export_trade:
        payload = draft_trade.export_from_cache(
            draft_trade.DEFAULT_CACHE, args.export_trade)
        print(f"  ajuste regenerado: a={payload['fit']['a']} "
              f"b={payload['fit']['b']} n={payload['fit']['n']}; "
              f"tabla {payload['chart']}")
        print(f"Exportado {args.export_trade}")
    if args.export_rest:
        payload = rest_edge.export_from_sibling(args.nfl_cache,
                                               args.export_rest)
        h = payload["nfl_rest"]
        print(f"  {h['games_with_rest']} partidos con descanso: "
              f"mas descanso {h['more_rest_win_pct']}, pendiente "
              f"{h['slope_pp_per_day']}pp/dia (EE "
              f"{h['slope_se_pp']}), {h['elo_per_day']} pts Elo/dia")
        print(f"Exportado {args.export_rest}")
    if args.export_home:
        payload = home_advantage.export_from_sibling(args.nfl_cache,
                                                     args.export_home)
        h = payload["nfl_home"]
        print(f"  local {h['home_wins']}-{h['away_wins']}-{h['ties']} "
              f"en {h['games']}: p {h['p_home']}, Elo equiv "
              f"{h['elo_equivalent']}, margen {h['mean_margin']}")
        print(f"Exportado {args.export_home}")
    if args.export_parity:
        payload = league_parity.export_from_sibling(args.nfl_cache,
                                                    args.export_parity)
        for row in payload["seasons"]:
            print(f"  {row['season']}: NS {row['noll_scully']:.3f} "
                  f"SD {row['sd_winpct']:.4f} Gini {row['gini_wins']:.3f}")
        print(f"Exportado {args.export_parity}")
    if args.verify_sibling or args.export_elo or args.export_corr \
            or args.export_momentum:
        if not os.path.exists(args.sibling):
            print(f"Repo hermano no encontrado en {args.sibling}; "
                  "sin verificación/exportación.", file=sys.stderr)
            return 2
        with open(args.sibling) as f:
            sib = json.load(f)["validation"]
        for key in ("n", "brier", "log_loss", "favorite_accuracy"):
            assert sib[key] == v[key], (key, sib[key], v[key])
        print("Verificación contra el JSON hermano: OK")
    if args.export_elo:
        payload = elo_price.export_from_sibling(args.sibling, args.export_elo)
        for p in payload["players"]:
            print(f"  {p['name']}: sd mensual {p['sd_monthly_change']} "
                  f"drawdown mensual máx {p['max_drawdown_monthly']}")
        print(f"Exportado {args.export_elo}")
    if args.export_corr:
        payload = elo_portfolio.export_from_sibling(args.sibling,
                                                    args.export_corr)
        print("Correlación Elo real derivada (15 parejas, n=14-52): "
              f"media {payload['mean_corr']}, canasta sigma "
              f"{payload['basket_sd_pairwise']} vs media individual "
              f"{payload['avg_individual_sd']}")
        print(f"Exportado {args.export_corr}")
    if args.export_momentum:
        payload = elo_momentum.export_from_sibling(args.sibling,
                                                   args.export_momentum)
        w1, w3 = payload["windows"]["1"], payload["windows"]["3"]
        print("Momentum/reversión Elo real derivado: 1 mes corr "
              f"{w1['corr']} (n={w1['n']}); 3 meses corr {w3['corr']} "
              f"(n={w3['n']}, ventanas solapadas, 6 jugadores ex post)")
        print(f"Exportado {args.export_momentum}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
