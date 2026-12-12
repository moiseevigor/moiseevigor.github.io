"""Rebuild lightweight views from the edition ledger, original excerpts and proof archive."""
import hashlib
import html
import json
from pathlib import Path
import re
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'public/research/se2'
OUT = DATA / 'reader'
SOURCE = ROOT / 'projects/proof-atlas/se2-proof-reference.html'
PAPERS = {
    'conjugate_times_se2': ('Conjugate times', 'se2-conjugate-times'),
    'first_caustic_se2': ('The conjugate locus', 'se2-conjugate-locus'),
    'inversion_counts_se2': ('Geodesic counts', 'se2-geodesic-counts'),
}
NAMES = {
    'sector_five_term_gap': 'Bound the elliptic gap by five terms',
    'sector_large_gap': 'Exclude large moduli by their drift',
    'sector_small_drift': 'Separate the two lower modulus ranges',
    'sector_drift_inequality': 'Bound the drift using the heading',
    'exterior_sector_first_quarter': 'Exclude all completed periods in the sector',
    'exterior_sector_regular': 'Rule out a rotating conjugate value',

    'signed_arm_geometry': 'Separate the four signed endpoints',
    'signed_arm_occupancy': 'Locate one root in each occupied neighborhood',
    'signed_arm_wrap_stable': 'Identify the wrap near a limiting cut',
    'signed_arm_zero_empty': 'Empty the zero-wrap neighborhood',
    'occupied_arms_card': 'Count the occupied signed endpoints',
    'fixed_cell_root_count': 'Count all transverse roots in a fixed cell',
    'fixed_cell_source_count': 'Count rotating sources in every fixed cell',

    'ray_source_offset_chart': 'Recover the transverse offset from the source',
    'ray_source_root_bijection': 'Match transverse roots with physical sources',
    'ray_source_root_ncard': 'Transfer the scalar count to physical sources',
    'ray_negative_source_excluded': 'Exclude the opposite spatial sign',

    'fixed_cell_drift_strict': 'Order full-cell drift by modulus',
    'zero_wrap_longitudinal_bound': 'Bound zero-wrap cell-zero displacement',
    'ray_zero_wrap_exclusion': 'Exclude zero wrap at large radius',
    'ray_fixed_cell_confinement': 'Confine fixed-cell roots to the four endpoints',

    'cell_coordinate_ratio': 'Rescale the logarithmic drift',
    'cell_coordinate_strict': 'Differentiate through the modulus endpoint',
    'fixed_cell_implicit_branch': 'Continue a simple endpoint root',
    'signed_cut_modulus_slope': 'Evaluate the endpoint slope',
    'arm_equation_iff': 'Undo the exponential change of variable',
    'physical_arm_equation': 'Recover the physical cell level',
    'signed_cut_physical_iff': 'Check admissibility near the endpoint',
    'fixed_cell_cut_unique': 'Count the root near each signed cut',

    'landen_modulus_data': 'Transform the complementary squared modulus',
    'landen_speed': 'Transform the elliptic speed',
    'landen_complete_first': 'Prove Landen duplication for the first integral',
    'drift_endpoint_exact': 'Evaluate the constant in the logarithmic drift',
    'fixed_cell_prefactor_value': 'Evaluate the universal modulus prefactor',
    'second_integral_log_bound': 'Bound the second integral by the first',
    'drift_endpoint_log_error': 'Verify the sharp elliptic remainder',
    'fixed_cell_physical_scale': 'Prove the full modulus scale on a fixed arm',

    'drift_endpoint_error': 'Control the regular part of the elliptic drift',
    'drift_endpoint_limit': 'Prove convergence to a universal drift constant',
    'fixed_cell_physical_exponent': 'Prove the exponential law on every existing fixed-cell arm',

    'fixed_cell_longitudinal': 'Control the longitudinal displacement',
    'fixed_cell_modulus_limit': 'Force a fixed-cell source toward modulus one',
    'fixed_cell_endpoint_error': 'Control the moving endpoint angle',
    'fixed_cell_physical_drift': 'Derive the numerator estimate on a physical arm',

    'fixed_cell_relative_error': 'Bound the relative modulus error',
    'fixed_cell_log_envelope': 'Bound the logarithm on the deficit interval',
    'fixed_cell_inverse_radius': 'Derive the inverse-radius error from the two drift estimates',
    'fixed_cell_short_error': 'Control the endpoint correction near modulus one',

    'fixed_cell_drift_offset': 'Find the finite offset along a fixed-cell branch',
    'fixed_cell_scale_identity': 'Separate the two errors in the exponential scale',
    'fixed_cell_scale_limit': 'Recover the leading exponential scale',

    'separatrix_flow_solves': 'Solve the upper-energy Hamiltonian equations',
    'separatrix_projection_square': 'Write transverse displacement as an integral of a square',
    'separatrix_flow_transverse': 'Exclude a seam endpoint at positive travel time',
    'upper_energy_transverse': 'Apply the exclusion to every moving boundary trajectory',
    'zero_seam_no_upper_energy': 'Exclude the upper energy boundary at winding zero',
    'zero_seam_full_physical_count': 'Count all physical seam sources at winding zero',
    'seam_all_windings_unique_regular': 'Count one regular physical source in every winding class',

    'zero_seam_lift_iff': 'Recover the Cartesian position and real heading',
    'zero_seam_data_reaches': 'Reconstruct physical momentum and travel time',
    'zero_seam_data_surjective': 'Recover the chart from every oscillating physical source',
    'zero_seam_unique_oscillating_physical': 'Count the oscillating physical sources at winding zero',
    'rotating_flow_nonzero_u': 'Exclude every rotating Hamiltonian trajectory',
    'zero_seam_energy_range': 'Restrict the energy of every physical seam source',
    'zero_seam_full_count_iff': 'Reduce the full physical count to the upper energy boundary',
    'separatrix_chart_nonzero_u': 'Exclude all signed separatrix chart sources',

    'zero_cell_jacobian_neg': 'Strict determinant sign before the first quarter period',
    'oscillating_all_cells_jacobian_neg': 'Negative determinant in every finite-heading oscillating cell',
    'oscillating_flow_chart_regular': 'Regularity at the Hamiltonian endpoint',
    'zero_seam_endpoint_regular': 'Regularity of the zero-cell seam source',
    'oscillating_cartesian_det_pos': 'Jacobian sign in principal Cartesian coordinates',
    'oscillating_cartesian_flow_endpoint': 'Cartesian flow coordinates and their determinant',

    'zero_seam_level_rate': 'Positive slope in cell zero',
    'zero_seam_drift_loss': 'Bound the drift lost at the moving endpoint',
    'zero_seam_level_limits': 'Both endpoint limits of the cell-zero scalar',
    'zero_seam_unique_modulus': 'One simple modulus at every positive level',
    'zero_seam_chart_exists': 'Reconstruct the zero-cell source',
    'zero_seam_unique_source': 'Recover the normalized zero-cell source',
    'zero_seam_orientation': 'Positive time forces the orientation',
    'zero_seam_complete_chart_count': 'Count the entire normalized cell-zero oscillating chart',

    'unique_regular_nonzero_winding': 'The unique physical source is regular',
    'exterior_regular_nonzero_windings': 'Count all nonzero windings on the exterior ray',
    'useam_regular_nonzero_windings': 'Count all nonzero windings on the U=0 seam',

    'exterior_ray_below_height': 'Strict height gap at the threshold radius',
    'exterior_target_below_height': 'Strict height gap on the physical ray',
    'exterior_target_source_exclusions': 'Exclude rotating and separatrix endpoints together',
    'exterior_target_no_equilibrium': 'Exclude both equilibrium families',

    'exterior_angle_gap': 'The exterior direction has a positive gap',
    'exterior_ray_no_separatrix': 'Exclude the separatrix above the gap threshold',
    'exterior_target_no_separatrix': 'Apply the exclusion to the physical exterior ray',

    'critical_offset_fiber': 'One physical source at each admissible root',
    'critical_window_transfer': 'Transfer a complete root count to sources',
    'critical_admissible_neighborhood': 'Admissibility around the critical offset',
    'critical_physical_counts': 'Count the complete selected physical families',

    'critical_count_window': 'Choose one interval for all nearby scales',
    'critical_signed_window_counts': 'Count both signed residuals at finite scale',

    'quadratic_height_limit': 'Read the quadratic term from the peak height',
    'height_sign_cases': 'Strict height signs from the leading coefficient',
    'reflected_stationary_offset': 'Reflect the stationary offset',
    'critical_signed_height_chart': 'The four critical peak-height regimes',

    'peak_offset_hessian': 'Identify the offset curvature',
    'peak_time_hessian': 'Identify the mixed and inverse-scale entries',
    'stationary_height_hessian': 'Differentiate along the stationary graph',
    'critical_peak_coefficient': 'The peak velocity and quadratic height coefficient',

    'square_factor_curvature': 'Recover curvature from the quadratic factor',
    'critical_target_analytic': 'Joint analyticity at the critical target',
    'critical_residual_curvature': 'The exact critical curvature',
    'analytic_peak_graph': 'A nondegenerate maximum continues analytically',
    'critical_moving_peak': 'The moving critical offset',
    'critical_height_rate': 'The first derivative of the maximum height',

    'critical_modulus_square': 'Factor the critical modulus difference',
    'critical_gap_rate': 'Positive drift derivative at threshold',
    'critical_gap_factor': 'Factor the elliptic drift difference',
    'critical_residual_slice': 'The actual zero-scale residual is a negative square',
    'critical_residual_maximum': 'The critical root is a strict local maximum',
    'critical_slice_root_iff': 'The only admissible limiting root',
    'critical_source_confinement': 'Capture all large-scale selected sources',

    'linear_split': 'Roots of the first limiting quadratic',
    'quadratic_split': 'Roots after completing the square',
    'square_root_rates': 'Simplicity of the two limiting roots',
    'square_negative': 'A negative quadratic maximum excludes roots',
    'two_roots_at_peak': 'Locate both roots on the interval',
    'concave_peak_counts': 'Count the roots of a strictly concave residual',

    'bracket_zero': 'Why a bracket contains one zero',
    'low_critical_zero': 'The first critical interval',
    'middle_critical_zero': 'The middle critical interval',
    'high_critical_zero': 'The last critical interval',
    'critical_roots_ordered': 'Order the three critical roots',
    'critical_modulus_interior': 'The critical modulus stays in the real domain',

    'target_zero_below_ceiling': 'Exclude roots at and above the ceiling',
    'target_zero_unique_iff': 'Count the positive period-zero roots',

    'target_modulus_gap': 'Separate the modulus gap',
    'target_modulus_rate': 'The squared modulus falls as u increases',
    'target_modulus_domain': 'The unsquared domain test',
    'signed_target_intervals': 'Recover both signed arc intervals',
    'weighted_required_drift': 'The weighted target drift is constant',
    'weighted_residual_identity': 'Recover the original signed residuals',
    'target_rates_of_modulus_rate': 'Transfer the derivative to the target coordinate',
    'signed_target_rates': 'Positive target derivative at every root',
    'target_axial_inverse': 'Invert the target and modulus coordinates',
    'target_root_unique': 'Count the original residual on a fixed signed parameter',

    'signed_level_analytic': 'Joint analyticity of the signed level',
    'analytic_inverse_of_simple': 'Glue the local inverse branches',
    'signed_parameter_root': 'Unique modulus for both period regimes',
    'signed_scalar_rate': 'Nonzero derivative in the solved variable',
    'signed_analytic_inverse': 'Analytic inverse in cutoff and level',
    'branch_inputs': 'Analytic inputs along the target line',
    'signed_graph_of_inverse': 'Reconstruct the longitudinal graph',
    'axial_rate_negative': 'The longitudinal coordinate decreases with modulus',
    'signed_line_graph': 'Analytic graph on each signed arc',

    'density_identity': 'Combine the two derivative terms',
    'weighted_drift_rate': 'Differentiate the weighted drift',
    'weighted_drift_rate_positive': 'Strict positivity of the modulus derivative',
    'quarter_rate_positive': 'Positive complete quarter derivative',
    'acute_level_rate_positive_of_quarter': 'Differentiate the positive period contribution',
    'acute_level_rate_positive': 'Simplicity on the positive arc',
    'complementary_level_rate_positive_of_quarter': 'Differentiate the reflected drift',
    'complementary_level_rate_positive': 'Simplicity on the complementary arc',

    'acute_integral_eq': 'Recover the acute elliptic drift',
    'acute_level_strictMono': 'Order the positive-arc level',
    'acute_level_continuous': 'Continuity of the acute level',
    'acute_range_of_quarter_limit': 'Range in positive periods',
    'acute_modulus_unique': 'The unique positive-arc modulus',
    'acute_zero_limit': 'The period-zero ceiling',
    'acute_zero_range': 'Exact period-zero range',

    'complementary_level_strictMono': 'Order the complementary drift',
    'level_continuous': 'Continuity at the lower cutoff',
    'complementary_range_of_quarter_limit': 'Range of the complementary level',
    'complete_quarter_limit': 'Divergence at unit modulus',
    'complementary_modulus_of_limit': 'Reflect the incomplete integral',
    'complementary_modulus_unique': 'The unique negative-arc modulus',

    'weighted_drift_strictMono': 'Why the weighted drift increases',

    'full_angle_rises': 'The full angle rises on both signed arcs',
    'target_drift_falls': 'The required drift falls',
    'signed_source_modulus_order': 'The second source has smaller modulus',
    'momentum_product': 'Exact momentum product',
    'signed_source_momentum_order': 'Order the two momenta',
    'regular_clock_gap_rate': 'The regular clock gap increases',
    'clock_order_from_birth': 'Compare clocks from their common fold',
    'momentum_reciprocal_deficit': 'The reciprocal momentum deficit',
    'line_momentum_bounds': 'The universal clock-rate bound',
    'half_segment_clock_gap': 'Bound the clock-gap change by four thirds',
    'old_clock_anchor_margins': 'Compare the recorded base clocks',
    'new_clock_anchor_margins': 'Compare the period-three birth clock',

    'high_peak_dominates': 'A high local peak dominates its component',
    'high_critical_unique': 'Conditional uniqueness of a high stationary point',
    'positive_count_antitone': 'Root counts decrease weakly with level',
    'component_sign_consequences': 'What the sign predicate supplies',
    'conditional_two_maxima_counts': 'Conditional positive-level part of the conjecture',

    'nine_angle_derivative': 'Angle derivative on the two signed arcs',
    'nine_source_coordinate_det': 'Positive source-coordinate determinant',
    'nine_heading_rate': 'Heading derivative in the midpoint angle',
    'nine_heading_local_inverse': 'Recover the midpoint angle from heading',
    'nine_residual_change_det': 'Residual changes preserve nonsingularity',
    'nine_spatial_rank_iff': 'Transfer the scalar test to the two spatial errors',

    'nine_residual_on_arc': 'The spatial residual vanishes on the arc',
    'nine_residual_transverse': 'Transversality of the spatial equation',
    'nine_scalar_regular': 'Simple roots and the residual Jacobian',

    'full_winding_cardinal': 'Split the full fiber by winding',
    'full_winding_infinite': 'Infinitely many physical sources',
    'full_winding_countable_iff': 'Exactly what full-fiber countability requires',
    'nine_source_nonzero_windings': 'Nonzero windings at the nine-source target',
    'nine_modulus_deficit': 'Factorization of the modulus deficit',
    'nine_admissible_arcs': 'The two admissible signed intervals',
    'nine_signed_midpoint': 'Recover the sign lost by squaring',
    'nine_radicals_and_modulus': 'Positive radicals and the modulus identity',

    'oscillating_heading_clock': 'Recover the travel time from heading',
    'oscillating_principal_clock': 'First half-period and orientation',
    'oscillating_principal_time_unique': 'Unique time at a fixed initial phase',

    'radial_height_curvature': 'Strictly positive radial curvature',
    'radial_intercept_simple': 'The tangency equation is nondegenerate',
    'radial_tangency_analytic': 'Analytic motion of the tangency',
    'analytic_slope_is_minimum': 'Identification of the analytic minimum',

    'height_asymptote_bound': 'A finite error bound for the slant asymptote',
    'height_slope_asymptote': 'How fast the boundary and its tangent approach the asymptote',
    'ray_slope_endpoint_limits': 'The two endpoint limits of the polar slope',
    'tangent_intercept_falls': 'Why the tangent intercept decreases',
    'unique_radial_tangent': 'Exactly one tangent line through the origin',

    'plane_chart_unit': 'Length of a rectified unit ray',
    'plane_sheet_open_convex': 'Convexity in the physical plane',
    'plane_sheet_components': 'Two fixed-heading target components',
    'physical_axial_ray': 'The radius threshold on the zero-transverse ray',
    'boundary_heading_no_separatrix': 'An explicit boundary exclusion radius',
    'boundary_heading_no_equilibria': 'Excluding both equilibrium classes',

    'radial_height_slope_rises': 'The positive-radius slope increases',
    'signed_height_strict_convex': 'Strict convexity of the signed boundary',
    'ray_slope_branches': 'The two monotone slope branches',
    'radial_intermediate_exact': 'Exactly two transverse crossings',
    'radial_contact_exact': 'A unique radius at tangency',

    'ray_height_lower_line': 'A lower line for the boundary',
    'ray_slope_trap': 'A finite interval for low slopes',
    'ray_slope_minimum': 'A positive minimum below w',
    'ray_threshold': 'Exact threshold for a positive radial gap',
    'ray_two_intersections': 'Two intersections around a point of lower slope',
    'ray_threshold_contact': 'What happens at the minimum slope',

    'height_lt_asymptotic_line': 'A finite point below the asymptote',
    'exterior_gap_rate': 'Why the ray crosses transversely',
    'exterior_radial_crossing': 'One crossing on an exterior ray',

    'flip_numerator_chart': 'Two independent offsets',
    'neighborhood_critical_level': 'Why bounded levels disappear',
    'neighborhood_level_clause': 'The level bound throughout the double-flip neighborhood',

    'central_critical_graph': 'The critical curve at a regular central source',

    'squared_horizontal_realization': 'The squared midpoint sine',
    'central_squared_rates': 'Motion of modulus and amplitude',
    'central_cubic_expansion': 'The nonzero central cubic',
    'central_cusp_derivative_tests': 'Both derivative tests in one chart',

    'central_unfolding_rate': 'The central cusp unfolding derivative',

    'cell_map_analytic': 'Analyticity of the full cell chart',
    'central_midpoint_parity': 'Reflection about the central midpoint',
    'central_horizontal_graph': 'Recovering modulus and amplitude',
    'central_reduced_parity': 'Symmetry after fixing the horizontal target',

    'smooth_unit_integral': 'Smooth dependence under a fixed integral',
    'smooth_fold_factor': 'Smoothness of the curvature factor',
    'signed_fold_coordinate': 'The signed square coordinate',
    'inverse_fiber_coordinate': 'Inverting the signed modulus',
    'complementary_fold_normal_form': 'The noncentral complementary fold',

    'moving_fold_factor': 'Quadratic displacement from a moving minimum',
    'complementary_fold_factor': 'Quadratic displacement in the full endpoint',

    'moving_minimum': 'Following a nondegenerate scalar minimum',
    'reduced_critical_curvature': 'Curvature in the full endpoint coordinates',
    'moving_critical_modulus': 'How the critical modulus moves',

    'reduced_horizontal_smooth': 'The horizontal endpoint with heading free',
    'fold_vertical_coordinates': 'Solving jointly for amplitude',
    'fold_coordinate_realization': 'Realizing nearby vertical coordinates and headings',

    'critical_level_analytic_graph': 'An analytic graph for the fixed-V fiber',
    'positive_square': 'A positive square at an analytic minimum',
    'critical_fiber_square': 'The exact square on the complementary fold fiber',

    'midpoint_heading_inverse': 'Recovering the midpoint angle from heading',
    'midpoint_heading_smooth': 'Smoothness of the midpoint inverse',
    'reduced_heading_slice': 'The restricted map inside the full endpoint',

    'cell_chart_reflection': 'Reflection of the full endpoint chart',
    'reflected_central_endpoint_rank': 'Rank at every reflected central source',

    'central_endpoint_differential': 'The differential for a joint variation',
    'central_endpoint_rank': 'When the central endpoint loses another rank',

    'full_cell_chart_endpoint': 'The physical endpoint in a full cell chart',
    'central_endpoint_columns': 'The three derivative columns at a central source',

    'critical_target_minimum': 'Why the critical target is a complementary fold threshold',
    'critical_target_physical_count': 'Exactly 4n−2 sources at the critical target',

    'ray_reciprocal_drift_bound': 'Controlling the period error along a fixed ray',
    'physical_zero_ray_count': 'Rounding the maximum and central indices',
    'physical_zero_farfield': 'The zero-heading far-field count',

    'inverse_maximum_central_le': 'The central index bounds the maximum from below',
    'inverse_maximum_radius_cap': 'An upper bound on the maximum at every radius',

    'critical_overlap_physical_count': 'The count at a common integer threshold',
    'threshold_direction_deficit': 'How fast the least modulus approaches the ray direction',

    'moving_angles_smooth': 'Smooth endpoint angles through a cosine flip',
    'elliptic_arc_smooth': 'Smooth dependence on modulus and arc endpoints',

    'reciprocal_drift_rate': 'How the reciprocal period changes with squared modulus',
    'moving_level_profile_limit': 'The first-order limit of the reconstructed level',

    'elliptic_arc_rate': 'How endpoint motion changes the elliptic arc',
    'moving_arc_first': 'The constant and linear terms of the elliptic residual',

    'signed_angle_lifts': 'Choosing the forward endpoint angles',
    'moving_angle_rates': 'First scale derivatives of the endpoint angles',

    'moving_circle_smooth': 'Smoothness of the rescaled circle coordinates',
    'moving_modulus_second_limit': 'Differentiating the squared-modulus limit twice',

    'positive_sample_extrapolation': 'Four positive samples control the missing endpoint',
    'positive_sample_sign': 'Testing the curvature at four positive displacements',
    'positive_curvature_representation': 'The physical polynomial at positive displacements',

    'scaled_curvature_cubic': 'Why angle differentiation gives a cubic',
    'affine_representation': 'Smooth coefficients of the physical level',
    'physical_curvature_cubic': 'The exact physical curvature is cubic',

    'residual_eq_of_transverse': 'The forward displacement is constant along a longitudinal slice',
    'physical_level_longitudinal_difference': 'The physical level is affine in longitudinal displacement',

    'level_profile_first': 'First derivative of the rescaled level profile',
    'level_profile_second': 'Second derivative of the rescaled level profile',
    'fixed_target_scaled_rotation': 'Exact rotation of the fixed target',
    'scaled_rotation_bounds': 'Cubic drift error and limiting width',
    'moving_left_cosine': 'Reconstructing the moving endpoint cosine',
    'moving_left_cosine_limit': 'Limit of the moving endpoint cosine',
    'four_sample_transfer': 'Four samples control every cubic coefficient',
    'four_sample_critical_sign': 'A four-sample sign criterion at physical critical roots',
    'moving_modulus_identity': 'Exact moving squared modulus',
    'moving_modulus_limit': 'Limiting correction to the squared modulus',

    'critical_numerator_polynomial': 'The critical numerator as a polynomial',
    'physical_critical_identity': 'Critical polynomial in physical circle coordinates',
    'uniform_critical_coefficients': 'Uniform limit of the physical critical quadratic',
    'critical_level_above_one': 'The level exceeds one at positive critical roots',
    'circle_regular_numerator': 'Agreement with the regular fixed-target numerator',
    'cone_level_argument': 'Elliptic argument in the regular numerator',

    'endpoint_cosine_remainders': 'Cubic error in the endpoint cosines',
    'cosine_product_remainder': 'Fourth-order error in the cosine product',
    'compactified_root_sign': 'Root sign at finite and infinite scaled drift',
    'compact_coefficient_stability': 'Uniform curvature sign under coefficient errors',
    'physical_coefficient_tolerance': 'One tolerance on a compact physical parameter set',
    'critical_leading_error': 'Error in the leading critical coefficient',

    'curvature_negative_at_positive_root': 'Curvature at a positive limiting root',
    'uniform_negative_tail': 'A uniform bound for the cubic tail',

    'long_seam_inverse_derivative': 'Recovering squared modulus from the seam radius',
    'long_seam_radius_unfolding': 'Variation of the angular slope along the seam',

    'long_chart_physical_components': 'Phase and time in the long chart',
    'long_chart_physical_endpoint': 'The physical endpoint in the moving basis',
    'long_chart_coordinate_recovery': 'Recovering the signed angular coordinate',
    'cusp_threshold_source': 'The source at the long-branch threshold',

    'long_transverse_slope': 'A symmetric formula for the transverse slope',
    'long_chart_transverse_cubic': 'The third transverse derivative',
    'long_transition_chart_criterion': 'The two cusp signs at the actual transition',

    'long_chart_seam_tangent': 'The tangent at the long seam',
    'long_chart_mixed_derivative': 'How the transverse slope changes with modulus',
    'long_chart_angular_curvature': 'The longitudinal curvature at a singular radius',

    'cusp_slope_identity': 'An elliptic integral for the boundary term',
    'long_cusp_slope_gap': 'The strict slope inequality',
    'long_cusp_reduced_cubic': 'Why the cusp coefficient is negative',

    'short_period_window_nhds': 'An interior time in the actual period',
    'short_physical_partition': 'Only seam sources near the minimum',
    'short_physical_local_count': 'Physical sources on either side of the minimum',
    'short_decode_continuous': 'Continuity of short-branch source coordinates',
    'short_fold_concentration': 'Both short-branch sources approach the minimum',
    'short_fold_neighborhood_count': 'The local fold count in physical coordinates',

    'cusp_source_window_nhds': 'A neighborhood isolating the long cusp',
    'cusp_seam_window_singleton': 'The unique seam source near the long cusp',
    'cusp_off_cell_count': 'Counting canonical off-seam sources',
    'cusp_physical_local_count': 'One, one and three physical sources',

    'cusp_initial_lift_at_threshold': 'Initial phase at the transition',
    'cusp_initial_lift_continuous': 'Continuity of the initial phase lift',
    'cusp_midpoint_parity': 'Which midpoint the two sources approach',
    'cusp_initial_lift_decode': 'Recovering the canonical initial phase',
    'cusp_physical_source_limit': 'Convergence to the long seam source',

    'cusp_phase_cosine_eq': 'The signed midpoint cosine',
    'cusp_phase_cosine_threshold': 'The cusp midpoint lies on the cosine axis',
    'cusp_midpoint_circle_limit': 'The two midpoint phases meet',

    'cusp_clock_continuous': 'Continuity of travel time',
    'cusp_clock_eq': 'Travel time in the Maxwell period',
    'cusp_observable_limit': 'Continuous functions of the modulus',
    'cusp_modulus_time_limit': 'Modulus and travel time at the cusp',
    'cusp_clock_at_long_source': 'Travel time on the long branch',

    'cusp_off_modulus_window': 'Where the two extra sources lie',
    'cusp_branch_window_count': 'One, one and three on the selected branches',
    'ray_below_cusp_transverse_zero': 'Sources at and below the transition lie on the seam',
    'short_minimum_off_exclusion': 'No off-seam sources near a short minimum',

    'seam_join_endpoint_det': 'Endpoint Jacobian at the join',
    'seam_join_initial_det': 'Covector Jacobian at the join',
    'seam_join_det_ratio': 'The determinant ratio is m squared',
    'join_endpoint_strict': 'Strict derivative of the amplitude endpoint',
    'seam_join_physical_local': 'Exactly one source near the join',

    'short_minimum_local_count': 'Local count at a short-branch minimum',

    'stationary_local_counts': 'Zero, one or two nearby roots',

    'stationary_level_order': 'A stationary level has a double root',
    'stationary_scalar_square': 'A signed square on a fixed slice',

    'stationary_residual_second': 'Curvature at a stationary integer hit',
    'residual_off_hit': 'The residual away from a hit',
    'stationary_determinant_derivative': 'Derivative of the spatial determinant',
    'stationary_chart_rate': 'The signed stationary determinant rate',
    'stationary_kernel_line': 'The kernel is a line',
    'determinant_direction': 'Derivative along the kernel direction',

    'spatial_determinant': 'Determinant in the rotating frame',
    'transverse_component': 'The transverse column has a unit component',
    'residual_derivative': 'Differentiate the scalar level at a hit',
    'residual_at_hit': 'The residual differentiates to minus the determinant',
    'regular_iff_slope': 'Regularity test in scalar coordinates',

    'exterior_quarter_gap': 'Drift at the quarter period',
    'exterior_angular_factor': 'A square bounds the angular term',
    'exterior_opposite_signs': 'The second half points inside',
    'exterior_first_half': 'Only the first half of each period can reach an exterior target',

    'exterior_component_bounds': 'Two bounds from the midpoint coordinates',
    'exterior_drift_bound': 'A ceiling on the drift',
    'exterior_heading_modulus': 'The heading forces a lower modulus',
    'midpoint_completed_period_drift': 'The drift in completed periods',
    'exterior_period_bound': 'How many periods can fit before arrival?',

    'dilation_threshold_mono': 'How the geometric lower bound changes',
    'dilation_uniform_gap_ceiling': 'One upper bound for every large scale',
    'dilation_obstruction_tail': 'Why a positive gap rules out both signs',

    'dilation_local_source_count': 'One source near each limiting root',
    'dilation_eventual_two_sources': 'Exactly two sources for a fixed sign',
    'dilation_two_sources_both_signs': 'A common threshold for both signs',

    'dilation_reconstruct_direction': 'Recovering the direction and offset',
    'dilation_reconstruct_source': 'Recovering the signed endpoint',
    'dilation_source_inverse': 'Recovering the original source parameters',
    'dilation_root_iff_unique_source': 'One source at each scalar root',

    'dilation_residual_reflection': 'Changing the sign reverses the scale parameter',
    'dilation_residual_zero_slice': 'The equation at zero inverse scale',
    'dilation_residual_analytic': 'Analyticity of the finite-scale equation',
    'dilation_local_branch': 'One analytic branch near each simple root',

    'dilation_polynomial_level': 'A polynomial that extends to the closed arc',
    'dilation_source_polynomial_zero': 'The polynomial satisfied by each physical source',
    'dilation_polynomial_localization': 'Compactness confines perturbed roots',
    'dilation_two_root_confinement': 'Excluding sources away from the two limiting coordinates',

    'dilation_source_polynomial': 'The exact finite-scale modulus',
    'dilation_corrected_direction': 'How far the endpoint direction can move',
    'dilation_eventual_exclusion': 'When neither family has a large-scale source',

    'dilation_zero_scale': 'The source formula at infinite scale',
    'dilation_square': 'Distance above the minimum',
    'dilation_quadratic': 'A quadratic in the squared source coordinate',
    'dilation_threshold_roots': 'The unique minimum',
    'dilation_limiting_arc': 'Which limiting coordinates are admissible',
    'dilation_limiting_roots': 'Exactly two simple limiting roots',

    'dilation_limit_unique': 'The unique limiting modulus',
    'dilation_inverse_gap_bound': 'A global bound for the inverse of K minus E',
    'dilation_source_error': 'Drift error at an individual scale',
    'dilation_uniform_limit': 'One clock limit for both signs',

    'dilation_core_integral': 'The integral behind the intercept',
    'dilation_intercept_identity': 'Why the intercept is positive',
    'dilation_j_rate': 'The two coordinate derivatives of the incomplete action',
    'dilation_j_transverse': 'Derivative at fixed modulus',
    'dilation_signed_variation': 'First variation on both signed arcs',
    'dilation_clock_decomposition': 'Splitting the signed clock',
    'dilation_source_momentum': 'Recovering momentum from the endpoint',
    'dilation_normalized_clock_rate': 'Derivative of time divided by scale',

    'period_elliptic_balance': 'How the elliptic derivative terms cancel',
    'period_direction_lengths': 'Two squared lengths determine the endpoint variation',
    'period_source_coordinates': 'Endpoint coordinates and momenta in the source chart',
    'period_moving_variation': 'First variation along a moving source',
    'period_fixed_target_gap': 'The clock gap along a fixed-target branch',

    'period_label_variation': 'Variation of the real period label',
    'period_branch_clock_gap': 'Integrating the clock derivative on one branch',

    'periodAction_rate': 'The derivative of the period action',
    'periodAction_strictMono': 'Why the action increases',
    'periodAction_integral': 'The action as a quarter-period integral',
    'periodAction_bounds': 'Why the action lies between zero and four',

    'corner_inv_speed_quartic': 'A quartic bound for the inverse-speed integrand',
    'corner_complete_energy_bounds': 'Bounds for the complete elliptic integral of the second kind',
    'corner_complete_drift_bounds': 'Bounds for the period translation length',
    'corner_drift_quartic_coefficients': 'The four coefficients in the translation polynomial',

    'corner_modulus_identity': 'The modulus derivative in terms of the longitudinal gap',
    'corner_cosine_jets': 'Endpoint cosine rates without division by the transverse displacement',
    'corner_gap_rate': 'Differentiating the longitudinal gap',
    'corner_modulus_second': 'The second modulus derivative at the evaluation point',
    'corner_level_balance': 'The first derivative balance at every regular chart point',
    'corner_bracket_rate': 'Differentiating the physical bracket at stationarity',
    'corner_physical_curvature': 'The fixed-target second derivative',
    'corner_certificate_coordinates': 'Identifying each input of the interval calculation',
    'corner_certificate_curvature': 'What the interval curvature formula measures',
    'corner_certificate_predicate': 'Translating the interval test into the physical conclusion',
    'corner_curvature_extension': 'Why the curvature expression extends to the bisector',

    'corner_sine_moment': 'A lower bound from the midpoint sine',
    'corner_negative_constant': 'Why the quadratic is negative at zero',
    'corner_stable_roots': 'The rationalized positive root',
    'corner_polynomial_identity': 'Factoring the actual level numerator',
    'corner_complement_reflection': 'The two complementary elliptic increments',
    'corner_opposite_roots': 'Exactly one positive algebraic root',
    'corner_physical_branch': 'Which root is physical at positive longitudinal displacement?',
    'corner_recorded_size': 'The certificate has 741 leaves',
    'corner_recorded_cover': 'Every manuscript parameter triple lies in a recorded leaf',

    'corner_offset_integral': 'The difference between offset and arc length',
    'corner_period_bounds': 'Two period estimates for the corner calculation',
    'corner_arc_bounds': 'Estimating the short arc throughout the corner',
    'corner_critical_product': 'Opposite signs at a stationary root',
    'corner_stationary_bounds': 'Bounding both orientations with one sign test',
    'corner_numerator_equation': 'The regular numerator gives the corner quadratic',
    'corner_root_bounds': 'Short and complementary endpoint roots',
    'corner_physical_coordinates': 'Reading the equation in the physical chart',
    'corner_physical_bounds': 'The two residual corner bounds for physical stationary points',

    'second_integral_error': 'Bounding the elliptic speed integral',
    'drift_remainder_variation': 'How much the logarithmic remainder can vary',
    'drift_remainder_bound': 'A bounded logarithmic remainder',
    'boundary_compact_data': 'Bounding the short integral at both ends of the chart',
    'boundary_tail_bounds': 'Growth of the numerator and denominator at fixed radius',
    'boundary_endpoint_limits': 'The two limiting heights',
    'boundary_large_radius_bounds': 'Uniform bounds across the real line',
    'boundary_approach_from_above': 'Which side of the limits the level occupies',
    'boundary_positive_maximum': 'A positive maximum is attained',
    'smooth_boundary_level': 'Smoothness of the physical boundary level',
    'boundary_count_from_stationarity': 'The count follows from uniqueness of the stationary point',

    'terminal_drift_rate': 'Differentiating the terminal arc at fixed modulus',
    'terminal_integral_identity': 'Integrating the terminal arc through the center',
    'residual_via_terminal_lift': 'A single terminal amplitude for both signs',
    'boundary_residual_formula': 'The elliptic residual equals the boundary integral',
    'boundary_level_identity': 'The explicit level of the boundary source',
    'boundary_level_source': 'An integer of the explicit level selects its physical period',
    'boundary_source_bijection': 'All integer intersections and all rotating sources',
    'boundary_chart_connected': 'One connected component of boundary slopes',
    'continuous_boundary_level': 'Continuity through the full boundary chart',
    'boundary_sources_from_peak': 'From the physical peak to the exact boundary count',

    'boundary_modulus_deficit': 'Factoring the modulus deficit',
    'boundary_domain': 'The exact boundary domain',
    'boundary_coordinate_bijection': 'An interval parametrizes all admissible slopes',
    'boundary_real_chart': 'One real chart for the boundary slopes',
    'boundary_ratio_recovery': 'Recovering the coordinate from endpoint data',
    'boundary_endpoint_data': 'Endpoint coordinates throughout the chart',
    'boundary_seam_excluded': 'The transverse displacement cannot vanish',
    'boundary_source_coordinate': 'Each positive-sign source has one real coordinate',
    'boundary_negative_source': 'No negative-sign rotating source for R above two',
    'boundary_period_source': 'The canonical residual selects the actual period',
    'boundary_transverse_rate': 'The transverse displacement increases strictly',
    'boundary_edge_moduli': 'Endpoints and the interior zero of g',

    'rising_half_range': 'Which levels occur on a rising branch?',
    'boundary_integer_count': 'Counting integer levels at a single peak',
    'boundary_rounding_error': 'The rounding error is strictly less than one',
    'boundary_integral_error': 'A direct bound for the boundary integral',
    'chart_integral_error': 'Uniform integral error at every radius above two',

    'horizontal_boundary_direction': 'Geometry of the reversed horizontal direction',
    'horizontal_time_pairing': 'Reversing a horizontal trip preserves its arrival time',
    'horizontal_boundary_count': 'Equal source counts at every radius',

    'zero_heading_forces_rotation': 'Why returning to zero heading forces rotation',
    'rotating_zero_physical_source': 'Realizing a rotating source by Hamiltonian flow',
    'physical_zero_fiber': 'The rotating chart exhausts the physical fiber',
    'physical_zero_count': 'Counting all zero-winding Hamiltonian sources',

    'zero_cell_interval': 'The exact angle interval in cell zero',
    'zero_cell_regular': 'Cell zero has a regular Jacobian',
    'zero_cell_boundary_fiber': 'A single boundary solution on the Maxwell edge',
    'zero_cell_modulus_bounds': 'Why solutions cannot escape at either end of the modulus interval',
    'zero_cell_regular_count': 'Continuing the boundary count along a vertical target ray',
    'zero_cell_singleton': 'Exactly one raw source in complementary cell zero',
    'rotating_zero_count': 'The exact rotating zero-heading formula',
    'complementary_maxwell_value': 'The Maxwell function at a reconstructed half-time',
    'complementary_time_separation': 'The travel-time threshold separates complementary cell zero',
    'central_time_separation': 'All positive central periods exceed the first Maxwell root',

    'central_complementary_iff': 'Testing whether two descriptions give the same source',
    'central_overlap_label': 'The shared source must have label S',
    'central_cell_overlap': 'Which central periods belong to both families',
    'central_overlap_count': 'The double-count correction',
    'central_left_index': 'The left inverse label at the shared modulus',
    'rotating_zero_fiber_decomposition': 'Every rotating source lies in one of the two families',
    'rotating_zero_count_reduction': 'The full rotating count in terms of cell zero',
    'rotating_formula_iff_cell_zero': 'The remaining condition for the rotating count',

    'central_endpoint': 'Evaluating the endpoint at a central period',
    'central_radius_range': 'Exactly one modulus at a prescribed radius',
    'central_index_comparison': 'Reading the angular threshold from the period index',
    'central_sine_count': 'Counting sine levels over one full phase period',
    'central_target_radius': 'Eliminating the midpoint from the endpoint equations',
    'central_phase_index_count': 'Two, one or zero phases at the selected modulus',
    'central_sources_at_modulus': 'Canonical phases parametrize distinct central sources',
    'central_cell_source_count': 'Counting actual central geodesic sources in a period',
    'central_cells_disjoint': 'Distinct central periods cannot give the same source',
    'disjoint_cell_floor': 'Summing a disjoint integer-indexed source family',
    'central_sources_floor_count': 'The full central-source floor formula',

    'inverse_maximum_half_le': 'Why the inverse supremum is at least one half',
    'complementary_cells_disjoint': 'Different labels give different sources',
    'positive_cells_floor_count': 'The exact total across positive complementary cells',
    'complementary_fiber_split': 'Separating cell zero from the positive cells',

    'inverse_left_at_minimum': 'The left angle attains the critical label',
    'inverse_maximum_at_threshold': 'The inverse maximum equals the critical label',
    'inverse_maximum_below_first': 'The inverse maximum stays below one before the first cell',
    'inverse_maximum_comparison': 'Comparing a source label with the inverse maximum',
    'inverse_maximum_source_count': 'Counting geodesic sources by the inverse maximum',

    'integer_cell_coordinates': 'One angle representative for each integer-cell label',
    'integer_cell_source_count': 'Counting actual complementary sources in one positive cell',

    'critical_fibers_concentrate': 'Every nearby solution lies near the minimum',
    'zero_count_near_threshold': 'Two solutions on opposite sides of the critical modulus',
    'cellEndpoint_contDiffAt': 'Smoothness of the endpoint map',
    'cellEndpoint_regular_chart': 'Noncritical targets have a local inverse',
    'zero_count_regular_sheets': 'The number of solutions is locally constant above the minimum',
    'zero_count_above_threshold': 'Exactly two solutions above the minimum',
    'zero_count_positive_cell': 'The full two, one or zero count in a positive cell',

    'real_cell_radius_identity': 'The drift is a Euclidean distance',
    'real_cell_drift_floor': 'A lower bound throughout the strip',
    'fixed_target_modulus_bounds': 'Bounded targets stay inside the modulus interval',
    'fixed_target_compact_sublevel': 'Compactness of the fixed-target sublevels',
    'fixed_target_minimum_is_critical': 'Every global minimum has zero determinant',
    'fixed_target_global_minimum': 'The unique global minimum on the entire level',
    'zero_count_lower_fibers': 'Below and at the critical value',
    'zero_count_threshold_diverges': 'Critical values diverge with the cell label',
    'real_cell_ordering_lemma': 'Strict ordering for real cell labels',

    'critical_system_regular': 'Why the critical point moves smoothly with the label',
    'critical_label_graph': 'The smooth physical branch in the real label',
    'criticalValue_label_rate': 'The exact envelope derivative',
    'criticalValue_strictMono': 'Strict ordering of the critical values',
    'zero_count_critical_source_unique': 'A target can be critical in at most one cell',
    'zero_count_gluing_alpha': 'The gluing point has positive determinant factor',

    'critical_level_graph': 'The smooth fixed-target curve',
    'fixed_target_u_rate': 'The slope along a fixed-target curve',
    'critical_level_alpha_rate': 'Crossing the determinant zero at fixed target',
    'critical_level_curvature': 'Positive curvature at the critical point',
    'fixed_target_unique_critical_minimum': 'The unique critical point on a target level',
    'real_cell_label_minor': 'An affine relation cancels the amplitude derivative',
    'critical_label_quotient': 'The positive label contribution at a critical point',

    'criticalTarget_small_bound': 'A bound for small modulus',
    'criticalTarget_lower_limit': 'The target tends to zero',
    'criticalTarget_upper_limit': 'The target tends to infinity',
    'criticalTarget_range': 'One modulus for each positive critical target',

    'criticalAmplitude_spec': 'The selected critical amplitude',
    'criticalAmplitude_smooth': 'The critical amplitude varies smoothly',
    'critical_root_rates': 'Total derivatives along the critical root',
    'critical_root_rates_positive': 'Positive half-time and target derivatives',
    'criticalTarget_strictMono': 'The critical target increases with modulus',

    'real_cell_integral_rates': 'How the two elliptic integrals change',
    'real_cell_v_amplitude_rate': 'Target variation with amplitude',
    'real_cell_root_v_rate': 'The target increases with amplitude at the critical root',
    'real_cell_restricted_determinant': 'The determinant of the zero-heading chart',

    'real_cell_energy_floor': 'A uniform lower bound for incomplete energy',
    'real_cell_negative_energy': 'The negative root stays above minus thirty degrees',
    'real_cell_negative_substitution': 'The negative-amplitude substitution',
    'real_cell_negative_numerator': 'A positive numerator on the negative branch',
    'real_cell_negative_margin': 'The explicit real-label margin',
    'real_cell_ordering_numerator_positive': 'The sign at every physical root',

    'real_cell_boundary_positive': 'Positivity at the active lower boundary',
    'real_cell_factor_positive': 'Both lower boundaries of the sign factor',
    'real_cell_positive_substitution': 'Exact substitution for the ordering numerator',
    'real_cell_acute_numerator': 'The ordering numerator on the physical positive-amplitude branch',

    'real_cell_normalized_derivative': 'A monotone quotient for real labels',
    'real_cell_positive_interval': 'The positive target interval',
    'real_cell_root_derivative': 'The slope at a crossing',
    'real_cell_unique_root': 'One root in each positive target interval',
    'real_cell_root_location': 'Locating the root on either side of zero',
    'real_cell_root_identities': 'Four exact identities at the root',

    'complementary_drift': 'Displacement after a half-period shift',
    'complementary_endpoint': 'The signed midpoint endpoint',
    'complementary_time_positive': 'The reconstructed time is positive',
    'complementary_source_iff': 'Testing the reconstructed physical endpoint',
    'complementary_time_identification': 'When two reconstructed times coincide',
    'complementary_normalization': 'Recovering the integer label from a time',
    'complementary_source_exhaustion': 'Recovering a label from every complementary hit',
    'complementary_source_lift': 'Why midpoint lifts give the same physical source',
    'complementary_modulus_recovery': 'Recovering the modulus from the momenta',
    'complementary_source_bijection': 'The complete complementary source bijection',
    'complementary_hamiltonian_source': 'Realization by the Hamiltonian flow',

    'complementary_angle_error': 'The endpoint angles approach opposite quarter turns',
    'incomplete_drift_error': 'Bounding the incomplete elliptic drift',
    'complementary_index_error': 'An explicit error for both indices',
    'complementary_index_limit': 'The two limiting index values',
    'complementary_index_bounded': 'Boundedness on the whole admissible interval',

    'complementary_displacement_bound': 'A uniform bound at modulus one',
    'complementary_angles': 'The two angular solutions',
    'complementary_gluing': 'Where the two representatives coincide',
    'complementary_index': 'Recovering the two endpoint coordinates',

    'eliminate_displacement': 'Eliminating the displacement',
    'angular_feasibility': 'When the angular equation has a solution',
    'exact_threshold': 'The least admissible squared modulus',

    'bisector_family_zero': 'Recovering the limiting quadratic',
    'bisector_family_even': 'Reflection leaves the numerator unchanged',
    'bisector_family_polynomial': 'The exact quadratic away from the bisector',
    'compact_bisector_positive_root': 'The unique positive root persists',
    'bisector_positive_even': 'The selected positive root is even',
    'compact_even_quadratic_error': 'Why the linear term vanishes uniformly',
    'compact_bisector_target_expansion': 'Choosing the limiting root on each side',
    'bisector_manuscript_continuation': 'Root count and rate in the manuscript parameters',
    'bisector_positive_smooth': 'Smoothness of the positive branch',
    'bisector_physical_height': 'The height at a reconstructed trial',
    'compact_bisector_height_expansion': 'The height limit on compact phase sets',
    'bisector_physical_stationarity': 'Returning to the physical angular derivative',

    'bisector_factor': 'The boundary numerator splits into two factors',
    'bisector_positive_integral': 'Why the offset exceeds the incomplete integral',
    'bisector_reflection': 'Reflecting the half-angle',
    'bisector_boundary_roots': 'Which of the two boundary roots is positive?',

    'critical_root_difference': 'Subtracting two stationary equations',
    'compact_inner_root_isolation': 'A fixed isolation radius for the scaled target',
    'critical_two_targets': 'Two distinct roots exhaust the quadratic',
    'compact_two_target_classification': 'Uniform physical separation of the two targets',
    'inner_manuscript_isolation': 'Isolation around the limiting inner target',
    'outer_manuscript_isolation': 'Isolation around the limiting outer target',

    'joint_level_smooth': 'Regularity of the displaced level',
    'joint_vertical_curvature': 'Differentiating curvature with moving angles',
    'critical_level_families_smooth': 'Joint regularity on the selected branches',
    'compact_inner_curvature_expansion': 'The inner curvature on compact phase sets',
    'compact_outer_curvature_expansion': 'The outer curvature on compact phase sets',
    'compact_inner_strict_maxima': 'Strict inner maxima on compact phase sets',
    'compact_outer_strict_maxima': 'Strict outer maxima on compact phase sets',

    'joint_critical_heights': 'Analytic continuation of both critical heights',
    'compact_inner_height_expansion': 'The inner height on compact phase sets',
    'compact_outer_height_expansion': 'The scaled outer height on compact phase sets',

    'compact_modulus_error': 'A uniform bound from local slopes',
    'compact_inner_target_error': 'A common error bound for the inner target',
    'compact_outer_target_error': 'A common error bound for the outer target',
    'compact_inner_target_expansion': 'The inner target expansion on compact sets',
    'compact_outer_target_expansion': 'The outer target expansion on compact sets',

    'joint_arc_modulus_rate': 'The modulus derivative with moving endpoints',
    'joint_critical_coefficients': 'Analytic coefficients of the stationarity equation',
    'joint_critical_targets': 'Analytic motion of the critical targets',
    'joint_target_stationarity': 'The targets are stationary as the angles vary',
    'compact_target_stationarity': 'One stationarity threshold for compact phase sets',

    'rotation_analytic': 'The rotation factors through zero modulus',
    'rotation_zero': 'The removable central value',
    'rotation_physical': 'Agreement with the positive-modulus rotation',
    'regular_inner_physical': 'The regular chart on the inner branch',
    'regular_outer_physical': 'The regular chart on the outer branch',
    'regular_outer_zero': 'The limiting outer slice',
    'regular_level_smooth': 'Three derivatives across the central slice',
    'regular_vertical_curvature': 'Differentiating displacement curvature in the modulus',
    'displacement_curvature': 'Return to physical displacement',
    'physical_outer_curvature': 'Curvature and strict maximality of the outer branch',
    'regular_inner_zero': 'The limiting inner slice in bisector coordinates',
    'physical_inner_curvature': 'Curvature and strict maximality of the inner branch',

    'normalized_primitive_analytic': 'Analyticity on a fixed integration interval',
    'normalized_arc_analytic': 'The normalized arc through zero modulus',
    'normalized_length_at_zero': 'The period after removing the zero factor',
    'physical_arc_factor': 'The exact modulus factor in the arc integral',
    'physical_length_factor': 'The exact modulus factor in the period',
    'normalized_length_analytic': 'Analyticity of the normalized period',
    'central_coefficients_analytic': 'Analytic coefficients of the critical equation',
    'central_coefficients_limit': 'The two coefficients at zero modulus',
    'analytic_outer_target': 'Analyticity of the outer target formula',
    'normalized_arc_rate': 'A varying modulus and moving endpoints',
    'physical_normalized_level': 'The normalized and physical levels agree',
    'fixed_target_polynomial': 'The polynomial is the physical central slope',
    'fixed_target_center': 'The central value on the reconstructed chart',
    'physical_outer_continuation': 'Continuation of the outer target and its height',
    'inner_coefficient_center': 'The inner root in the physical coefficients',
    'physical_inner_continuation': 'Analytic continuation of the inner target',
    'physical_inner_height': 'The inner height and local uniqueness',

    'outer_mass_rate': 'The central radial velocity',
    'outer_level_roots': 'The two zeros of the central slope',
    'outer_radius_balance': 'A weighted sum of the two squared radii',
    'outer_peak_bound': 'The central peak dominates the entire limiting chart',
    'outer_root_transverse': 'The central root is transverse',
    'outer_level_curvature': 'The curvature in endpoint coordinates',
    'outer_manuscript_peak': 'The three outer-branch coefficients',
    'two_scaled_targets': 'Why the two target roots exhaust the quadratic',
    'outer_root_analytic': 'Analytic continuation from the quadratic formula',

    'finite_target_rates': 'How the scaled target moves',
    'finite_phase_rate': 'The endpoint angle at a cosine zero',
    'finite_mass_rate': 'How the reconstructed radius changes',
    'finite_integral_rate': 'The moving elliptic integral',
    'finite_normalized_length_rate': 'The normalized period length',
    'finite_level_derivative': 'Differentiating the level',
    'finite_branch_coefficients': 'The three polynomial coefficients',
    'finite_branch_root': 'The root inside the interval',
    'finite_branch_crossing': 'Why endpoint signs suffice',

    'limiting_bisector_coordinates': 'The endpoints in the bisector frame',
    'limiting_level_profile': 'The limiting level in closed form',
    'limiting_level_rate': 'An affine numerator controls the slope',
    'limiting_critical_scale': 'The unique critical scale at zero modulus',
    'limiting_critical_jet': 'The height and curvature of the limiting peak',
    'limiting_scale_transversality': 'How the central slope changes with scale',
    'limiting_peak_sign': 'The limiting peak is unique on its chart',

    'oscillating_cell_exists': 'Every finite half-time belongs to an open cell',
    'oscillating_wrap_initial': 'Changing the phase representative preserves the initial state',
    'nonzero_winding_physical_count': 'One physical source per nonzero winding',
    'physical_winding_regular': 'Full rank at the counted physical source',
    'oscillating_momentum_det': 'The determinant in initial momentum coordinates',
    'oscillating_initial_time_det': 'Jacobi phase is a regular initial coordinate',
    'winding_target_det': 'The Cartesian target change has full rank',
    'physical_winding_label_unique': 'One physical source cannot have two windings',
    'nonzero_winding_countably_infinite': 'The nonzero-winding fiber is indexed by the nonzero integers',

    'oscillating_flow_solves': 'The Cartesian trajectory solves the Hamiltonian equations',
    'oscillating_parameters_unique': 'The unique initial parameters of an oscillating momentum',
    'oscillating_flow_representation': 'Every oscillating Hamiltonian solution has the Jacobi form',
    'oscillating_flow_target': 'Recovering the midpoint chart from the Cartesian endpoint',
    'oscillating_flow_boundary': 'Why the chart boundary has heading pi',
    'winding_hamiltonian_target': 'From a Hamiltonian trajectory to its target chart',
    'oscillating_hamiltonian_winding_count': 'One canonical Hamiltonian trajectory per nonzero winding',

    'rotating_excludes_winding': 'The rotating Hamiltonian trajectory has zero winding',
    'equilibrium_endpoints': 'The two equilibrium trajectories',
    'equilibrium_excludes_target': 'The target excludes both equilibria',
    'separatrix_excludes_winding': 'The separatrix flow has zero winding',
    'rotating_initial_representation': 'The Jacobi chart covers every rotating initial momentum',
    'separatrix_initial_representation': 'The two signs cover the separatrix initial momenta',
    'nonoscillating_flow_excludes': 'Excluding momenta on and above the separatrix',
    'winding_forces_oscillating_energy': 'Nonzero winding forces oscillating energy',

    'oscillating_open_octant_sources': 'From the octant inverse to the physical phase',
    'oscillating_physical_cell_unique': 'Exactly one oscillating source, including the seams',
    'oscillating_physical_cell_regular': 'Regularity in phase, time and modulus',
    'oscillating_physical_cell_winding': 'The integer winding of the lifted heading',
    'oscillating_positive_cell': 'Positive cells in physical coordinates',
    'oscillating_nonzero_winding_count': 'One oscillating source per nonzero winding',

    'oscillating_cell_local_homeomorph': 'A local inverse at every point of the cell',
    'oscillating_octant_unique': 'Exactly one source per positive cell in an open octant',

    'oscillating_angular_moment_pos': 'The quarter-period integral controls the angular term',
    'oscillating_jacobian_neg': 'The oscillating endpoint determinant is negative throughout the cell',

    'oscillating_jacobian_quadratic': 'The determinant as a quadratic in the squared midpoint sine',
    'oscillating_jacobian_interpolation': 'The two seam values determine the interior determinant',
    'oscillating_jacobian_neg_of_seams': 'Negative seam signs give a regular slice',

    'oscillating_octant_convex': 'Convexity of the target octant',
    'oscillating_octant_source_convex': 'The actual source region is convex',
    'oscillating_octant_covering': 'Why local invertibility gives a finite covering',
    'oscillating_octant_one_sheet': 'Why the covering has one sheet',

    'oscillating_cell_envelope': 'A compact region containing all candidate sources',
    'oscillating_octant_compact_preimage': 'Compact preimages in a positive cell',
    'oscillating_octant_proper': 'Properness of the endpoint map',
    'oscillating_octant_closed_image': 'A nonempty closed image in each octant',

    'oscillating_numerator_bounds': 'Quadratic bounds on the endpoint numerators',
    'oscillating_octant_product_bounds': 'How the midpoint factors control the target',
    'oscillating_octant_source_margins': 'Keeping the modulus and midpoint inside the cell',
    'oscillating_octant_uniform_cap': 'A common modulus ceiling for bounded targets',
    'oscillating_octant_uniform_margins': 'Uniform bounds at every face of the source box',

    'oscillating_octant_box_connected': 'Connectedness of the parameter box',
    'oscillating_octant_coordinates': 'How target signs select the cell coordinates',
    'oscillating_octant_quadrant': 'The unique midpoint quadrant angle',
    'oscillating_octant_realization': 'Sources in each sign octant',
    'oscillating_octant_offset_bounds': 'Uniform bounds on the cell offset',

    'oscillating_signed_level_rate': 'The signed modulus derivative',
    'oscillating_uzero_tangent': 'Changing modulus at fixed heading',
    'oscillating_uzero_chart_regular': 'Full rank of the seam endpoint',
    'oscillating_uzero_source_regular': 'Regularity of every U=0 seam source',

    'oscillating_signed_chart_exists': 'Reconstructing either signed branch',
    'oscillating_signed_recover': 'Recovering the signed chart data',
    'oscillating_signed_unique_source': 'Uniqueness for both signs',
    'oscillating_uzero_unique_source': 'The source count on the U=0 seam',

    'oscillating_signed_unique_modulus': 'One signed equation for both branches',
    'oscillating_positive_increasing': 'Why the positive branch increases',
    'oscillating_positive_limits': 'Bounding the positive branch between adjacent cells',
    'oscillating_positive_unique_modulus': 'One modulus on the positive branch',

    'oscillating_adverse_recover': 'Recovering the modulus from an arbitrary source',
    'oscillating_adverse_unique_source': 'Exactly one source on the negative branch',

    'oscillating_adverse_factor': 'The signed endpoint factor',
    'oscillating_adverse_chart_exists': 'Recovering a source on the negative branch',

    'oscillating_adverse_limits': 'Endpoint limits on the negative branch',
    'oscillating_adverse_unique_modulus': 'The unique negative-branch modulus',

    'oscillating_cosine_moment_lower': 'A lower bound for the complete cosine moment',
    'oscillating_complementary_moment': 'Two expressions for the complete moment',
    'oscillating_adverse_slope_pos': 'Positivity of the negative-branch slope',
    'oscillating_adverse_level_increasing': 'Monotonicity on the U=0 seam',

    'oscillating_seam_drift_rate': 'Why the modulus derivative is positive',
    'oscillating_amplitude_endpoint': 'The endpoint in amplitude coordinates',
    'oscillating_vzero_chart_regular': 'The three nonzero seam derivatives',
    'oscillating_source_jacobian': 'Changing from amplitudes to phase and time',
    'oscillating_vzero_source_regular': 'Regularity of every V=0 seam source',
    'oscillating_vzero_recover': 'Recovering the offset from a seam endpoint',
    'oscillating_vzero_unique_source': 'One source per winding cell on the V=0 seam',
    'oscillating_seam_drift_bijection': 'How the seam drift ranges from zero to infinity',
    'oscillating_seam_unique_modulus': 'One modulus on the V=0 seam',
    'oscillating_vzero_chart_exists': 'Constructing an oscillating seam source',
    'oscillating_residual_range': 'Why the residual heading is principal',
    'oscillating_winding_iff': 'Reading the winding from the cell',
    'oscillating_winding_cell_unique': 'Which cell can realize a given winding?',
    'oscillating_chart_modulus_cap': 'Bounding the modulus from the endpoint chart',
    'oscillating_quotient_rate': 'A square derivative in the oscillating chart',
    'oscillating_f2_positive': 'Why the endpoint factor stays positive',
    'oscillating_modulus_cap': 'One modulus cutoff for all positive winding cells',
    'oscillating_cell_drift_bound': 'How the target bounds winding-cell drift',
    'ray_first_threshold_order': 'Why the middle interval has positive width',
    'ray_seam_first_count': 'When the seam contributes one source',
    'ray_first_maxwell_count': 'Counting all sources through the first Maxwell time',
    'ray_short_and_later_times': 'Which travel times lie outside the transition?',
    'ray_off_first_window': 'Counting the Maxwell pair at the first Maxwell time',
    'ray_long_time_order': 'Comparing the long-branch time with the first Maxwell time',
    'ray_long_crossing': 'How the long branch crosses its threshold',
    'bernstein_root_alternatives': 'Excluding roots from a gap with three signs',
    'recorded_root_alternatives': 'Two cutoffs classify the physical critical roots',
    'dyadic_low_cutoff': 'Transferring the low cutoff to the physical level',
    'dyadic_cubic_tail': 'Transferring integer upper bounds to the curvature cubic',
    'dyadic_gap_alternatives': 'Why an accepted integer row excludes real roots in the gap',
    'recorded_gap_witness_count': 'One arithmetic witness per recorded leaf',
    'recorded_gap_witnesses_pass': 'Checking all 6,029 integer witnesses',

    'recorded_short_ranges': 'Angle and modulus bounds throughout the recorded leaves',
    'recorded_arc_caps': 'Bounding the forward arc and its transverse displacement',
    'recorded_low_level_reduction': 'Why a low level implies a small radius',

    'finite_drift_lower': 'Bounding the period drift using even sine moments',
    'rational_drift_floor': 'A rational lower bound from the modulus interval',
    'recorded_drift_above_four': 'A drift bound valid on all 6,029 leaves',

    'leaf_count_eq_length': 'Counting regions in a binary subdivision',
    'recorded_partition_size': 'The 6,029 terminal regions in the recorded trees',
    'recorded_partition_cover': 'Why the recorded leaves cover all 16 starting boxes',

    'short_arc_radius': 'The target radius in the rotated axes',
    'short_arc_low_level': 'Certifying both low-level inequalities',
    'short_arc_low_without_integral': 'When residual positivity suffices',
    'short_arc_residual_lower': 'An elementary lower bound for the forward residual',
    'short_arc_midpoint_residual': 'Evaluating the bound at the arc midpoint',
    'short_arc_low_midpoint': 'The low-level test on the physical chart',

    'cubic_negative_beyond': 'Why one shifted cubic controls an entire ray',
    'short_arc_tail_curvature': 'From a cubic bound to negative curvature',
    'quadratic_root_beyond': 'Excluding quadratic roots up to a threshold',

    'short_arc_numerator_identity': 'Factoring the numerator along the physical chart',
    'short_arc_root_curvature': 'The curvature formula at a root of the short-arc quadratic',
    'physical_short_arc_curvature': 'Curvature at a stationary point, including a flip',

    'physical_short_arc_increment_rate': 'Combining the arc and complete-period derivatives',
    'short_arc_critical_increment': 'The elliptic increment at a stationary level',

    'short_arc_amplitude_difference': 'Eliminating the radial derivative at both endpoints',
    'short_arc_second_increment_rate': 'Differentiating the incomplete elliptic increment',
    'physical_short_arc_amplitude_rate': 'How the endpoints change the elliptic integral',

    'short_arc_cosine_rates': 'Differentiating both signed endpoint cosines',
    'short_arc_coefficient_rates': 'How the three endpoint coefficients change with angle',

    'short_arc_displacement_rates': 'How the two displacement coordinates rotate',
    'short_arc_ratio_rates': 'How the displacement ratio changes',
    'short_arc_endpoint_rate': 'How the endpoint difference quotient changes',
    'short_arc_modulus_rate': 'The modulus derivative in short-arc coordinates',

    'short_arc_square': 'The circle identity that reduces the cubic',
    'short_arc_cubic_derivative': 'Why the curvature calculation gives a cubic',
    'short_arc_curvature_transfer': 'From the numerator derivative to the physical curvature',

    'short_arc_ratio': 'Recovering the endpoint difference from its sum',
    'short_arc_factor': 'Factoring the physical derivative numerator',
    'short_arc_stationary': 'A quadratic test that also works at an endpoint flip',

    'signed_peak_height': 'The common growth rate of the two peak heights',
    'far_peak_index_gap': 'How the leading heights cancel',
    'far_physical_cell_gap': 'Why the indices at the two ray peaks stay close',

    'maximum_half_cells': 'Reading a cell index from the maximum',
    'same_type_sheet_index': 'Why same-type hits on one component have the same index',
    'ordered_sheet_incidence': 'Why the right sheet index is at least the left',

    'signed_collar_count': 'When the count changes on each signed ray',
    'signed_collar_period_zero': 'The entering source on a reflected ray',
    'compact_ray_collar': 'One radial width for a compact range of headings',

    'ray_collar_count': 'Where the first rotating source appears',
    'ray_collar_period_zero': 'Why the entering source has completed no full period',

    'one_source_ray_interval': 'Exactly one source below the first join',
    'ray_base_before_quarter': 'Why the unique source arrives before its first conjugate time',
    'signed_regular_base_interval': 'Regularity of the unique reflected ray source',
    'regular_base_radius_exists': 'Why the one-source interval is nonempty',
    'ray_graph_height': 'The separatrix height on the ray',
    'signed_ray_in_region': 'Which component contains each signed ray?',
    'four_regular_ray_bases': 'One regular base fiber in each sign choice',

    'signed_region_coordinates': 'Recovering a target from three real coordinates',
    'signed_region_chart_analytic': 'Why both coordinate changes are analytic',
    'strict_region_partition': 'Why the strict region splits into four pieces',
    'signed_region_connected': 'Why each sign region is connected',
    'region_isotopy_endpoints': 'Moving one target to another in the same region',
    'region_homotopy_proper': 'Why sliding the target preserves properness',

    'rotating_barrier_coordinates': 'The physical endpoint bounds',
    'barrier_margin': 'The positive gap above the graph',
    'target_of_barrier_bound': 'Putting the rotating coordinates into the comparison',
    'physical_rotating_barrier': 'Why every rotating endpoint lies above the graph',
    'rotating_excludes_separatrix': 'Why a rotating endpoint misses the separatrix',

    'barrier_reference_height': 'The exact height at the comparison point',
    'barrier_height_increment': 'How far the separatrix graph can rise',

    'signed_barrier_monotone': 'Why the signed comparisons increase',
    'all_period_barrier_deficit': 'A uniform bound over all rotation periods',

    'closed_strip_pose_limit': 'Where the strip goes at small modulus',
    'closed_strip_compact_counterexample': 'A compact target with a noncompact inverse image',
    'fundamental_strip_not_proper': 'Why adding the identity changes properness',
    'closed_strip_image_closure': 'Which point is missing from the strip closure?',

    'strip_target_of_pose_eq': 'How a pose fixes the half-angle coordinates',
    'strip_target_interior': 'The physical coordinates inside the strip',
    'closed_strip_pose_injective': 'Why points on the closed strip stay distinct',
    'closed_strip_pose_embedding': 'Embedding the closed strip in pose space',
    'fundamental_strip_embedding': 'Embedding the strip with its two boundary angles',

    'closed_strip_phase_continuous': 'How the initial phase varies on the closed strip',
    'closed_strip_pose_continuous': 'Why the physical endpoint is continuous at the seams',
    'closed_strip_compact_preimage': 'Why a compact target has compact inverse image',
    'closed_strip_pose_ne_identity': 'Why the strip misses the identity',
    'closed_strip_pose_proper': 'Properness of the closed strip in the punctured target',

    'fixed_strip_coordinate_continuous': 'How half-time varies at a fixed coordinate',
    'closed_strip_time_continuous': 'Why half-time stays continuous at the seams',
    'first_strip_confined': 'How two endpoint bounds restrict the modulus',
    'first_strip_compact_pose': 'Which moduli can reach a compact set?',
    'first_strip_small_bound': 'How close are the endpoints at small modulus?',
    'first_strip_collapses': 'Why the whole strip approaches the identity',
    'half_period_radius_lower': 'How far has the endpoint moved after half a period?',
    'first_strip_escapes': 'Why the entire strip leaves every bounded region',
    'lower_seam_incidence': 'Which lower seam copies coincide?',
    'upper_seam_incidence': 'Which upper seam copies coincide?',
    'opposite_seams_disjoint': 'Why upper and lower seams stay apart',
    'upper_seam_slope': 'Reading the upper slope from the endpoint',
    'upper_seam_embedding': 'Why the upper seam is embedded',
    'lower_seam_continuous': 'How the lower endpoint moves with the modulus',
    'lower_seam_embedding': 'Why the lower seam is embedded',
    'lower_seam_recovers_modulus': 'Recovering the modulus on the lower seam',
    'upper_seam_coordinates': 'Where the upper seam lies',
    'physical_sheet_octant': 'Why the endpoint signs alternate by cell',
    'negative_copy_half_space': 'Why the negative spatial copy stays apart',
    'coordinate_octant': 'Which octant contains the patch?',
    'sheet_reflection_forced': 'Which reflection can meet the other sheet?',
    'ray_drift_correction': 'How the selected drift approaches its limit',
    'symmetric_far_field_count': 'Counting rotating sources on the symmetric ray',
    'reverse_solves': 'Why reversal preserves the equations of motion',
    'reverse_endpoint': 'Where the reversed trip ends',
    'reverse_twice': 'Reversing twice recovers the trip',
    'reverse_winding': 'Why winding changes sign',
    'reversed_control_length': 'Why reversal preserves length',

    'atlas_coordinate_derivative': 'Differentiating the inverse atlas coordinates',
    'signed_atlas_area_formula': 'How reflections change the projected area',
    'fundamental_atlas_orientation': 'Orientation on the fundamental rectangle',
    'every_signed_patch_regular': 'Why each sign patch is regular',
    'physical_signed_patch_regular': 'Which regular patch contains the physical endpoint?',
    'atlas_amplitude_rate': 'The amplitude derivative in the z direction',

    'ambient_projection_certificate': 'Why the fold certificate controls the physical projection',

    'physical_projection_squares': 'The two physical squared coordinates',
    'squared_area_change': 'How squaring changes oriented area',
    'ambient_to_squared_det': 'Converting the squared determinant to the physical determinant',
    'ambient_det_positive': 'The sign of the ambient determinant',

    'projection_factor_scale': 'The additional bracket in trajectory coordinates',
    'projection_columns_certificate': 'Why the fold polynomial reappears',
    'square_projection_certificate': 'The certificate for squared projection coordinates',

    'physical_chart_smooth': 'Joint derivatives of the endpoint and constraint',
    'physical_restriction': 'The signed determinant of the physical projection',

    'constraint_eq': 'The physical constraint in amplitude coordinates',
    'physical_phase_partial': 'Why the physical phase derivative stays positive',
    'fundamental_phase': 'The unique midpoint angle on the fundamental patch',

    'graph_restriction': 'The determinant on a given surface graph',
    'exists_graph_restriction': 'Why eliminating the phase reverses the determinant sign',
    'phase_partial': 'Why the phase derivative is positive',
    'prefactor_pos': 'Positivity of the projection prefactor',

    'forward_increment_eq': 'The forward elliptic increment',
    'canonical_level_smooth': 'Smoothness of the canonical level',
    'canonical_physical_derivative': 'The physical derivative without cosine division',
    'critical_second_rate': 'Differentiating the numerator at a stationary point',
    'critical_curvature_sign': 'The sign of the physical curvature',

    'physical_level_local_lifts': 'Following the two endpoint angles locally',
    'physical_level_rate': 'Differentiating the physical level',
    'angle_modulus_rate': 'The physical modulus along the angle chart',
    'physical_critical_quadratic': 'When does the physical level have a stationary point?',
    'second_increment_unique': 'Why a full turn preserves the elliptic increment',
    'regular_rate_algebra': 'Cancelling the endpoint denominators',
    'physical_regular_off_flip': 'The regular numerator away from cosine zeros',
    'physical_regular_rate': 'The physical derivative at a cosine zero',
    'physical_rate_at_stationary_modulus': 'The sign at a stationary modulus',
    'physical_regular_critical_iff': 'One stationarity test across cosine zeros',

    'flip_polynomials': 'Two polynomials for the endpoint cosines',
    'at_most_four_flip_slopes': 'How many slopes can have a zero endpoint cosine?',
    'extend_across_flip': 'Why a continuous identity extends across isolated flips',

    'short_primitive_rate': 'How the two elliptic integrals vary',
    'short_endpoint_rate': 'Eliminating the endpoint angle velocity',
    'unwrapped_level_rate': 'Differentiating the level along a smooth endpoint chart',

    'chart_critical_test': 'Applying the quadratic to the axis chart',
    'admissible_terminal_zero': 'Can an endpoint cosine vanish inside the chart?',
    'level_critical_quadratic': 'When does the quadratic detect stationarity?',
    'critical_numerator_factor': 'Removing division at an endpoint flip',

    'profile_lt_time': 'Why the height factor stays below the half-time',
    'height_below_cone': 'An upper bound for the graph height',
    'excludes_signed_source': 'Which targets lie above the graph?',
    'ray_radius_excludes': 'At what radius is a separatrix source excluded?',

    'root_analytic': 'How the half-time depends on the target',
    'height_analytic': 'Why the graph height is analytic',
    'height_slope_bound': 'How steep can the separatrix graph be?',
    'height_horizontal': 'Why the tangent is horizontal at the origin',

    'graph_root_unique': 'Why the half-time is unique',
    'height_even': 'Reflection preserves the graph height',
    'height_strictMono': 'Why the graph rises',
    'graph_source_unique': 'Recovering the time, phase and signs',
    'graph_iff_unique_source': 'Which targets have a separatrix source?',

    'left_sheet_positive': 'Applying the positive certificate in every cell',
    'left_sheet_sign_chart': 'The left sheet and its endpoints',
    'physical_cell_bounds': 'Two bounds on a right half-cell',
    'physical_bracket_negative': 'From Jacobi coordinates to the fold test',
    'right_sheet_negative': 'How bracket membership fixes the sign',
    'right_sheet_sign_chart': 'The right sheet and its endpoints',
    'drift_positive': 'A shorter proof of positive drift',
    'boundary_above': 'Which boundary is reached?',
    'normalized_sheet_negative': 'Why the boundary signs settle the interior',
    'normalized_positive': 'Two charts for one coefficient',
    'second_control_positive': 'Why the second coefficient is positive',
    'second_face_negative': 'Why the second boundary has negative sign',
    'third_weight_sum_positive': 'Checking the 111 positive weights',
    'third_control_positive': 'Why the third coefficient is positive',
    'sign_of_one_control': 'Reducing the proof to one coefficient',
    'first_weight_sum_positive': 'Checking the 133 positive weights',
    'first_control_positive': 'Why the first coefficient is positive',
    'sign_of_two_controls': 'The two remaining interior coefficients',

    'cleared_face_cubic': 'How the fold test becomes a cubic',
    'cubic_controls': 'Four coefficients for a cubic',
    'last_control_positive': 'Why the last coefficient is positive',
    'second_face_sign_of_controls': 'Which coefficients remain to be checked',
    'second_face_lower_cut': 'Where the cubic interval begins',

    'margin_polynomial_negative': 'Why the boundary quadratic stays negative',
    'full_face_negative': 'The sign on the whole normalized boundary',
    'signed_face_negative': 'Applying the sheet margin to signed coordinates',
    'simultaneous_negation': 'Reversing the three signs',
    'common_end': 'Why the fold polynomial vanishes at the common end',
    'face_identity': 'An affine formula on the boundary',
    'face_negative': 'Negativity in the first boundary regime',
    'ray_cut_signed_cosines': 'Which signs belong to an endpoint?',
    'ray_cut_residue_ratio': 'How the endpoint numerator grows',
    'ray_cut_residue_positive': 'Why the endpoint numerator is positive',
    'ray_four_cut_level_limits': 'The level at all four endpoints',
    'ray_eventual_cut_level_limit': 'The large-radius limit at one endpoint',
    'ray_cut_level_limit': 'Approaching an endpoint at a fixed radius',
    'ray_level_quadratic': 'A quadratic equation for the limiting levels',
    'ray_square_deficit': 'A square gives the exact deficit',
}
# Reader titles and inclusive excerpt ranges in the edition checked against the ledger.
PASSAGES = {
    'eq:image-asymptote': ('The fixed-heading slant asymptote', 2298, 2304, 'cba6b03ce01e9954a68893ec88e2edabde0b35064161bd9463cd5a12b3b88470'),
    'eq:orientation': ('Orientation in atlas coordinates', 695, 701, 'a9f43d08932df0cb43d503396aa1b16ab173381f84b559c7b7a5daa6e2aaf718'),
    'eq:app-projection-reduction': ('The projection certificate polynomial', 3053, 3061, 'ce16a3269e98cf5253adeb30273911baa941ab6b49059e0dcd70bad3173a303d'),
    'eq:j2': ('The reduced Jacobian in amplitude coordinates', 216, 220, '19f8626efc441726c86b38153c22d5b7b26e6c6e6f047fc2a032fc85f25781d2'),
    'caustic-fundamental-phase': ('The fundamental midpoint phase', 254, 259, '97a9ea02603b0936c9a4d4f3a5270bb6a6220e9e32bf3b281c22768801ad073c'),

    'eq:app-projection-restriction': ('The signed projection on the constraint surface', 3048, 3052, '189164a456d4826a91a9754f588cffaa8ce26c9cd79c9e1e928d48d9b1945c42'),
    'caustic-critical-curvature-sign': ('Curvature at a stationary point', 2649, 2650, '20b8413a759cb64925b767d9133f6b75bca45f4d5a356c23bdd8a0ca20a74cdc'),
    'caustic-continuation-at-flips': ('Continuity at an endpoint flip', 2095, 2098, 'ab71f675cbbbf441da0e89373dc656e8934247224b476565d0ba1df623d7acc3'),
    'eq:N-prime': ('The derivative along the endpoint chart', 1239, 1242, 'a4d8685967efd41492cef3bacff4429cd3c8b2dad5d02b20ee9ec1cfd65d5a0d'),
    'caustic-critical-quadratic': ('The quadratic test for stationarity', 1243, 1248, '32f1f77b4b6fe9847f7f2b985d7d65347171fb1c122543dfc54ca0ed3222a969'),
    'caustic-flip-factor': ('Removing division by the endpoint cosines', 2638, 2650, '129ab590272cdd69bf6791b2ef4c187bbb385377ba64241efab2bdd371e9a050'),
    'eq:slope': ('The slope bound and its exact deficit', 366, 370, '60c8c3a091e8187994ea80fe46a9befb341f02bc17a56738cbd7913ea4ed657d'),
    'riccati-equality-simplicity': ('When the slope bound is sharp', 371, 372, '322aa2994a9d073a48316c94475a0985bdfe5fe4c763f47c7e44f1a4a7bf4493'),
    'eq:c3radius': ('The radius that excludes a separatrix source', 1893, 1895, '667cf9797ea26d8c94220bf7d769b3091e82be075d2a2fb771e391cb1b15b751'),
    'eq:separatrix-slope': ('How steep can the graph be?', 2005, 2007, '444c8fb3d176f270b0ae34b77c3cb25c4896571e1766eb1c919aa2687d079cca'),
    'rem:coincident': ('When two bracket roots give one time', 657, 658, '990e2cd90a42d9ab1365e8566cdc20a2c2d1f68f0a5b708a9e4fefd709bd2cec'),
    'eq:zero-set': ('The phase condition for a zero', 352, 355, 'd292ca491f47a4252e7c347da083fe25f1d5e603b6d1cbba9d0555763f9e2e9b'),
    'rem:exceptional-phase': ('Ordering the roots at the exceptional phase', 969, 1004, '02b4021e2377602aa062a4742f775ac7c92904c0c3c5644ed70fa7a71b3bb7b2'),
    'counts-first-variation': ('How travel time varies with the endpoint', 3195, 3200, 'aab9d7e486e049f650c2ddc65f59269b741bb541e4163c580dce72aa62fd1c7a'),
    'eq:decomposition': ('Displacement along and across the initial axis', 373, 379, '05ebf30136fd90b6d9f7a78db2a52c12ae1f813c1eb157bce071f33298a4b808'),
    'eq:bound': ('Bounding displacement over complete periods', 387, 394, '0dbef95fff6577f5e8fb198bc6aec73fe2546d85952b74a1877f43a2ca80e774'),
    'eq:short': ('The signed short integral', 765, 779, 'd244dbdaa81771d2046bb01813d7fa414ac3faf0980ea48d08db8fcb7b41a16b'),
    'eq:Lm': ('How the period drift varies with the modulus', 752, 755, '3405eb888048fd6c9a972ee0bbfd1cd965a6db2e75fbcfc3237991a9d7f7867c'),
}

def plain(s):
    return html.unescape(re.sub('<[^>]*>', '', s)).strip()

def title(key):
    return NAMES.get(key, key.replace('_', ' ').capitalize())

def anchor(paper, label):
    return 'statement-' + paper + '-' + re.sub('[^a-zA-Z0-9_-]', '-', label)

# Editorial descriptions apply to these exact statements in the caustic edition.
CAUSTIC_READER_NOTES = {
    'conj:two-maxima': ('45a90bb1efa828ba6949f15c4f2b46e12a0ae2426e2130b978fa6ab6fc5d01f0',
        'Can the level function have more than one maximum on either admissible interval? The general question is open. At positive integer levels, a sign condition gives a count of at most two roots per interval.',
        [('cor:verified-counts', 'Read the root count and its sign assumption'), ('cor:incidence', 'What would the conjecture imply for intersections?')]),
    'cor:incidence': ('5a4c686c25e30bf93a84ff7ae7681ded05a1738eba8593559c3972f78822cecf',
        'Assuming the two-maxima conjecture, an off-seam target with two admissible intervals has at most two rotating conjugate preimages. The intersection and chamber-count conclusions also depend on that conjecture.',
        [('conj:two-maxima', 'Read the two-maxima conjecture')]),


}

def build():
    raw = SOURCE.read_text()
    ledger = json.loads((DATA / 'article-occurrences.json').read_text())
    records = {}
    statements = {}
    posts = {}
    with ZipFile(DATA / 'se2-article-bridges.zip') as archive:
        for article in ledger['articles']:
            paper = Path(article['source']).stem
            name, slug = PAPERS[paper]
            manuscript = archive.read('manuscripts/' + article['source'])
            assert hashlib.sha256(manuscript).hexdigest() == article['sha256'], paper
            edition_file = DATA / 'editions' / article['sha256'] / article['source']
            if edition_file.exists():
                if edition_file.read_bytes() != manuscript:
                    raise ValueError(f'{paper}: indexed edition has changed')
            else:
                edition_file.parent.mkdir(parents=True, exist_ok=True)
                edition_file.write_bytes(manuscript)
            lines = manuscript.decode().splitlines()
            posts[paper] = lines
            paper_id = 'paper-' + slug
            entries = []
            for item in article['inventory']:
                key = anchor(paper, item['id'])
                match = re.search('<details id="' + re.escape(key) + '"><summary>(.*?)</summary>.*?<pre[^>]*>(.*?)</pre>', raw, re.S)
                summary, passage = plain(match[1]), html.unescape(match[2])
                assert hashlib.sha256(passage.encode()).hexdigest() == item['statement_sha256']
                start = item['line']
                end = start + len(passage.splitlines()) - 1
                if not (1 <= start <= end <= len(lines) and passage == '\n'.join(lines[start-1:end])):
                    raise ValueError(f'{paper}: {key} differs from manuscript lines {start}–{end}')
                heading = ' · '.join(summary.split(' · ')[:2])
                for full_name in item.get('evidence', []):
                    if full_name not in ledger['reverse']:
                        raise ValueError(f'{key}: unknown Lean declaration {full_name}')
                evidence = [n.rsplit('.',1)[-1] for n in item.get('evidence',[])]
                records[key] = dict(kind='statement',title=heading,scope=item.get('coverage') or 'This statement is awaiting a linked Lean proof.',raw=passage,source=article['source'],line=start,end=end,parent=paper_id,article=slug,items=[[k,title(k)] for k in evidence])
                if (paper, item['id']) == ('first_caustic_se2', 'prop:small-modulus-critical'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#small-modulus-limit'
                if (paper, item['id']) == ('first_caustic_se2', 'prop:finite-small-branch'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#finite-branch-root'
                if (paper, item['id']) in {('first_caustic_se2', 'prop:large-small-modulus'), ('first_caustic_se2', 'prop:large-residual-cover')}:
                    records[key]['read'] = '/articles/se2-conjugate-locus/#outer-critical-peak'
                if (paper, item['id']) == ('first_caustic_se2', 'prop:bisector-branches'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#bisector-boundary'
                if (paper, item['id']) == ('first_caustic_se2', 'prop:double-flip-neighborhood'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#double-flip-neighborhood'
                if (paper, item['id']) == ('first_caustic_se2', 'prop:double-flip-cone'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#double-flip-cone'
                if (paper, item['id']) == ('first_caustic_se2', 'prop:corner-bounds'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#residual-corner-bounds'
                if (paper, item['id']) == ('first_caustic_se2', 'prop:complementary-corner'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#complementary-corner-roots'
                if paper == 'inversion_counts_se2' and item['id'] in ('prop:zero-rank', 'prop:zero-farfield'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#physical-zero-count'
                if (paper, item['id']) == ('inversion_counts_se2', 'prop:scale'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#fixed-cell-scale'
                if (paper, item['id']) == ('inversion_counts_se2', 'prop:radial-existence'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#exterior-radial-crossing'
                if (paper, item['id']) == ('inversion_counts_se2', 'prop:zero-farfield'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#zero-heading-ray-law'
                if (paper, item['id']) == ('inversion_counts_se2', 'prop:period-action'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#period-action'
                if (paper, item['id']) == ('inversion_counts_se2', 'lem:dilation-action'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#dilation-intercept'
                if (paper, item['id']) == ('inversion_counts_se2', 'lem:dilation-limit'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#dilation-common-limit'
                if (paper, item['id']) == ('inversion_counts_se2', 'thm:dilation-strict'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#dilation-limiting-roots'
                if (paper, item['id']) == ('inversion_counts_se2', 'prop:dilation-obstruction'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#dilation-obstruction'
                if (paper, item['id']) == ('inversion_counts_se2', 'cor:exterior-sector-count'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#exterior-sector'
                if (paper, item['id']) == ('inversion_counts_se2', 'lem:exterior-periods'):
                    records[key]['read'] = '/articles/se2-geodesic-counts/#exterior-period-bound'
                if (paper, item['id']) == ('first_caustic_se2', 'thm:closed'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#closed-strip'
                if paper == 'first_caustic_se2' and item['id'] in CAUSTIC_READER_NOTES:
                    edition, note, related = CAUSTIC_READER_NOTES[item['id']]
                    assert edition == item['statement_sha256'], key
                    assert not evidence or item.get('coverage'), key
                    records[key]['scope'] = item.get('coverage') or note
                    records[key]['related'] = [[anchor(paper, label), caption] for label, caption in related]
                    if item['id'] == 'conj:two-maxima':
                        records[key]['read'] = '/articles/se2-conjugate-locus/#conditional-root-count'
                    if item['id'] == 'cor:incidence':
                        records[key]['read'] = '/articles/se2-conjugate-locus/#maximum-incidence'
                        heading = 'Corollary · Sheet intersections under the two-maxima conjecture'
                        records[key]['title'] = heading
                if (paper, item['id']) == ('first_caustic_se2', 'prop:far-incidence'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#far-peak-indices'
                if (paper, item['id']) == ('first_caustic_se2', 'lem:short-arc-critical'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#short-arc-quadratic'
                if (paper, item['id']) == ('first_caustic_se2', 'prop:short-arc-cover'):
                    records[key]['read'] = '/articles/se2-conjugate-locus/#residual-box-tail'
                entries.append([key,heading])
                for term in evidence:
                    statements.setdefault(term,[]).append([key,heading])
            records[paper_id] = dict(kind='paper',title=name,article=slug,items=entries)
            inventory = {item['id'] for item in article['inventory']}
            for step in article['mapped_steps']:
                label = step['id']
                if label in inventory:
                    continue
                heading, start, end, checksum = PASSAGES[label]
                assert 1 <= start <= step['line'] <= end <= len(lines)
                excerpt = '\n'.join(lines[start-1:end])
                assert hashlib.sha256(excerpt.encode()).hexdigest() == checksum, (paper,label)
                passage_id = anchor(paper,label).replace('statement-','passage-',1)
                for full_name in step['terms']:
                    if full_name not in ledger['reverse']:
                        raise ValueError(f'{label}: unknown Lean declaration {full_name}')
                terms = [term.rsplit('.',1)[-1] for term in step['terms']]
                records[passage_id] = dict(kind='passage',title=heading,scope=step.get('scope',''),
                    raw=excerpt,line=start,end=end,source=article['source'],
                    parent=paper_id,article=slug,items=[[key,title(key)] for key in terms])
                records[paper_id].setdefault('passages',[]).append([passage_id,heading])
                for term in terms:
                    statements.setdefault(term,[]).append([passage_id,heading])
    for full, e in ledger['reverse'].items():
        key = full.rsplit('.',1)[-1]
        paper = e['article']
        _,slug = PAPERS[paper]
        scope = e.get('scope') or 'The proof archive identifies the compiled dependency used at this manuscript passage. Open the related statement for its mathematical scope.'
        companion = re.search(r'href="(/articles/[^"]+)"', re.split(r'<h[23]\b|</section>',raw.split('id="'+key+'"',1)[1],maxsplit=1)[0])
        assert companion and '#' in companion[1], (paper, key, 'missing article passage')
        assert key not in records, (paper, key, 'ambiguous proof route')
        assert 1 <= e['line'] <= e.get('line_end',e['line']) <= len(posts[paper])
        source = paper+'.tex'
        records[key] = dict(kind='proof',title=title(key),scope=scope,term=full,dep=e['dependency'],path=e['path'],source=source,line=e['line'],raw='\n'.join(posts[paper][e['line']-1:e.get('line_end',e['line'])]),items=statements.get(key,[]),article=slug,read=companion[1],parent='paper-'+slug)
        if 'line_end' in e:
            records[key]['end'] = e['line_end']
        records['paper-'+slug].setdefault('proofs',[]).append([key,title(key)])
    editions = {article['source']: article['sha256'] for article in ledger['articles']}
    for key, record in records.items():
        if 'source' in record:
            record['edition'] = editions[record['source']]
        if record['kind'] in ('statement','passage'):
            for term,_ in record['items']:
                assert [key,record['title']] in records[term]['items'], (key,term)
        elif record['kind']=='proof':
            assert record['items'], record['term']
    # Name the other paper on a link that crosses manuscript editions.
    for record in records.values():
        for item in record.get('items', []):
            target = records[item[0]]
            if record.get('source') and target.get('source') and record['source'] != target['source']:
                paper_name, _ = PAPERS[target['source'].removesuffix('.tex')]
                item[1] = f'{item[1]} ({paper_name})'
    # Retain earlier topic and passage links as navigable views.
    current = None
    body = raw[raw.index('<!-- statement index ends -->'):]
    for m in re.finditer(r'<(section|h2|h3|details)\b([^>]*)>', body):
        tag, attrs = m.groups()
        label = re.match(r'(?:<h2>)?(.*?)</h[23]>',body[m.end():m.end()+350],re.S)
        heading = label[1] if label else ''
        ident = re.search(r'\bid="([^"]+)"',attrs)
        if not ident:
            if tag=='h2' and body[:m.start()].rstrip().endswith('</p>'):
                current=None
            continue
        key = ident[1]
        if tag=='details' and key.startswith('passage-'):
            records[key] = dict(kind='alias',to=key[8:])
        elif key in records:
            if current: current['items'].append([key,title(key)])
        elif tag in ('section','h2','h3'):
            current = dict(kind='topic',title=plain(heading or title(key)),items=[])
            records[key] = current
    records['statement-inventory'] = dict(kind='home')
    assert set(re.findall(r' id="([^"]+)"',raw)) <= records.keys()
    shards = [{} for _ in range(32)]
    editions = {article['source']: article['sha256'] for article in ledger['articles']}
    for key, record in records.items():
        if 'source' in record:
            record['edition'] = editions[record['source']]
        bucket = sum(key.encode('utf-8')) % len(shards)
        shards[bucket][key] = record
    OUT.mkdir(parents=True,exist_ok=True)
    for i, shard in enumerate(shards):
        (OUT/f'se2-reader-page-{i}.json').write_text(json.dumps(shard,ensure_ascii=False,separators=(',',':'))+'\n')
    print(len(records),'routes;',sum(map(len,statements.values())),'statement and passage links')

if __name__ == '__main__':
    build()
