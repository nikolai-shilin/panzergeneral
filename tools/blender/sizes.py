# What the real ones measured, in metres, as published: length of the hull, length with the gun forward (None: the gun does not reach
# past the hull, or no figure), width, height. Aircraft: length, None, span, None. From the articles named in docs/vehicle-sizes.md.
#   python tools/blender/sizes.py      lists every model that is off by more than the last column allows
SIZES = dict(
    b_a10=(5.59, None, 2.54, 2.64), b_a13=(6.02, None, 2.54, 2.59), b_car=(3.66, None, 2.06, 1.57), b_chu=(7.44, None, 3.25, 2.49), b_crom=(6.35, None, 2.91, 2.49), b_cru=(6.31, None, 2.77, 2.24), b_daim=(4.00, None, 2.46, 2.26),
    b_ff=(5.89, 7.77, 2.64, 2.74), b_gra=(5.64, None, 2.72, 3.02), b_hum=(4.61, None, 2.21, 2.39), b_loc=(3.94, None, 2.25, 1.85), b_mat=(5.61, None, 2.59, 2.51), b_mat1=(4.85, None, 2.28, 1.86), b_mk6=(4.0, None, 2.08, 2.26),
    b_sex=(6.12, None, 2.72, 2.43), b_stag=(5.49, None, 2.69, 2.36), b_stu=(4.53, None, 2.24, 2.64), b_val=(5.41, None, 2.63, 2.27),
    f_b1=(6.37, None, 2.46, 2.79), f_fcm=(4.46, None, 2.14, 2.20), f_h39=(4.22, None, 1.95, 2.15), f_p178=(None, 4.79, 2.01, 2.31), f_r35=(4.02, None, 1.87, 2.13), f_s35=(5.38, None, 2.12, 2.62),
    g_222=(4.80, None, 1.95, 2.00), g_231=(5.85, None, 2.20, 2.35), g_35t=(4.90, None, 2.06, 2.37), g_38t=(4.61, None, 2.14, 2.25), g_brum=(5.93, None, 2.88, 2.52), g_ferd=(None, 8.14, 3.38, 2.97), g_hetz=(4.77, 6.27, 2.63, 2.17), g_hum=(None, 7.17, 2.97, 2.81), g_jp4=(None, 8.50, 3.17, 1.85),
    g_jpth=(6.87, 9.87, 3.42, 2.71), g_jtig=(None, 10.65, 3.6, 2.8), g_luchs=(4.63, None, 2.48, 2.21), g_mard=(4.95, None, 2.15, 2.48), g_nas=(6.20, 8.44, 2.95, 2.65), g_puma=(6.02, 6.80, 2.36, 2.38), g_pz1=(4.02, None, 2.06, 1.72), g_pz2=(4.81, None, 2.22, 1.99), g_pz3=(5.56, None, 2.90, 2.5), g_pz4=(5.92, 7.02, 2.88, 2.68),
    g_pz5=(6.87, 8.66, 3.42, 2.99), g_pzgren=(5.80, None, 2.10, 1.75), g_stug=(None, 6.85, 2.95, 2.16), g_stugb=(5.40, None, 2.93, 1.98), g_tig2=(7.38, 10.29, 3.75, 3.09), g_tiger=(6.316, 8.45, 3.56, 3.00), g_wespe=(4.81, None, 2.28, 2.30),
    h_tur=(5.55, None, 2.44, 2.39), i_l3=(3.17, None, 1.40, 1.30), i_l6=(3.78, None, 1.92, 2.03), i_m11=(4.70, None, 2.20, 2.30), i_m13=(4.915, None, 2.28, 2.37), i_sem=(4.915, None, 2.28, 1.85),
    p_7tp=(4.60, None, 2.40, 2.27), p_tks=(2.58, None, 1.78, 1.32), p_vic=(4.88, None, 2.41, 2.16),
    r_ba10=(4.65, None, 2.00, 2.20), r_ba64=(3.66, None, 1.74, 1.90), r_bt5=(5.58, None, 2.23, 2.25), r_bt7=(5.66, None, 2.29, 2.42), r_is2=(6.77, 9.90, 3.09, 2.73), r_isu=(6.77, 9.18, 3.07, 2.48), r_isu122=(6.77, 9.85, 3.07, 2.48), r_kv1=(6.75, None, 3.32, 2.71),
    r_su100=(6.10, 9.45, 3.0, 2.25), r_su122=(6.10, 6.95, 3.0, 2.32), r_su152=(6.75, 8.95, 3.25, 2.45), r_su76=(4.97, None, 2.72, 2.10), r_su85=(6.10, 8.15, 3.0, 2.45), r_t26=(4.65, None, 2.44, 2.24), r_t28=(7.44, None, 2.87, 2.82), r_t34=(6.10, 6.68, 3.0, 2.46), r_t3485=(6.10, 8.10, 3.0, 2.72), r_t35=(9.72, None, 3.20, 3.43), r_t60=(4.10, None, 2.30, 1.75), r_t70=(4.29, None, 2.32, 2.04),
    b_arc=(None, 6.68, 2.76, 2.25), b_bis=(None, None, 2.77, 3.05), g_pj1=(4.42, None, 2.06, 2.14), g_stig=(6.28, None, 3.57, 2.85), g_wirb=(5.89, None, 2.88, 2.76), h_tol=(4.75, None, 2.14, 1.87), h_zri=(None, 5.90, 2.99, 1.90),
    p_ft=(5.00, None, 1.74, 2.14), r_kv85=(None, 8.49, 3.25, 2.87), r_t38=(3.78, None, 2.10, 1.63), u_gmc=(6.24, None, 2.22, 2.49), u_m8h=(4.98, None, 2.32, 2.72),
    truck_GB=(5.99, None, 2.26, 2.90), truck_SU=(6.06, None, 2.235, 2.16), truck_US=(6.86, None, 2.24, 2.77), truck_IT=(5.69, None, 2.18, 2.675), truck_PL=(5.78, None, 2.07, 2.62),
    u_arminf=(6.17, None, 2.22, 2.26), u_m16=(6.50, None, 2.16, 2.34), u_m10=(5.97, 6.83, 3.05, 2.90), u_m18=(5.28, 6.65, 2.87, 2.57), u_m24=(4.99, 5.56, 3.0, 2.77), u_m26=(6.337, 8.649, 3.51, 2.781),
    b_hur=(9.83, None, 12.19, None), b_kit=(9.665, None, 11.367, None), b_spit=(9.47, None, 11.23, None), b_typ=(9.741, None, 12.67, None), e_24=(7.5, None, 10.719, None), f_d520=(8.6, None, 10.2, None), f_ms=(8.17, None, 10.61, None), g_109=(8.95, None, 9.925, None), g_109e=(8.76, None, 9.87, None), g_110=(12.07, None, 16.25, None), g_190=(8.95, None, 10.506, None),
    g_87=(11.5, None, 13.8, None), g_87b=(11.0, None, 13.8, None), i_g50=(8.01, None, 10.99, None), i_mc=(8.85, None, 10.58, None), p_11=(7.55, None, 10.719, None), p_23=(9.682, None, 13.95, None), r_i16=(6.13, None, 9.0, None), r_il2=(11.65, None, 14.6, None), r_la5=(8.67, None, 9.8, None), r_pe2=(12.66, None, 17.16, None), r_yak9=(8.55, None, 9.74, None), u_p47=(11.02, None, 12.43, None), u_p51=(9.83, None, 11.28, None),
    b_rr=(4.93, None, 1.91, 2.54), b_aec=(5.18, None, 2.70, 2.69), b_com=(6.55, 7.66, 3.07, 2.67), b_tet=(4.115, 4.305, 2.31, 2.12), u_m12=(6.73, None, 2.67, 2.88), r_t31=(4.62, None, 2.44, 2.19), i_s47=(3.82, None, 1.92, 1.72), h_nim=(5.32, None, 2.31, 2.80),
    g_bis=(4.42, None, 2.17, 2.70), g_mar2=(None, 6.36, 2.28, 2.20), g_mar1=(None, 5.38, 1.88, 2.00), g_gri=(4.95, None, 2.15, 2.47), g_jp48=(None, 6.85, 3.17, 1.85), g_stu4=(None, 6.70, 2.95, 2.20), g_mobel=(5.92, None, 2.95, 2.73), g_pwerf=(6.00, None, 2.20, 2.50), g_stum=(5.80, None, 2.10, 2.07), g_104=(4.75, None, 2.16, 2.00),
    g_he111=(16.4, None, 22.6, None), g_ju88=(14.36, None, 20.08, None), g_do17=(15.8, None, 18.0, None), g_hs129=(9.75, None, 14.2, None), g_hs123=(8.33, None, 10.5, None), g_me262=(10.6, None, 12.65, None),
    g_pz3n=(5.56, None, 2.90, 2.50), g_stuh=(None, 6.14, 2.95, 2.16), g_ost=(5.92, None, 2.95, 3.00), g_71=(6.85, None, 2.35, 2.62), g_2343=(6.02, None, 2.36, 2.10), g_250=(4.56, None, 1.95, 1.66),
    g_flam=(None, None, 2.95, 2.50), g_stuig=(5.40, None, 2.90, 2.30), g_38f=(4.61, None, 2.15, 2.25), g_2522=(5.80, None, 2.10, None), g_2341=(6.02, None, 2.36, 2.10), g_lor=(None, 5.31, 1.83, 2.23),
    g_ju188=(14.95, None, 22.0, None), g_he177=(20.4, None, 31.44, None), g_hs126=(10.85, None, 14.5, None), g_he162=(9.05, None, 7.2, None), g_87g=(11.5, None, 15.0, None), g_190f=(8.95, None, 10.5, None),
    g_karl=(11.37, None, 3.16, None), g_nbfz=(6.60, None, 2.90, 2.90), g_emil=(None, 9.70, 3.16, 2.70), g_flam2=(4.90, None, 2.40, 1.85), g_221=(4.80, None, 1.95, 1.80), g_2521=(5.80, None, 2.10, None),
    g_ju52=(18.90, None, 29.25, None), g_fw200=(23.45, None, 32.85, None), g_ar196=(11.0, None, 12.4, None), g_fi156=(9.90, None, 14.25, None), g_ta152=(10.82, None, 14.44, None), g_me163=(5.70, None, 9.30, None),
    g_109f=(8.94, None, 9.92, None), g_190d=(10.19, None, 10.51, None), g_me410=(12.48, None, 16.35, None), g_ar234=(12.64, None, 14.41, None), g_do217=(17.0, None, 19.0, None), g_fw189=(11.9, None, 18.4, None),
    u_dd=(106.15, None, 11.0, None), lcvp=(11.05, None, 3.30, None), # without the flag at the stern
)

if __name__ == '__main__':
    import os; from measure import measure
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/models')
    for i, (hull, gun, wide, high) in SIZES.items():
        m = measure(os.path.join(here, i + '.bin')); say = []
        for name, want, got in (('length', gun or hull, m['long']), ('hull', hull if gun else None, m['body']), ('width', wide, m['wide']), ('height', high, m['roof'] if high else 0)):
            if want and abs(got / want - 1) > .02: say.append(f'{name} {got:.2f} for {want:.2f} ({(got / want - 1) * 100:+.0f}%)')
        if say: print(f'{i:9}', '; '.join(say))
