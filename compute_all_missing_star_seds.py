import numpy as np
import pd_missing_stars_SED_saver
import sys,os
import glob

#path_generic = '/orange/narayanan/sobol_044_storage/m100/z0/gal*/gal*pd_runs/pd_outputs/snap*.galaxy0.rtout.sed'
#path_generic = '/orange/narayanan/d.zimmerman/smuggle/sobol_044_half_mass_results/half_mass_dat*/gal*/pd_runs/pd_outputs/snap*/snap*.galaxy0.rtout.sed'
path_generic = '/orange/narayanan/d.zimmerman/smuggle/sobol_044_full_results/full_data_z4/gal*/pd_runs/pd_outputs/snap*/snap*.galaxy0.rtout.sed'
#path_generic = '/orange/narayanan/d.zimmerman/smuggle/desika_sobol_044_pd_runs/sobol_044_pd_runs/gal*/pd_runs/pd_outputs/snap*.galaxy0.rtout.sed'
#path_generic = '/orange/narayanan/d.zimmerman/test_fix_helena_branch/pd_outputs/snap*/snap*.galaxy0.rtout.sed'

path_list = glob.glob(path_generic)
#print(path_list)
for path in path_list:
    pd_missing_stars_SED_saver.process_deleted_sed(path)

