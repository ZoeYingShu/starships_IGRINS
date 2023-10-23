

instrum = {}

instrum['spirou'] = {
'name': 'spirou',
'nord': 49,
'npix': 4088,
'resol': 64000,
'high_res_wv_lim': [0.9, 2.55] 

}

instrum['nirps_he'] = {
'name': 'nirps_he',
'nord': 49,
'npix': 4088,
'resol': 90000,
'high_res_wv_lim': [0.9, 1.8] 

}

instrum['nirps_hr'] = {
'name': 'nirps_hr',
'nord': 49,
'npix': 4088,
'resol': 100000,
'high_res_wv_lim': [0.9, 1.8] 

}

instrum['igrins'] = {
'name': 'igrins',
'nord': 54,
'npix': 2048,
'resol': 45000,
'high_res_wv_lim': [1.45, 2.45] 

}

def load_instrum(instrum_name):
    return instrum[instrum_name]
