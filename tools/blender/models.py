# which file and function makes each model
MODELS = {
    'u_m4': ('sherman', 'm4'),
    'b_she': ('sherman', 'british'),
    'b_ff': ('sherman', 'firefly'),
    'u_p47': ('planes_us', 'p47'),
    'p_cav': ('horse', 'horse'),
    **{'s_' + n: ('soldiers', n) for n in 'us su de gb fr it pl rd fj fi vs t_su t_de t_us t_gb t_fr t_pl t_it'.split()},
}
